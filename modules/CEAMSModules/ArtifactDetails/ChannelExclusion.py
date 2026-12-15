"""Settings and annotation helpers for automatic channel exclusion."""

import ast
import math

import pandas as pd

from CEAMSModules.ArtifactDetails.ArtifactDetailsStats import STAGES, _selected_events


CHANNEL_EXCLUSION_LABEL = 'art_snooz_channel'
DEFAULT_SETTINGS = {'enabled': False, 'threshold': 10.0, 'stages': ['N2'], 'cycles': '1, 2'}
EVENT_COLUMNS = ['group', 'name', 'start_sec', 'duration_sec', 'channels']


def parse_settings(value):
    if value is None or (isinstance(value, str) and value == ''):
        value = DEFAULT_SETTINGS
    elif isinstance(value, str):
        try:
            value = ast.literal_eval(value)
        except (ValueError, SyntaxError) as error:
            raise ValueError(f'Invalid channel exclusion settings: {error}') from error
    if not isinstance(value, dict):
        raise ValueError('Channel exclusion settings must be a dictionary.')
    settings = {**DEFAULT_SETTINGS, **value}
    if not isinstance(settings['enabled'], bool):
        raise ValueError('Channel exclusion enabled must be True or False.')
    if isinstance(settings['threshold'], bool):
        raise ValueError('The channel exclusion threshold must be a number.')
    try:
        threshold = float(settings['threshold'])
    except (TypeError, ValueError, OverflowError) as error:
        raise ValueError('The channel exclusion threshold must be a number.') from error
    if not math.isfinite(threshold) or not 0 <= threshold <= 100:
        raise ValueError('The channel exclusion threshold must be between 0 and 100%.')
    stages = settings['stages']
    if not isinstance(stages, list) or any(not isinstance(stage, str) or stage not in STAGES for stage in stages):
        raise ValueError('Invalid channel exclusion stages.')
    if settings['enabled'] and not stages:
        raise ValueError('Select at least one sleep stage for channel exclusion.')
    cycles_text = settings['cycles']
    if not isinstance(cycles_text, str):
        raise ValueError('Channel exclusion cycles must be comma-separated numbers.')
    cycles = []
    if settings['enabled'] and cycles_text.strip():
        parts = cycles_text.split(',')
        if any(not part.strip().isascii() or not part.strip().isdigit() or int(part.strip()) < 1
               for part in parts):
            raise ValueError('Enter positive cycle numbers separated by commas, or leave the field blank.')
        cycles = list(dict.fromkeys(int(part.strip()) for part in parts))
    return {'enabled': settings['enabled'], 'threshold': threshold,
            'stages': list(dict.fromkeys(stages)), 'cycles': cycles_text}, cycles


def validate_cycles(cycles, max_cycles):
    if any(cycle > max_cycles for cycle in cycles):
        raise ValueError(
            f'Channel exclusion cycles cannot exceed the report limit ({max_cycles}). '
            'Change the cycle selection or increase the limit in Hours and Cycles.'
        )


def make_events(cohort, signals, existing_events, settings, cycles, excluded_groups='', excluded_names=''):
    """Record decisions in cohort and prepare channel exclusions for PSGWriter.

    Returns
    -------
    tuple[pandas.DataFrame, bool]
        Exclusion annotations to write and whether to remove the exclusion
        group/name pair explicitly. An empty DataFrame with False means no
        changes; an empty DataFrame with True removes the last exclusions.
    """
    # If exclusion is enabled, determine which channels to exclude based on the threshold and cycles
    if settings['enabled']:
        periods = ['total', *(f'cyc{cycle}' for cycle in cycles)]
        columns = [f'{period}_{stage}_artifact_percent'
                   for stage in settings['stages'] for period in periods]
        # Extract the relevant values from the cohort for the specified periods and stages
        values = cohort[columns]
        # ge means greater than or equal, then >=. If any condition is met across, the channel is marked as excluded
        cohort['channel_excluded'] = values.ge(settings['threshold']).any(axis=1).astype('boolean').where(
            values.notna().any(axis=1)
        )
    else:
        cohort['channel_excluded'] = pd.Series(pd.NA, index=cohort.index, dtype='boolean')
    previous = existing_events[(existing_events['group'] == CHANNEL_EXCLUSION_LABEL) & (existing_events['name'] == CHANNEL_EXCLUSION_LABEL)]
    # The reserved marker denotes a full-channel exclusion regardless of its duration.
    excluded_channels = {
        name.strip() for channels in previous['channels'] if isinstance(channels, str)
        for name in channels.split(',')
    }
    cohort['channel_previously_excluded'] = cohort['chan_label'].isin(excluded_channels)
    # All previous exclusions share one group/name pair; keep them if selected as invalid.
    selected = not _selected_events(previous, excluded_groups, excluded_names).empty
    recovered = set()
    if not selected:
        # Remove only exclusions reassessed below the threshold; missing decisions stay excluded.
        recovered = set(cohort.loc[
            cohort['channel_previously_excluded'] & cohort['channel_excluded'].eq(False).fillna(False),
            'chan_label',
        ])
    # Keep previous exclusions that were selected as invalid, not evaluated, or
    # reassessed with an artifact percentage at or above the threshold.
    remaining = previous.loc[~previous['channels'].isin(recovered)]
    removed = len(remaining) != len(previous)
    new_exclusions = cohort['channel_excluded'] & ~cohort['channel_previously_excluded']
    rows = []
    for channel in cohort.loc[new_exclusions, 'chan_label']:
        # Define the signal length (including discontinuities)  
        segments = [signal for signal in signals if signal.channel == channel]
        start = min(float(signal.start_time) for signal in segments)
        end = max(float(signal.start_time) + len(signal.samples) / signal.sample_rate for signal in segments)
        if not math.isfinite(start) or not math.isfinite(end) or end <= start:
            raise ValueError(f'Invalid signal coverage for {channel}.')
        rows.append((CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL, start, end - start, channel))
    if not rows and not removed:
        return pd.DataFrame(columns=EVENT_COLUMNS), False
    new_exclusion_events = pd.DataFrame(rows, columns=EVENT_COLUMNS)
    # PSGWriter replaces the whole group/name pair, so return every exclusion to keep.
    # If none remain, the flag requests explicit removal of the pair instead.
    if remaining.empty:
        return new_exclusion_events, removed and new_exclusion_events.empty
    if new_exclusion_events.empty:
        return remaining.copy(), False
    replacement = pd.concat([remaining, new_exclusion_events], ignore_index=True).drop_duplicates(
        subset=EVENT_COLUMNS, ignore_index=True)
    return replacement, False


def prepare_replacements(artifacts, existing_events, cohort, excluded, parameters):
    """Preserve other channels when PSGWriter replaces a whole group/name pair."""
    labels = set(zip(artifacts['group'], artifacts['name']))
    filtered = artifacts
    if not artifacts.empty:
        filtered = artifacts.loc[~artifacts['channels'].str.strip().isin(excluded)]
    output = (parameters.get('artifact_output_new_event_group'), parameters.get('artifact_output_new_event_name'))
    # PSGReader supplies one row per channel. If a label has no new detections,
    # remove old events only on excluded channels, not on the other selected EEG.
    preserved = []
    for (group, name), rows in existing_events.groupby(['group', 'name'], sort=False):
        if (group, name) in labels:
            replace = cohort['chan_label']
        elif (group, name) == output and output != (CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL) and all(output):
            if not rows['channels'].isin(excluded).any():
                continue
            labels.add(output)
            replace = excluded
        else:
            continue
        keep = rows.loc[~rows['channels'].isin(replace), EVENT_COLUMNS]
        if not keep.empty:
            preserved.append(keep)
    if preserved:
        if not filtered.empty:
            preserved.insert(0, filtered)
        filtered = pd.concat(preserved, ignore_index=True)
    # PSGWriter already replaces every label present in its new events.
    remaining = set(zip(filtered['group'], filtered['name']))
    return filtered, sorted(labels - remaining)

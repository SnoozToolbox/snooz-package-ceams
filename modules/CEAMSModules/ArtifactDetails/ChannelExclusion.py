"""Settings and annotation helpers for automatic channel exclusion."""

import ast
import math

import pandas as pd

from CEAMSModules.ArtifactDetails.ArtifactDetailsStats import STAGES, _subtract, _union


LABEL = 'art_snooz_channel'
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


def make_events(cohort, signals, existing_events, settings, cycles):
    """Return new exclusions together with all existing annotations of their label.

    With no new exclusion, return an empty frame so PSGWriter leaves the
    existing annotations untouched.
    """
    rows = []
    previous = existing_events[(existing_events['group'] == LABEL) & (existing_events['name'] == LABEL)]
    for row in cohort.itertuples(index=False):
        values = [getattr(row, f'{period}_{stage}_artifact_percent')
                  for stage in settings['stages']
                  for period in ['total', *(f'cyc{cycle}' for cycle in cycles)]]
        if not any(pd.notna(value) and value >= settings['threshold'] for value in values):
            continue
        segments = [signal for signal in signals if signal.channel == row.chan_label]
        start = min(float(signal.start_time) for signal in segments)
        end = max(float(signal.start_time) + len(signal.samples) / signal.sample_rate for signal in segments)
        if not math.isfinite(start) or not math.isfinite(end) or end <= start:
            raise ValueError(f'Invalid signal coverage for {row.chan_label}.')
        existing = []
        for event in previous.itertuples(index=False):
            channels = event.channels.split(',') if isinstance(event.channels, str) else []
            if row.chan_label in (channel.strip() for channel in channels):
                event_start = float(event.start_sec)
                event_end = event_start + float(event.duration_sec)
                if not math.isfinite(event_start) or not math.isfinite(event_end) or event_end <= event_start:
                    raise ValueError(f'Invalid existing channel exclusion on {row.chan_label}.')
                existing.append((event_start, event_end))
        if _subtract([(start, end)], _union(existing)):
            rows.append((LABEL, LABEL, start, end - start, row.chan_label))
    if not rows:
        return pd.DataFrame(columns=EVENT_COLUMNS)
    return pd.concat([previous, pd.DataFrame(rows, columns=EVENT_COLUMNS)],
                     ignore_index=True).drop_duplicates(subset=EVENT_COLUMNS, ignore_index=True)

"""Artifact quality reports for the oxygen saturation analysis.

Version history
---------------
2.9.0: Report preselected and automatically detected non-interpolated artifacts.
The analysis domain is signal coverage within the sleep period, before exclusions.
Events crossing a discontinuity are exported as separate observed segments.
Cohort metrics are artifact counts, total corrupted duration and corrupted-time percentage.
"""

from pathlib import Path

import numpy as np
import pandas as pd

from CEAMSModules.PSGReader import commons
from CEAMSModules.PSGReader.encoding_utils import ensure_utf8_string
from CEAMSModules.EventReader.manage_events import event_intervals, intersect_intervals, union_intervals


EVENT_COLUMNS = ['group', 'name', 'start_sec', 'duration_sec', 'channels']
EVENT_DESCRIPTIONS = {
    'filename': 'PSG filename without path or extension.',
    'id1': 'First subject identifier.',
    'group': 'Original annotation group; automatically detected artifacts use SpO2.',
    'name': 'Original annotation name; newly detected artifacts use det_art_SpO2. Historical art_SpO2 annotations are not renamed.',
    'channels': 'Oximeter channel characterized by this row, including channel-independent exclusions.',
    'start_sec': 'Start in seconds from recording start, clipped to signal coverage within the sleep period.',
    'duration_sec': 'Observed artifact segment duration in seconds. An annotation crossing a discontinuity produces separate rows.',
    'stage': 'Sleep stage at segment onset (0=W, 1=N1, 2=N2, 3=N3, 5=REM, 9=unscored); empty outside scored stages.',
    'cycle': 'Sleep cycle at segment onset, numbered chronologically from 1; empty outside cycles.',
}
COHORT_DESCRIPTIONS = {
    'filename': EVENT_DESCRIPTIONS['filename'],
    'id1': EVENT_DESCRIPTIONS['id1'],
    'chan_label': 'Oximeter channel.',
    'chan_fs': 'Oximeter sampling rate in Hz.',
    'analyzed_sec': 'Signal coverage in seconds within the first-to-last sleep epoch, before exclusions. Discontinuities are not included.',
    'preselected_artifact_count': 'Number of exported segments from selected exclusion annotations, after clipping and removal of identical annotations.',
    'detected_artifact_count': 'Number of exported segments from newly detected non-interpolated artifacts.',
    'artifact_count': 'Total exported artifact segments, including overlapping annotations with different labels.',
    'artifact_sec': 'Duration in seconds of the union of preselected and detected artifacts within analyzed_sec. Overlaps count once.',
    'artifact_percent': '100 * artifact_sec / analyzed_sec. Percentage of covered signal time corrupted before exclusions.',
}


def compile_artifact_reports(subject_info, channel, fs_chan, selected_events,
                             detected_events, stages_cycles, coverage):
    """Keep annotation labels and measure excluded time without counting overlaps twice."""
    domain = union_intervals(coverage)
    if any(not np.isfinite(start) or not np.isfinite(end) for start, end in domain):
        raise ValueError('Signal coverage must have finite bounds.')
    analyzed_sec = sum(end - start for start, end in domain)
    if analyzed_sec <= 0:
        raise ValueError('No signal coverage within the sleep period for artifact reporting.')
    subject = {key: ensure_utf8_string(subject_info[key]) if subject_info[key] is not None else ''
               for key in ('filename', 'id1')}
    stages = stages_cycles[stages_cycles['group'] == commons.sleep_stages_group].sort_values('start_sec')
    cycles = stages_cycles[stages_cycles['group'] == commons.sleep_cycle_group].sort_values('start_sec')
    stage_intervals = [(float(row.start_sec), float(row.start_sec) + float(row.duration_sec), str(row.name))
                       for row in stages.itertuples(index=False)]
    cycle_intervals = [(float(row.start_sec), float(row.start_sec) + float(row.duration_sec), index)
                       for index, row in enumerate(cycles.itertuples(index=False), 1)]
    selected_events = selected_events[selected_events['channels'].isin([channel, ''])]
    rows = []
    counts = {}
    for source, events in (('preselected', selected_events), ('detected', detected_events)):
        events = events.drop_duplicates(subset=EVENT_COLUMNS)
        event_intervals(events)
        count = 0
        for event in events.itertuples(index=False):
            for start, end in intersect_intervals([(float(event.start_sec),
                                                    float(event.start_sec) + float(event.duration_sec))], domain):
                rows.append({
                    **subject, 'group': event.group, 'name': event.name, 'channels': channel,
                    'start_sec': start, 'duration_sec': end - start,
                    'stage': next((name for left, right, name in stage_intervals if left <= start < right), None),
                    'cycle': next((index for left, right, index in cycle_intervals if left <= start < right), None),
                })
                count += 1
        counts[source] = count
    details = pd.DataFrame(rows, columns=list(EVENT_DESCRIPTIONS)).sort_values(
        ['start_sec', 'duration_sec'], kind='stable', ignore_index=True,
    )
    details['cycle'] = pd.array(details['cycle'], dtype='Int64')
    artifact_sec = sum(end - start for start, end in event_intervals(details))
    cohort = pd.DataFrame([{
        **subject, 'chan_label': channel, 'chan_fs': fs_chan, 'analyzed_sec': analyzed_sec,
        'preselected_artifact_count': counts['preselected'],
        'detected_artifact_count': counts['detected'], 'artifact_count': len(details),
        'artifact_sec': artifact_sec, 'artifact_percent': 100 * artifact_sec / analyzed_sec,
    }], columns=list(COHORT_DESCRIPTIONS))
    return cohort, details


def _write_info(path, descriptions):
    pd.DataFrame([{'column': column, 'description': description}
                  for column, description in descriptions.items()]).to_csv(
        path.with_name(f'{path.stem}_info.tsv'), sep='\t', index=False, encoding='utf-8',
    )


def write_artifact_reports(cohort, details, cohort_filename, output_folder):
    """Append the companion cohort and replace the optional per-recording artifact list."""
    saturation_path = Path(cohort_filename) if cohort_filename else None
    cohort_path = saturation_path.with_name(f'{saturation_path.stem}_artifacts.tsv') if saturation_path else None
    detail_path = (Path(output_folder) / f"{cohort.iloc[0]['filename']}_oxygen_saturation_artifacts.tsv"
                   if output_folder else None)
    paths = [path for path in (cohort_path, detail_path) if path is not None]
    outputs = [candidate.resolve() for path in paths
               for candidate in (path, path.with_name(f'{path.stem}_info.tsv'))]
    protected = set()
    if saturation_path is not None:
        protected.update((saturation_path.resolve(),
                          saturation_path.with_name(f'{saturation_path.stem}_info{saturation_path.suffix}').resolve()))
    if output_folder:
        protected.add((Path(output_folder) / f"{cohort.iloc[0]['filename']}_oxygen_saturation_events.tsv").resolve())
    if len(set(outputs)) != len(outputs) or protected.intersection(outputs):
        raise ValueError('Artifact report paths overlap other outputs. Choose a different cohort filename or output folder.')
    if cohort_path is not None:
        path = cohort_path
        write_header = not path.exists() or path.stat().st_size == 0
        if not write_header and pd.read_csv(path, sep='\t', nrows=0).columns.tolist() != cohort.columns.tolist():
            raise ValueError(f'The existing artifact cohort report has different columns: {path}. Choose a new cohort filename.')
        cohort.to_csv(path, sep='\t', index=False, mode='a', header=write_header, encoding='utf-8')
        _write_info(path, COHORT_DESCRIPTIONS)
    if detail_path is not None:
        path = detail_path
        if details.empty:
            path.unlink(missing_ok=True)
            path.with_name(f'{path.stem}_info.tsv').unlink(missing_ok=True)
        else:
            details.to_csv(path, sep='\t', index=False, encoding='utf-8')
            _write_info(path, EVENT_DESCRIPTIONS)

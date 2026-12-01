"""Documentation for artifact cohort and event exports."""

import pandas as pd

from CEAMSModules.ArtifactDetails.ArtifactDetailsStats import STAGES


def write_info_file(path, columns):
    descriptions = {
        'filename': 'Recording filename without path and extension.',
        'id1': 'First subject identifier.',
        'id2': 'Second subject identifier.',
        'selected_channels': 'Complete list of selected EEG channels for this recording.',
        'channel': 'EEG channel characterized by this row.',
        'chan_label': 'The label of the channel.',
        'chan_fs': 'The sampling rate (Hz) of the channel.',
        'sleep_cycle_count': 'Total number of sleep cycles, including cycles beyond the configured reporting limit.',
        'start_sec': 'Event start in seconds from the recording start.',
        'duration_sec': 'Event duration in seconds.',
        'amp_pkpk_uV': 'Maximum minus minimum filtered EEG amplitude in uV.',
        'amp_rms_uV': 'Root mean square of the filtered EEG samples in uV.',
        'rms_dur_uVsec': 'Event RMS amplitude multiplied by its duration in uV s.',
        'mean_duration_sec': 'Arithmetic mean event duration in seconds. Empty when no events.',
        'mean_amp_pkpk_uV': 'Arithmetic mean event peak-to-peak amplitude in uV. Empty when no events.',
        'mean_amp_rms_uV': 'Arithmetic mean event RMS amplitude in uV. Empty when no events.',
        'sum_rms_dur_uVsec': 'Sum of event RMS amplitude times duration in uV s. Zero when no events.',
    }
    stage_descriptions = {
        'W': 'wake', 'N1': 'N1', 'N2': 'N2', 'N3': 'N3 (original N4 converted to N3 by PSGReader)',
        'N2N3': 'N2 and N3 (original N4 converted to N3 by PSGReader)',
        'NREM': 'N1, N2 and N3 (original N4 converted to N3 by PSGReader)',
        'R': 'REM', 'Unscored': 'unscored',
    }
    for column in columns:
        for suffix, description in (
            ('_analyzed_sec', 'Analyzed time in seconds within selected detection periods and signal coverage, excluding previously selected invalid events.'),
            ('_artifact_sec', 'Detected artifact time in seconds within the analyzed time.'),
            ('_artifact_percent', 'Percentage of analyzed time covered by detected artifacts; empty when analyzed time is zero.'),
        ):
            if column.endswith(suffix):
                prefix = column[:-len(suffix)]
                period, _, stage = prefix.partition('_')
                stage_label = stage_descriptions[stage] if stage in STAGES else 'all selected stages'
                if period == 'total':
                    period_label = 'Entire analyzed recording, including time beyond the configured cycle and clock-hour limits'
                elif period.startswith('cyc'):
                    period_label = f"Sleep cycle {period[3:]}"
                elif period == 'clock' and stage.startswith('h'):
                    hour, _, stage = stage.partition('_')
                    period_label = f"Clock hour {hour[1:]} from the first scored stage in cycle 1 (or the first scored stage if cycle 1 contains none)"
                    stage_label = stage_descriptions[stage] if stage in STAGES else 'all selected stages'
                else:
                    period_label = prefix
                descriptions[column] = f'{period_label}, {stage_label}: {description}'
                break
    info = pd.DataFrame([
        {'column': column, 'description': descriptions.get(column, column.replace('_', ' '))}
        for column in columns
    ])
    info.to_csv(path.with_name(path.stem + '_info.tsv'), sep='\t', index=False, encoding='utf-8')

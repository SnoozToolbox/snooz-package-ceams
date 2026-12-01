"""Documentation for artifact cohort and event exports."""

import pandas as pd


def write_info_file(path, columns):
    descriptions = {
        'filename': 'Recording filename without path and extension.',
        'id1': 'First subject identifier.',
        'id2': 'Second subject identifier.',
        'selected_channels': 'Complete list of selected EEG channels for this recording.',
        'channel': 'EEG channel characterized by this row.',
        'chan_label': 'The label of the channel.',
        'chan_fs': 'The sampling rate (Hz) of the channel.',
        'event_count': 'Number of final detected events on this channel.',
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
    info = pd.DataFrame([
        {'column': column, 'description': descriptions.get(column, column.replace('_', ' '))}
        for column in columns
    ])
    info.to_csv(path.with_name(path.stem + '_info.tsv'), sep='\t', index=False, encoding='utf-8')

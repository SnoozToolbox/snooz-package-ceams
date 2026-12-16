"""Documentation for artifact cohort and event exports."""

import pandas as pd

from CEAMSModules.ArtifactDetails.ArtifactDetailsStats import STAGES


EVENT_DESCRIPTIONS = {
    'filename': 'Recording filename without path and extension.',
    'id1': 'First subject identifier.',
    'id2': 'Second subject identifier.',
    'group': 'Artifact event group.',
    'name': 'Artifact event name.',
    'channel': 'EEG channel characterized by this row.',
    'start_sec': 'Event start in seconds from the recording start.',
    'duration_sec': 'Event duration in seconds.',
    'stage': 'Sleep stage at the start of the exported event segment (0=W, 1=N1, 2=N2, 3=N3, 5=REM, 9=unscored); empty when no stage covers the start.',
    'cycle': 'Sleep cycle number at the start of the exported event segment, numbered chronologically from 1; empty outside a cycle.',
    'amp_pkpk_uV': 'Maximum minus minimum filtered EEG amplitude in uV.',
    'amp_rms_uV': 'Root mean square of the filtered EEG samples in uV.',
    'rms_dur_uVsec': 'Event RMS amplitude multiplied by its duration in uV s.',
}


def write_info_file(path, columns):
    descriptions = {
        **EVENT_DESCRIPTIONS,
        'selected_channels': 'Complete list of selected EEG channels for this recording.',
        'chan_label': 'The label of the channel.',
        'chan_fs': 'The sampling rate (Hz) of the channel.',
        'channel_exclusion_enabled': 'Whether automatic channel exclusion was enabled.',
        'channel_exclusion_threshold_percent': 'Artifact percentage threshold for exclusion (default 10%). Values at or above the threshold qualify.',
        'channel_exclusion_stages': 'Sleep stages tested separately for exclusion. Any selected stage can trigger exclusion.',
        'channel_exclusion_cycles': 'Sleep cycles tested individually in addition to each selected stage total over the entire analyzed recording. Empty means stage totals only.',
        'channel_previously_excluded': 'True if the channel already had an art_snooz_channel marker before this run.',
        'channel_excluded': 'True if any selected stage reaches the threshold overall or in any selected cycle, False otherwise. Blank when disabled or no selected period is analyzable. True replaces individual detections with a full-channel annotation and omits them from the detailed report. Cohort statistics are computed before this filtering.',
        'sleep_cycle_count': 'Total number of sleep cycles, including cycles beyond the configured reporting limit.',
        'mean_duration_sec': 'Arithmetic mean event duration in seconds. Empty when no events.',
        'mean_amp_pkpk_uV': 'Arithmetic mean event peak-to-peak amplitude in uV. Empty when no events.',
        'mean_amp_rms_uV': 'Arithmetic mean event RMS amplitude in uV. Empty when no events.',
        'sum_rms_dur_uVsec': 'Sum of event RMS amplitude times duration in uV s. Zero when no events.',
        'flatline_threshold_val': 'Flatline power threshold in uV squared.',
        'high_freq_burst_thresholdA': 'High frequency burst fixed threshold: multiple of the standard deviation of log10 power.',
        'high_freq_burst_thresholdB': 'High frequency burst adaptive threshold: multiple of the baseline median power.',
        'high_freq_burst_thresholdC': 'High frequency burst ratio of 25-64 Hz power to 8-64 Hz power.',
        'persistent_noise_thresholdA': 'Persistent noise fixed threshold: multiple of the standard deviation of log10 power.',
        'persistent_noise_thresholdB': 'Persistent noise ratio of 25-64 Hz power to 1-64 Hz power.',
        'power_line_thresholdA': 'Power line fixed threshold: multiple of the standard deviation of log10 power.',
        'power_line_thresholdB': 'Power line power ratio threshold.',
        'power_line_frequency': 'Power line frequency in Hz, as last applied in detector settings (50 or 60).',
        'baseline_variation_threshold_val': 'Baseline variation fixed threshold: multiple of the standard deviation of log10 power.',
        'muscle_event_name_eeg': 'Event name for muscle artifacts detected using EEG alone.',
        'muscle_event_name_eeg_emg': 'Event name for muscle artifacts detected using EEG and EMG.',
        'muscle_thresholdA': 'Muscle artifact high EEG threshold: multiple of the baseline median power.',
        'muscle_thresholdB': 'Muscle artifact EMG threshold: multiple of the baseline median power.',
        'muscle_thresholdC': 'Muscle artifact low EEG threshold: multiple of the baseline median power.',
        'artifact_output_new_event_group': 'Common output event group; empty when detector-specific labels are used.',
        'artifact_output_new_event_name': 'Common output event name; empty when detector-specific labels are used.',
    }
    for prefix, label in (
        ('flatline', 'Flatline'),
        ('high_freq_burst', 'High frequency burst'),
        ('persistent_noise', 'Persistent noise'),
        ('power_line', 'Power line contamination'),
        ('baseline_variation', 'Baseline variation'),
        ('muscle', 'Muscle artifact'),
    ):
        descriptions[f'{prefix}_activation'] = f'{label} detector activation state.'
        descriptions[f'{prefix}_event_group'] = f'{label} event group.'
        if prefix != 'muscle':
            descriptions[f'{prefix}_event_name'] = f'{label} event name.'
    stage_descriptions = {
        'W': 'wake', 'N1': 'N1', 'N2': 'N2', 'N3': 'N3',
        'N2N3': 'N2 and N3',
        'NREM': 'N1, N2 and N3',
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

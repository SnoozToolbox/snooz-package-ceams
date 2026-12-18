"""Time-based artifact quality control statistics."""

import numpy as np

from CEAMSModules.PSGReader import commons
from CEAMSModules.EventReader.manage_events import (
    event_intervals as _intervals,
    intersect_intervals as _intersect,
    subtract_intervals as _subtract,
    union_intervals as _union,
)


STAGES = {
    'W': {'0'}, 'N1': {'1'}, 'N2': {'2'}, 'N3': {'3'},
    'N2N3': {'2', '3'}, 'NREM': {'1', '2', '3'},
    'R': {'5'}, 'Unscored': {'9'},
}


def _union(intervals):
    merged = []
    for start, end in sorted(intervals):
        if end <= start:
            continue
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(end, merged[-1][1]))
        else:
            merged.append((start, end))
    return merged


def _intersect(first, second):
    result = []
    i = j = 0
    while i < len(first) and j < len(second):
        start = max(first[i][0], second[j][0])
        end = min(first[i][1], second[j][1])
        if start < end:
            result.append((start, end))
        if first[i][1] <= second[j][1]:
            i += 1
        else:
            j += 1
    return result


def _subtract(intervals, excluded):
    result = []
    j = 0
    for start, end in intervals:
        while j < len(excluded) and excluded[j][1] <= start:
            j += 1
        cursor = start
        k = j
        while k < len(excluded) and excluded[k][0] < end:
            left, right = excluded[k]
            if left > cursor:
                result.append((cursor, min(left, end)))
            cursor = max(cursor, right)
            if cursor >= end:
                break
            k += 1
        if cursor < end:
            result.append((cursor, end))
    return result


def _intervals(events):
    result = []
    for event in events.itertuples(index=False):
        start = float(event.start_sec)
        duration = float(event.duration_sec)
        if not np.isfinite(start) or not np.isfinite(duration) or duration <= 0 or not np.isfinite(start + duration):
            raise ValueError('Interval starts must be finite and durations must be positive and finite.')
        result.append((start, start + duration))
    return _union(result)


def _selected_events(events, groups, names):
    groups = groups.split(',') if groups else []
    names = names.split(',') if names else []
    if groups and names and len(groups) != len(names):
        raise ValueError('Excluded event groups and names must have the same length.')
    if groups and names:
        pairs = set(zip(groups, names))
        return events.loc[
            [(group, name) in pairs for group, name in zip(events['group'], events['name'])]
        ]
    if groups:
        return events[events['group'].isin(groups)]
    if names:
        return events[events['name'].isin(names)]
    return events.iloc[0:0]


def _selected_exclusions(events, groups, names, channel):
    selected = _selected_events(events[events['channels'] == channel], groups, names)
    return _intervals(selected)


def compute_quality_stats(stages_cycles, detection_periods, events, exclusion_groups,
                          exclusion_names, signals, detections, max_cycles, max_hours):
    """Intersect detection periods, signal coverage, stages, cycles and artifacts."""

    #-----------------------------------------------------------------------------------
    # Sleep stages and cyles extraction
    #-----------------------------------------------------------------------------------  
    stages = stages_cycles[stages_cycles['group'] == commons.sleep_stages_group].copy()
    cycles = stages_cycles[stages_cycles['group'] == commons.sleep_cycle_group].sort_values('start_sec')
    cycle_intervals = [(float(row.start_sec), float(row.start_sec) + float(row.duration_sec))
                       for row in cycles.itertuples(index=False)]
    _intervals(cycles)
    for previous, current in zip(cycle_intervals, cycle_intervals[1:]):
        if current[0] < previous[1]:
            raise ValueError('Sleep cycles overlap.')

    stage_intervals = {}
    stages['name'] = stages['name'].astype(str)
    for stage in stages['name'].unique():
        stage_intervals[stage] = _intervals(stages[stages['name'] == stage])
    all_stages = _intervals(stages)

    # Detection periods intersected with scored sleep stages.
    # Sleep stages selected by the user to detect artifacts within.
    detection_domain = _intersect(_intervals(detection_periods), all_stages)

    # Time intervals covered by the current channel's signal segments.
    #   tuple list of (start_time, end_time) for each signal segment
    coverage = _union([(float(signal.start_time),
                        float(signal.start_time) + len(signal.samples) / signal.sample_rate)
                       for signal in signals])
    
    # Analyzable detection time with signal coverage, before removing exclusions.
    #   Union between signals and stages
    #   tuple list of (start_time, end_time) for each analyzable detection period
    domain = _intersect(detection_domain, coverage)

    #-----------------------------------------------------------------------------------
    # Extract artifact group and name from events
    #-----------------------------------------------------------------------------------
    channel = signals[0].channel
    excluded = _selected_exclusions(events, exclusion_groups, exclusion_names, channel)
    domain = _subtract(domain, excluded)
    artifacts = _intersect(domain, _intervals(detections))

    #-----------------------------------------------------------------------------------
    # Compute statistics for each period and sleep stage
    #-----------------------------------------------------------------------------------
    first_cycle_stage = _intersect(all_stages, cycle_intervals[:1]) if cycle_intervals else []
    clock_start = first_cycle_stage[0][0] if first_cycle_stage else (all_stages[0][0] if all_stages else None)

    # Total
    periods = [('total', None)]

    # Cycles
    periods += [(f'cyc{i + 1}', [cycle_intervals[i]] if i < len(cycle_intervals) else [])
                for i in range(max_cycles)]
    
    # Clock hours
    periods += [(f'clock_h{i + 1}', [(clock_start + i * 3600, clock_start + (i + 1) * 3600)]
                 if clock_start is not None else []) for i in range(max_hours)]

    # Accumulate statistics for each period and sleep stage
    stats = {'sleep_cycle_count': len(cycle_intervals)}
    for label, period in periods:
        for stage, names in [('', None), *STAGES.items()]:
            selected = domain if period is None else _intersect(domain, period)
            if names is not None:
                selected_stages = _union([interval for name in names for interval in stage_intervals.get(name, [])])
                selected = _intersect(selected, selected_stages)
            corrupted = _intersect(selected, artifacts)
            analyzed_sec = sum(end - start for start, end in selected)
            artifact_sec = sum(end - start for start, end in corrupted)
            prefix = f'{label}_{stage}' if stage else label
            stats[f'{prefix}_analyzed_sec'] = analyzed_sec
            stats[f'{prefix}_artifact_sec'] = artifact_sec
            stats[f'{prefix}_artifact_percent'] = 100 * artifact_sec / analyzed_sec if analyzed_sec else np.nan
    return stats

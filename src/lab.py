"""Offline security analytics demonstrations; synthetic inputs only."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import hashlib
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def behavior_alerts(baseline, observations, threshold=0.5):
    counts = defaultdict(lambda: [0, 0])
    for row in baseline:
        counts[row['process']][0] += int(row['connected'])
        counts[row['process']][1] += 1
    alerts = []
    for row in observations:
        name, connected = row['process'], row['connected']
        if name not in counts:
            if connected:
                alerts.append({'process': name, 'reason': 'new connected process'})
            continue
        positive, total = counts[name]
        probability = positive / total if connected else 1 - positive / total
        if probability < threshold:
            alerts.append({'process': name, 'observed_connected': connected,
                           'baseline_probability': probability})
    return alerts


def flow_summary(packets):
    totals = defaultdict(lambda: [0, 0])
    for p in packets:
        a, b = sorted((p['src'], p['dst']))
        totals[(a, b)][int(p['src'] != a)] += p['bytes']
    return [{'endpoint_a': a, 'endpoint_b': b, 'a_to_b_bytes': x,
             'b_to_a_bytes': y} for (a, b), (x, y) in sorted(totals.items())]


def failed_logons(events):
    return dict(Counter(e['account'] for e in events if e['event_id'] == 4625))


def file_digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def decoy_demo():
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'synthetic-decoy.txt'
        path.write_text('Synthetic lab decoy', encoding='utf-8')
        original = file_digest(path)
        path.write_text('Simulated modification', encoding='utf-8')
        return {'content_changed': file_digest(path) != original}


def run():
    data = json.loads((ROOT / 'data' / 'synthetic_events.json').read_text(encoding='utf-8'))
    return {'behavior_alerts': behavior_alerts(data['baseline'], data['observations']),
            'network_flows': flow_summary(data['packets']),
            'failed_logons': failed_logons(data['events']),
            'decoy_integrity': decoy_demo()}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    print(json.dumps(run(), indent=2))

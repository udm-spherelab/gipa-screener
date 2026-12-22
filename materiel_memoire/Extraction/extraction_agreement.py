"""Calculate pairwise agreement from the counts in Tables S3 and S4."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAIRS = ('r1_r2', 'r1_ai', 'r2_ai')


def estimate(sample, label, rows):
    n = sum(int(r['n']) for r in rows)
    result = dict(sample=sample, variable=label, n=n)
    scores = []
    for key in PAIRS:
        count = sum(int(r[key]) for r in rows)
        po = count / n
        scores.append(2 * po - 1)
        result[key + '_count'] = count
        result[key + '_agreement'] = round(po, 6)
        result[key + '_pabak'] = round(scores[-1], 6)
    result['mean_pabak'] = round(sum(scores) / 3, 6)
    result['human_ai_mean_pabak'] = round(sum(scores[1:]) / 2, 6)
    return result


def write(name, rows):
    with (ROOT / 'results' / name).open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def main():
    (ROOT / 'results').mkdir(exist_ok=True)
    with (ROOT / 'data' / 'reported_unanimity.csv').open(encoding='utf-8') as source:
        reported = {r['sample']: r for r in csv.DictReader(source)}
    details, totals, checks = [], [], []
    for sample in ('validation', 'post_validation'):
        with (ROOT / 'data' / (sample + '_counts.csv')).open(encoding='utf-8') as source:
            rows = list(csv.DictReader(source))
        if len(rows) != 30 or len({r['variable'] for r in rows}) != 30:
            raise ValueError('Expected 30 distinct variables')
        for row in rows:
            if int(row['n']) != 5 or any(not 0 <= int(row[k]) <= 5 for k in PAIRS):
                raise ValueError(row)
            details.append(estimate(sample, row['variable'], [row]))
        total = estimate(sample, 'All variables', rows)
        totals.append(total)
        # The three pairwise counts are margins of sets of agreeing articles.
        lower, upper = 0, 0
        for row in rows:
            counts = [int(row[key]) for key in PAIRS]
            lower += max(0, sum(counts) - 2 * int(row['n']))
            upper += min(counts)
        n = total['n']
        reported_count = int(reported[sample]['reported_unanimous'])
        if int(reported[sample]['decisions']) != n:
            raise ValueError('Inconsistent sample denominator')
        checks.append(dict(sample=sample, decisions=n, reported_unanimous=reported_count,
                           reported_percent=round(100 * reported_count / n, 1),
                           lower_bound=lower, upper_bound=upper,
                           within_bounds=lower <= reported_count <= upper))
    write('by_variable.csv', details)
    write('overall.csv', totals)
    write('unanimity_check.csv', checks)


if __name__ == '__main__':
    main()

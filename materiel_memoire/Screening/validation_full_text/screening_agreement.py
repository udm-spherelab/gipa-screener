"""Reproduce the full-text screening analyses from the recorded scores."""

import csv
from math import sqrt
from statistics import NormalDist
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(filename, size, fields, allowed):
    with (ROOT / "data" / filename).open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    records = {row["record_id"]: row for row in rows}
    if len(rows) != size or len(records) != size or "" in records:
        raise ValueError(f"Check record identifiers in {filename}")
    for row in rows:
        for field in fields:
            row[field] = int(row[field])
            if row[field] not in allowed:
                raise ValueError(f"Invalid {field} for {row['record_id']}")
    return records


def write_table(name, rows):
    with (ROOT / "results" / name).open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def ratio(a, b):
    return round(a / b, 6) if b else "NA"


def wilson(successes, total):
    if total == 0:
        return "NA", "NA"
    z = NormalDist().inv_cdf(0.975)
    p = successes / total
    center = successes + z**2 / 2
    half = z * sqrt(total * p * (1 - p) + z**2 / 4)
    return tuple(round((center + sign * half) / (total + z**2), 6) for sign in (-1, 1))


def agreement(sample, comparison, reference, calls):
    n = len(reference)
    if n != len(calls):
        raise ValueError("Unequal sample sizes")
    tp = sum(x and y for x, y in zip(reference, calls))
    fn = sum(reference) - tp
    fp = sum(calls) - tp
    tn = n - tp - fn - fp
    observed = (tp + tn) / n
    expected = ((tp + fn) * (tp + fp) + (tn + fp) * (tn + fn)) / n**2
    sl, su = wilson(tp, tp + fn)
    tl, tu = wilson(tn, tn + fp)
    denom = sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn))
    return dict(sample=sample, comparison=comparison, n=n, tp=tp, tn=tn, fp=fp, fn=fn,
                agreement=round(observed, 6), kappa=ratio(observed - expected, 1 - expected),
                pabak=round(2 * observed - 1, 6), sensitivity=ratio(tp, tp + fn),
                specificity=ratio(tn, tn + fp), ppv=ratio(tp, tp + fp),
                npv=ratio(tn, tn + fn), mcc=ratio(tp * tn - fp * fn, denom),
                sensitivity_low=sl, sensitivity_high=su, specificity_low=tl, specificity_high=tu)


def main():
    fields = ["r1_score", "r2_score", "consensus_score"]
    runs = [f"run_{i:02}" for i in range(1, 11)]
    human = load("ft_validation_human_ratings.csv", 40, fields, {1, 2, 3})
    ai = load("ft_validation_ai_runs.csv", 40, runs, {1, 3})
    post = load("ft_post_validation_ratings.csv", 40, fields + ["ai_score"], {1, 2, 3})
    if set(human) != set(ai):
        raise ValueError("Validation identifiers differ")
    rows = list(human.values()) + list(post.values())
    dois = {row["doi"].strip().lower() for row in rows}
    if len(dois) != 80 or "" in dois:
        raise ValueError("Duplicate or missing DOI")
    if any(row["consensus_score"] == 2 for row in rows) or any(
            row["ai_score"] == 2 for row in post.values()):
        raise ValueError("A final decision is missing")

    ref = [row["consensus_score"] == 3 for row in human.values()]
    votes = [sum(ai[key][run] == 3 for run in runs) for key in human]
    if 5 in votes:
        raise ValueError("Unexpected tie in full-text screening")
    results = [agreement("validation", "majority_vote", ref, [v > 5 for v in votes])]
    for field in fields[:2]:
        decided = [row for row in human.values() if row[field] in (1, 3)]
        results.append(agreement("validation", field,
                                 [row["consensus_score"] == 3 for row in decided],
                                 [row[field] == 3 for row in decided]))
    for run in runs:
        results.append(agreement("validation", run, ref, [ai[k][run] == 3 for k in human]))
    results.append(agreement("post_validation", "ai_score", 
                             [r["consensus_score"] == 3 for r in post.values()],
                             [r["ai_score"] == 3 for r in post.values()]))

    n, k = len(votes), len(runs)
    p = sum(votes) / (n * k)
    expected = p**2 + (1 - p)**2
    observed = sum(v*(v-1) + (k-v)*(k-v-1) for v in votes) / (n*k*(k-1))
    stability = dict(records=n, runs=k, unanimous=sum(v in (0, k) for v in votes),
                     ties=votes.count(k // 2), pairwise_agreement=round(observed, 6),
                     fleiss_kappa=ratio(observed - expected, 1 - expected))
    (ROOT / "results").mkdir(exist_ok=True)
    write_table("agreement.csv", results)
    write_table("run_stability.csv", [stability])


if __name__ == "__main__":
    main()

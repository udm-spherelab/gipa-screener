"""Reproduce the title and abstract screening analyses from the recorded scores."""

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
    human = load("ta_validation_human_ratings.csv", 80, fields, {1, 2, 3})
    ai = load("ta_validation_ai_runs.csv", 80, runs + ["worksheet_ai_score"], {1, 3})
    post = load("ta_post_validation_ratings.csv", 40, fields + ["ai_score"], {1, 2, 3})
    if human.keys() != ai.keys():
        raise ValueError("Validation identifiers differ between files")
    dois = [r["doi"].strip().lower() for r in [*human.values(), *post.values()]]
    if len(set(dois)) != len(dois) or not all(dois):
        raise ValueError("Missing or duplicate DOI")
    if any(2 in (r["consensus_score"], r["ai_score"]) for r in post.values()):
        raise ValueError("Post-validation decisions must be binary")

    # The one uncertain consensus rating advanced after human review.
    retained_after_review = {"ART_032"}
    if {key for key in human if human[key]["consensus_score"] == 2} != retained_after_review:
        raise ValueError("Check adjudication of uncertain consensus ratings")
    ref = [human[key]["consensus_score"] == 3 or key in retained_after_review for key in human]
    votes = [sum(ai[key][run] == 3 for run in runs) for key in human]
    majority = [count >= 5 for count in votes]
    recorded = [ai[key]["worksheet_ai_score"] == 3 for key in human]
    results = [agreement("validation", "vote_at_least_5", ref, majority),
               agreement("validation", "worksheet_ai_score", ref, recorded)]
    for field in fields[:2]:
        results.append(agreement("validation", field + "_equals_3", ref,
                                 [row[field] == 3 for row in human.values()]))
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
    audit = []
    for index, key in enumerate(human):
        audit.append(dict(record_id=key, votes_retain=votes[index],
                          votes_exclude=k-votes[index], human_retain=int(ref[index]),
                          vote_retain=int(majority[index]), worksheet_retain=int(recorded[index]),
                          decisions_differ=int(majority[index] != recorded[index])))
    write_table("validation_decisions.csv", audit)
    write_table("agreement.csv", results)
    write_table("run_stability.csv", [stability])


if __name__ == "__main__":
    main()

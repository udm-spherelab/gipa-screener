"""Reproduce the title and abstract screening analyses from the recorded scores."""

import csv
from fractions import Fraction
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
    ai = load("ta_validation_ai_runs.csv", 80, runs, {1, 3})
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
    retention_counts = [sum(ai[key][run] == 3 for run in runs) for key in human]
    results = []
    for field in fields[:2]:
        results.append(agreement("validation", field + "_equals_3", ref,
                                 [row[field] == 3 for row in human.values()]))
    for run in runs:
        results.append(agreement("validation", run, ref, [ai[k][run] == 3 for k in human]))
    results.append(agreement("post_validation", "ai_score", 
                             [r["consensus_score"] == 3 for r in post.values()],
                             [r["ai_score"] == 3 for r in post.values()]))

    n, k = len(retention_counts), len(runs)
    p = sum(retention_counts) / (n * k)
    expected = p**2 + (1 - p)**2
    observed = sum(v*(v-1) + (k-v)*(k-v-1) for v in retention_counts) / (n*k*(k-1))
    stability = dict(records=n, runs=k, unanimous=sum(v in (0, k) for v in retention_counts),
                     ties=retention_counts.count(k // 2), pairwise_agreement=round(observed, 6),
                     fleiss_kappa=ratio(observed - expected, 1 - expected))
    (ROOT / "results").mkdir(exist_ok=True)
    # Group exact kappa values before rounding for display.
    groups = {}
    for row in results:
        if row["comparison"] not in runs:
            continue
        tp, tn, fp, fn = (row[key] for key in ("tp", "tn", "fp", "fn"))
        chance = (tp + fn)*(tp + fp) + (tn + fp)*(tn + fn)
        value = Fraction(n*(tp + tn) - chance, n*n - chance)
        groups.setdefault(value, []).append(row)
    ranked = sorted(groups, key=lambda x: (-len(groups[x]), x))
    if len(ranked) > 1 and len(groups[ranked[0]]) == len(groups[ranked[1]]):
        raise ValueError("No unique modal kappa")
    mode = ranked[0]
    distribution = [
        dict(kappa=round(float(x), 6), kappa_2dp=f"{float(x):.2f}",
             frequency=len(groups[x]), total_runs=k, is_mode=int(x == mode),
             runs=" ".join(r["comparison"] for r in groups[x]))
        for x in ranked
    ]
    write_table("kappa_distribution.csv", distribution)
    # A modal kappa alone does not determine the other metrics.
    # Report them together only when all modal runs share the same counts.
    tables = {tuple(r[key] for key in ("tp", "tn", "fp", "fn")) for r in groups[mode]}
    if len(tables) != 1:
        raise ValueError("Runs with modal kappa have different confusion matrices")
    primary = dict(groups[mode][0], comparison="modal_run_kappa")
    primary["kappa_2dp"] = distribution[0]["kappa_2dp"]
    for row in results:
        row["kappa_2dp"] = f"{row['kappa']:.2f}" if row["kappa"] != "NA" else "NA"
    write_table("agreement.csv", [primary, results[-1]] + results[:-1])
    print(f"Modal validation kappa = {float(mode):.2f} ({len(groups[mode])}/{k} runs)")
    write_table("run_stability.csv", [stability])


if __name__ == "__main__":
    main()

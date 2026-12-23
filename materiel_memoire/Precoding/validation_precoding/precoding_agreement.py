"""Check the aggregate agreement statistics reported in Table 6."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SAMPLES = {"validation": 10, "post_validation": 9}
CODES = {"SUC": 9, "BAR": 10, "IMP": 6, "CON": 5, "ADV": 4, "All": 34}


def check(row):
    n = int(row["articles"]) * int(row["codes"])
    matches = [a for a in range(n + 1)
               if f"{100 * a / n:.1f}" == row["reported_agreement_pct"]]
    if len(matches) != 1:
        raise ValueError(f"Expected a unique agreement count for {row}")
    count = matches[0]
    pabak = 2 * count / n - 1
    if f"{pabak:.2f}" != row["reported_pabak"]:
        raise ValueError(f"Inconsistent PABAK for {row}")
    return dict(**row, decisions=n, inferred_agreements=count,
                inferred_disagreements=n-count,
                inferred_disagreement_pct=f"{100 * (n-count) / n:.1f}",
                calculated_pabak=f"{pabak:.6f}")


def write(filename, rows):
    with (ROOT / "results" / filename).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def check_codebook():
    with (ROOT / "data" / "precoding_codebook.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    codes = {r["code"] for r in rows}
    if len(rows) != 34 or len(codes) != 34 or "ADV0" in codes:
        raise ValueError("Expected 34 unique evaluation codes excluding ADV0")
    for dim, size in CODES.items():
        if dim != "All" and sum(r["dimension"] == dim for r in rows) != size:
            raise ValueError(f"Incorrect code count for {dim}")
    for row in rows:
        if not row["code"].startswith(row["dimension"]) or not row["description_or_markers"]:
            raise ValueError(f"Check codebook entry {row['code']}")


def main():
    check_codebook()
    dimensions, totals = [], []
    (ROOT / "results").mkdir(exist_ok=True)
    for sample, articles in SAMPLES.items():
        path = ROOT / "data" / f"precoding_{sample}.csv"
        with path.open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        if len(rows) != len(CODES) or {r["dimension"]: int(r["codes"]) for r in rows} != CODES:
            raise ValueError(f"Check the dimensions and code counts in {path.name}")
        if any(r["sample"] != sample or int(r["articles"]) != articles for r in rows):
            raise ValueError(f"Check the sample in {path.name}")
        checked = {r["dimension"]: check(r) for r in rows}
        total = checked.pop("All")
        for field in ("decisions", "inferred_agreements"):
            if sum(r[field] for r in checked.values()) != total[field]:
                raise ValueError(f"Inconsistent {field} for {sample}")
        dimensions.extend(checked.values())
        totals.append(total)
        write(f"{sample}_agreement.csv", [*checked.values(), total])
    write("agreement_by_dimension.csv", dimensions)
    write("overall_agreement.csv", totals)


if __name__ == "__main__":
    main()

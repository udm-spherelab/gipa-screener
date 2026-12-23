# AISET — Thematic pre-coding

Table 6 of the AISET manuscript reports agreement between reviewer R1 and AISET on the presence or absence of 34 codes across five dimensions. Each article contributed 34 binary decisions.

| Sample | Articles | Decisions | Observed agreement | Cohen’s κ | PABAK |
| --- | ---: | ---: | ---: | ---: | ---: |
| Validation | 10 | 340 | 95.0% | 0.86 | 0.90 |
| Post-validation | 9 | 306 | 95.8% | 0.89 | 0.92 |

## Data

The files `data/precoding_validation.csv` and `data/precoding_post_validation.csv` contain the corresponding columns of Table 6. Each file has one row per dimension and a summary row labelled `All`. The fields prefixed with `reported_` preserve the values and precision of the manuscript.

## Codebook

`data/precoding_codebook.csv` lists the 34 codes used in both samples. The theme names and available markers come from the Codebook sheets of the validation and post-validation workbooks. For CON0, CON3 and ADV1, the source provides a theme only. The description column restates that theme, as indicated in `description_source`.

BAR0 and CON0 require an explicit statement that no barrier or conflict occurred. Missing information does not qualify. ADV0 was added during deployment and falls outside the evaluation reported in Table 6.

## Arithmetic checks

Run `python precoding_agreement.py` from this directory with Python 3.9 or later. The script uses the standard library and writes four files.

- `results/validation_agreement.csv` covers the validation sample.
- `results/post_validation_agreement.csv` covers the post-validation sample.
- `results/agreement_by_dimension.csv` gives the results for each dimension in each sample.
- `results/overall_agreement.csv` gives the combined results for each sample.

The script checks codebook size, uniqueness and counts by dimension. For each row, the script multiplies the number of articles by the number of codes. It then identifies the unique integer count of agreements consistent with the percentage rounded to one decimal place. The fields prefixed with `inferred_` contain the resulting counts and percentage of disagreements. The script checks that the dimension counts sum to the sample totals and calculates prevalence-adjusted bias-adjusted kappa (PABAK) as twice the unrounded proportion of agreement minus one.

These checks assess the internal consistency of Table 6. They do not verify individual coding decisions. Cohen’s κ is transcribed from the table because the marginal counts for R1 and AISET are unavailable in Table 6.

## Verification status

The study-level worksheets yield different agreement estimates for success factors, barriers and conflict in validation and for adverse effects in post-validation. Overall post-validation agreement is 94.8% in those worksheets and 95.8% in Table 6. The figures here follow Table 6 pending review of these differences.

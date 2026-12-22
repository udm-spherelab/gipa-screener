# AISET — Agreement in structured data extraction

Two reviewers (R1 and R2) and AISET extracted 30 variables from each of five validation articles and five post-validation articles. Each sample contributed 150 article–variable comparisons per pair. The assessment concerned semantic agreement. Partial overlap qualified as agreement when the coded content conveyed the same substantive information.

## Results

| Sample | R1–R2 | R1–AISET | R2–AISET | Mean PABAK, all pairs | Mean PABAK, human–AISET pairs | Reported unanimity |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Validation | 145/150 | 131/150 | 137/150 | 0.84 | 0.79 | 130/150 (86.7%) |
| Post-validation | 143/150 | 138/150 | 144/150 | 0.89 | 0.88 | 137/150 (91.3%) |

## Data sources

The ten DOIs in `data/articles.csv` identify the two samples. The study identifier was excluded from the 30 variables assessed.

The files `data/validation_counts.csv` and `data/post_validation_counts.csv` give the number of agreements for each variable and rater pair. We converted the percentages in Supplementary Tables S3 and S4 to counts using five articles per variable. Each 20 percentage points represents one article. The columns `r1_r2`, `r1_ai` and `r2_ai` identify the pairs.

The manuscript supplies the counts in `data/reported_unanimity.csv`. Both archived workbooks contain the same article-level concordance sheet, and its totals differ from the supplementary tables. The aggregate data therefore support a consistency check on unanimity. Independent verification requires the final article-level judgements for each sample.

## Analysis

Run `python extraction_agreement.py` from this directory with Python 3.9 or later. The script uses the standard library and writes three files to `results/`.

- `by_variable.csv` gives observed agreement and prevalence-adjusted bias-adjusted kappa (PABAK) for each pair and variable.
- `overall.csv` pools the 150 decisions for each pair. PABAK equals twice observed agreement minus one. The two descriptive means use the unrounded coefficients for all three pairs and for the two human–AISET pairs, respectively.
- `unanimity_check.csv` compares the reported number of unanimous decisions with the range allowed by the pairwise counts.

For a variable with pairwise agreement counts a, b and c across five articles, at least max(0, a + b + c − 10) and at most min(a, b, c) articles can have all three agreements. Summing these bounds over the 30 variables gives 118–130 decisions at validation and 126–137 at post-validation. Both reported counts fall at the upper bound. The pairwise totals alone do not identify which articles contributed to each overlap.

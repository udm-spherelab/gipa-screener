# AISET — Agreement in structured data extraction

Two reviewers (R1 and R2) and AISET extracted 30 variables from each of five articles in the validation sample and five further articles in the post-validation sample. Each pair of raters contributed 150 comparisons per sample. Partial overlap counted as agreement when the extracted information conveyed the same substantive meaning.

| Sample | R1–R2 | R1–AISET | R2–AISET | Mean PABAK across all pairs | Mean PABAK across human–AISET pairs | Reported unanimity |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Validation | 145/150 | 131/150 | 137/150 | 0.84 | 0.79 | 130/150 (86.7%) |
| Post-validation | 143/150 | 138/150 | 144/150 | 0.89 | 0.88 | 137/150 (91.3%) |

## Calculations

Run `python extraction_agreement.py` from this directory with Python 3.9 or later. The script uses the standard library and regenerates two tables.

- `results/by_variable.csv` gives the number of agreements, the proportion of agreement and prevalence-adjusted bias-adjusted kappa (PABAK) for each pair and variable.
- `results/overall.csv` pools the 150 comparisons for each pair within each sample. The last two columns give the reported unanimity count and its proportion.

For each pair, PABAK equals twice the proportion of agreement minus one. The two descriptive means use the unrounded coefficients for all three pairs and for the two human–AISET pairs, respectively. The CSV files express proportions on a scale from 0 to 1.

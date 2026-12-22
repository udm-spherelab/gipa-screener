# AISET — Full-text screening

These data cover the full-text screening analyses in Table 4 and Figure 2b. The validation and post-validation samples each contain 40 articles. The 80 DOIs are distinct and do not overlap with the 40 in-context examples.

## Source data

| File in `data/` | Contents |
| --- | --- |
| `ft_validation_human_ratings.csv` | DOI, individual reviewer scores and human consensus |
| `ft_validation_ai_runs.csv` | Ten GPT-5-nano runs per article, in their original order |
| `ft_post_validation_ratings.csv` | DOI, reviewer scores, human consensus and the single deployment decision |

The local identifiers in `record_id` follow the order of the classification worksheets. Join the validation files on this field. The ten runs were matched by DOI. The two stability workbooks contain identical scores for all 400 decisions.

The classification worksheets supply the DOI (column C), reviewer scores (D and E), human consensus (H) and post-validation model score (I). A score of 1 denotes exclusion, 2 denotes uncertainty requiring review and 3 denotes inclusion. The human consensus is binary for all 80 articles.

## Agreement with human consensus

During validation, 38 articles received unanimous decisions. The remaining two received three and seven votes for inclusion, respectively. The majority decision matched column I of the validation worksheet for all 40 articles. Post-validation used one decision per article.

| Sample | True positives | True negatives | False positives | False negatives | Agreement | Cohen’s κ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Validation | 17 | 21 | 1 | 1 | 95.0% | 0.90 |
| Post-validation | 19 | 20 | 1 | 0 | 97.5% | 0.95 |

For Figure 2b, the script compares each reviewer’s definite ratings with the corresponding human consensus. This calculation reproduces the reported estimates for R1 (40 ratings, κ = 0.85) and R2 (35 ratings, κ = 0.94). Five uncertain R2 scores remain in the data and are omitted only from the R2 comparison. Each model run and the majority vote use all 40 articles.

## Reproduction

Run `python screening_agreement.py` in this directory with Python 3.9 or later. The script uses the standard library and analyses the recorded decisions offline. It regenerates both files in `results/`.

- `agreement.csv` contains the confusion matrices, observed agreement, Cohen’s kappa, prevalence-adjusted bias-adjusted kappa (PABAK), sensitivity, specificity, positive and negative predictive values (PPV and NPV), and Matthews correlation coefficient (MCC). The lower and upper limits for sensitivity and specificity are Wilson 95% confidence limits.
- `run_stability.csv` reports unanimous decisions, ties, mean pairwise agreement and Fleiss’ kappa across the ten runs.

The positive class is inclusion. PABAK equals twice observed agreement minus one. The script rounds estimates to six decimal places after calculation.

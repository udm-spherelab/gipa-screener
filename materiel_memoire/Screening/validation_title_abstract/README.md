# AISET — Title and abstract screening

This directory contains the screening decisions for 80 validation records and 40 post-validation records from a systematic review of participation in urban greening. The unit of analysis is a bibliographic record. A positive decision advances a record to full-text review.

## Data

| File in `data/` | Records | Contents |
| --- | ---: | --- |
| `ta_validation_human_ratings.csv` | 80 | DOI, independent ratings and human consensus |
| `ta_validation_ai_runs.csv` | 80 | Ten GPT-5-nano decisions per record and the AI score recorded in the classification worksheet |
| `ta_post_validation_ratings.csv` | 40 | DOI, screening identifier, independent ratings, human consensus and one model decision per record |

Join the two validation files on `record_id`. In the post-validation file, `record_id` identifies the record within the sample and `screening_id` links it to the screening corpus. Each post-validation abstract matched exactly one of the 4,169 abstracts in that corpus. None of the 40 DOIs occurred among the 160 development and validation records.

The fields `r1_score` and `r2_score` contain the reviewers’ independent ratings. The human reference is `consensus_score`. A score of 1 indicates exclusion, 2 indicates uncertainty requiring human review and 3 indicates advancement. Model decisions (`run_01` through `run_10` and `ai_score`) take values 1 or 3. The original worksheet score (`worksheet_ai_score`) is retained for provenance and excluded from the analysis.

## Validation result

**Cohen’s κ = 0.82** was the most frequent coefficient across ten runs of prompt v3. Runs 1, 3, 8 and 10 each yielded κ = 0.817518. The script calculates Cohen’s κ against the same human reference for each run, counts identical values before rounding and reports the mode to two decimal places.

All four runs with the modal coefficient yielded 15 true positives, 60 true negatives, four false positives and one false negative. The first row of `results/agreement.csv` reports the metrics shared by these runs. They agreed with the reference on 75 of 80 records. The individual classifications varied across these four runs.

Post-validation used one deployment decision per record and yielded κ = 0.84 (38 agreements in 40 records).

## Human reference

The human reference comprises 15 validation records with a consensus score of 3 and one record (ART_032) retained after human review of a score of 2. The script applies that adjudication only to ART_032. For the individual reviewer comparisons in Figure 2a, counting only an initial score of 3 as a positive rating reproduces the reported kappa estimates (R1, 0.78 and R2, 0.73). These comparisons describe initial ratings before adjudication.

## Reproduction

Run `python screening_agreement.py` with Python 3.9 or later. The script uses only the standard library and regenerates the following files in `results/`.

| File | Contents |
| --- | --- |
| `agreement.csv` | Modal validation result, single-run post-validation, reviewer comparisons and ten individual runs |
| `kappa_distribution.csv` | Frequency and run identifiers for each distinct coefficient |
| `run_stability.csv` | Unanimity, ties, mean pairwise agreement and Fleiss’ kappa across runs |

The confusion matrix counts true positives (tp), true negatives (tn), false positives (fp) and false negatives (fn). Proportions range from 0 to 1. The lower and upper bounds for sensitivity and specificity are Wilson 95% confidence limits. PPV and NPV denote positive and negative predictive values. MCC denotes the Matthews correlation coefficient. Prevalence-adjusted bias-adjusted kappa (PABAK) equals twice the observed agreement minus one.

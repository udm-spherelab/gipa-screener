# AISET — Title and abstract screening

This directory contains the screening decisions for 80 validation records and 40 post-validation records from a systematic review of participation in urban greening. The unit of analysis is a bibliographic record. A positive decision advances a record to full-text review.

## Data

| File in `data/` | Records | Contents |
| --- | ---: | --- |
| `ta_validation_human_ratings.csv` | 80 | DOI, independent ratings and human consensus |
| `ta_validation_ai_runs.csv` | 80 | Ten GPT-5-nano decisions per record and the AI score recorded in the classification worksheet |
| `ta_post_validation_ratings.csv` | 40 | DOI, screening identifier, independent ratings, human consensus and one model decision per record |

Join the two validation files on `record_id`. In the post-validation file, `record_id` identifies the record within the sample and `screening_id` links it to the screening corpus. Each post-validation abstract matched exactly one of the 4,169 abstracts in that corpus. None of the 40 DOIs occurred among the 160 development and validation records.

The fields `r1_score` and `r2_score` contain the reviewers’ independent ratings. The human reference is `consensus_score`. A score of 1 indicates exclusion, 2 indicates uncertainty requiring human review and 3 indicates advancement. Model decisions (`run_01` through `run_10` and `ai_score`) take values 1 or 3. The files retain the original scores.

## Screening decisions

The calibration-informed validation used ten runs of prompt v3. A record advanced to full-text screening if at least five runs favoured retention. All three split votes (9/1, 6/4 and 5/5) therefore led to retention. The other 77 records received unanimous decisions. Post-validation used the original single-run decisions from deployment.

The human reference comprises 15 validation records with a consensus score of 3 and one record (ART_032) retained after human review of a score of 2. The script applies that adjudication only to ART_032. For the individual reviewer comparisons in Figure 2a, counting only an initial score of 3 as a positive rating reproduces the reported kappa estimates (R1, 0.78 and R2, 0.73). These comparisons describe initial ratings before adjudication.

## Table 2 and Figure 2a

| Source of AI decision | Agreement | Cohen’s κ |
| --- | ---: | ---: |
| Validation, at least five votes for retention | 74/80 | 0.786 |
| Validation, AI score in the classification worksheet | 75/80 | 0.818 |
| Post-validation, single run | 38/40 | 0.844 |

The first two rows differ only for ART_134. Five of ten runs favoured retention. The human consensus and the AI score in column I of the validation worksheet both indicate exclusion. The manuscript’s voting rule therefore yields one additional false positive. The worksheet contains 19 positive decisions, compared with 20 under the voting rule. Column I matches runs 8 and 10 on all 80 records. Its origin cannot be inferred from this match. The worksheet scores reproduce the validation estimates in Table 2 and the aggregate kappa in Figure 2a. The field `worksheet_ai_score` preserves column I separately from the ten runs.

## Reproducing the analysis

Run `python screening_agreement.py` from this directory with Python 3.9 or later. The script uses the standard library and reads the recorded decisions offline. It replaces three tables in `results/`.

- `validation_decisions.csv` lists the vote counts, binary human reference after review, decision under the manuscript rule and recorded worksheet decision. In this table, 1 indicates retention and 0 indicates exclusion. Filter `decisions_differ` to 1 to locate the discrepancy.
- `agreement.csv` compares each decision series with human consensus. The first two rows correspond to the two validation calculations above. The remaining rows cover the two reviewers, each validation run and the single post-validation run.
- `run_stability.csv` reports unanimity, ties, mean pairwise agreement and Fleiss’ kappa across the ten validation runs.

The confusion matrix counts true positives (tp), true negatives (tn), false positives (fp) and false negatives (fn). Proportions range from 0 to 1. The lower and upper bounds for sensitivity and specificity are Wilson 95% confidence limits. PPV and NPV denote positive and negative predictive values. MCC denotes the Matthews correlation coefficient. Prevalence-adjusted bias-adjusted kappa (PABAK) equals twice the observed agreement minus one.

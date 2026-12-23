# Thematic pre-coding

[AISET overview](../README.md) · [Structured extraction](../Extraction/README.md)

AISET proposes thematic codes for passages extracted from each article. A reviewer checks the proposed assignments against the source material. The [evaluation codebook](validation_precoding/data/precoding_codebook.csv) covers 34 codes across five dimensions.

## Read and check Table 6

The [validation data](validation_precoding/data/precoding_validation.csv) cover 10 articles and 340 binary decisions. The [post-validation data](validation_precoding/data/precoding_post_validation.csv) cover nine articles and 306 decisions. Each decision records whether a given code applies to one article.

From `Precoding/`, run `python validation_precoding/precoding_agreement.py` with Python 3.12. The script uses the standard library and writes four tables to `validation_precoding/results/`.

| Output | Contents |
| --- | --- |
| `validation_agreement.csv` | Validation results by dimension and overall |
| `post_validation_agreement.csv` | Post-validation results by dimension and overall |
| `agreement_by_dimension.csv` | Both samples by dimension |
| `overall_agreement.csv` | One summary row per sample |

## Pre-code new passages

Follow the [API setup guidance](../README.md). The model script uses `openai` and `python-dotenv`. Make the following copies in a separate working directory.

| Archived file | Local filename |
| --- | --- |
| [Pre-coding script](Precoding%20run_precoding.py) | `run_precoding.py` |
| [Version 1 prompt](Precoding%20prompt_precoding_v1.py) | `prompt_precoding_v1.py` |
| [16 annotated examples](Precoding%20few_shot_examples_precoding.json) | `few_shot_examples_precoding.json` |

The 16 [annotated examples](Precoding%20few_shot_examples_precoding.json) retain the original `article_ref`, five sets of code assignments and `emergent_themes`. We added a `doi` field to each entry using the extraction register. The DOI identifies the source and is excluded from model messages.

Fill only `passages` in a local copy. Use the reviewed extraction text for the matching article. The `build_input` function in the prompt module assembles the five labelled sections into one string. The following layout shows where to insert each passage.

```text
H_succ: [success factors]

H_barr: [barriers]

impact_participation: [impacts of participation]

conflict: [conflict and contestation]

adverse_effects: [adverse effects]
```

Replace each bracketed label with the corresponding text. Use `not reported` where the reviewed extraction contains no information. Preserve the existing code assignments, including `NR`.

Copy the reviewed extraction output to `resultats_extraction.csv`. Keep all three header rows in order (title, sections, field names). Preserve the article identifier `_article_id`, the author and year field and the following headings.

| Input field | Dimension | Codes |
| --- | --- | ---: |
| `H_succ Success factors identified` | Success factors | 9 |
| `H_barr Barriers identified` | Barriers | 10 |
| `Impact of participation` | Impacts of participation | 6 |
| `F2d Conflict and contestation` | Conflict and contestation | 5 |
| `F_adv Reported unintended adverse effects` | Adverse effects | 4 |

Run `python run_precoding.py`. Review the proposed codes in `resultats_precoding.csv` and any new themes in `emergent_themes_log.csv`. The team added ADV0 during deployment, after the 34-code evaluation.

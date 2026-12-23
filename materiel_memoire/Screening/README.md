# Study screening

[AISET overview](../README.md) · [Structured extraction](../Extraction/README.md)

Screening first identifies records for full-text review. Reviewers then assess eligibility using the full articles. The two stages use separate prompts, examples and evaluation samples.

## Check agreement

Run these commands from `Screening/` with Python 3.12. Both scripts use the standard library.

```bash
python validation_title_abstract/screening_agreement.py
python validation_full_text/screening_agreement.py
```

- [Title and abstract](validation_title_abstract/README.md) covers 80 validation records and 40 post-validation records. The script reports the most frequent rounded kappa across ten validation runs.
- [Full text](validation_full_text/README.md) covers 40 articles in each sample. The script writes agreement and run stability tables.

## Screen new records

The model components use `openai`, `pydantic` and `polars`. Full-text processing also uses `PyMuPDF`. Follow the [API setup guidance](../README.md). Keep the two working directories separate because both stages import a module named `src.prompt`.

### Complete the two JSON files

Work on local copies of the [templates](../README.md#in-context-learning-templates). Supply the original abstract in `abstract` for title screening. For full texts, fill the relevant `Objective`, `Methods` and `Results` sections. Leave an unavailable section empty.

For both stages, annotate the two eligibility criteria using JSON booleans or `null` for genuine uncertainty. Explain each judgement in the corresponding rationale. Complete the participation degree, participant types and setting according to the prompt. Keep every field name and use the DOI for the article you annotate.

### Titles and abstracts

[Version 1](Screening%20abstract%20prompt%20V1.py) and [version 2](Screening%20abstract%20prompt%20V2.py) document calibration. Copy [version 3](Screening%20abstract_prompt%20V3.py) to `src/prompt.py` in the title-and-abstract working directory.

The archive provides functions for this stage. A calling script must iterate over the input records and save the decisions.

1. Copy [the data loader](Screening%20abstract%20data.py) to `data.py` and [the analysis functions](Screening%20abstract_analyse.py) to `analyse.py`.
2. Use `load_abstracts` with a CSV containing `DOI` and `Abstract.Note`. Load the [80 annotated examples](Screening%20abstract%20exemples_en.json) with `load_examples`.
3. Pass each abstract, the examples, the model identifier and the OpenAI client to `analyze_abstract`. Pass the returned dictionary to `compute_rating`. Retain the record identifier alongside the rating and rationale.

A score of 1 indicates exclusion, 2 calls for human review and 3 advances the record to full-text review.

### Full texts

In the full-text working directory, make the following copies.

| Archived file | Local path |
| --- | --- |
| [Screening script](Screening%20Full%20text%20analyse%20run_screening.py) | `run_screening.py` |
| [Full-text prompt](Screening%20Full%20text%20prompt.py) | `src/prompt.py` |
| [40 annotated examples](Screening%20Full%20text%20exemples.json) | `in/exemples.json` |

Place PDF or TXT files in `full_texts_pdf/` and run `python run_screening.py`. The script writes a dated CSV and a log to `out/`. Check the log and any unreadable-file report before selecting articles for extraction.

# Structured data extraction

[AISET overview](../README.md) · [Screening](../Screening/README.md) · [Thematic pre-coding](../Precoding/README.md)

The [extraction grid](Extraction%20extraction_grid.csv) defines the fields collected from eligible articles. The [codebook](Extraction_grid_codebook.csv) documents the variables and coding conventions.

## Check agreement

From `Extraction/`, run `python validation_extraction/extraction_agreement.py` with Python 3.12. The script uses the standard library. It reads 30 variables across five validation articles and five post-validation articles. The [validation guide](validation_extraction/README.md) describes semantic agreement, pairwise comparisons and the separate unanimity figures.

Open `validation_extraction/results/by_variable.csv` for individual variables and `validation_extraction/results/overall.csv` for the summary.

## Extract data from new articles

Follow the [API setup guidance](../README.md). The extraction script uses `openai`, `python-dotenv`, `chromadb` and `PyMuPDF`. Copy the following files into a separate working directory.

| Archived file | Local filename |
| --- | --- |
| [Extraction script](Extraction%20run_extraction.py) | `run_extraction.py` |
| [Version 3 prompt](Extraction%20prompt_extraction_v3.py) | `prompt_extraction_v3.py` |
| [Grid](Extraction%20extraction_grid.csv) | `extraction_grid.csv` |
| [Two annotated examples](Extraction%20few_shot_examples.json) | `few_shot_examples.json` |

In both [annotated examples](Extraction%20few_shot_examples.json), only `passages` was cleared. The DOI remains in `A1` and the 30 extraction variables retain their original values. Use the DOI to locate each article and insert the supporting source passages as a single string in your local copy. Keep the existing keys and value types, including the arrays in `C5`, `D4` and `H1`. Do not add a separate `doi` field.

Place PDF or TXT files in `full_texts_pdf/` and run `python run_extraction.py` from the working directory. The script uses a 20,000-word threshold for switching to passage retrieval. It writes `extraction/resultats_extraction.csv`. Review the extracted passages and retain the original column headings for pre-coding.

## Duration and frequency of participation

The [recoding script](Extraction%20E_eng_recodification.py) and [recoded data](Extraction%20E_eng_recoded.csv) concern the temporal engagement variable. This separate analysis uses pandas and requires two local workbooks, `resultats_extraction_clean_V__1_.ods` and `E_eng_case_by_case_coding.ods`. Neither workbook is included here. The agreement analysis runs independently of this step.

# AISET study materials

AISET combines screening, structured data extraction and thematic pre-coding under human supervision. We applied this workflow to a systematic review of participatory approaches to urban greening. The [screening guide](Screening/README.md) covers the first two stages. The [extraction guide](Extraction/README.md) and [pre-coding guide](Precoding/README.md) describe how the included studies were analysed.

## Where to find the evidence

Each link below opens the validation methods, data and analysis instructions for one stage. Sample sizes refer to records at the first stage and articles thereafter.

| Stage | Validation | Post-validation | What the analysis checks |
| --- | ---: | ---: | --- |
| [Title and abstract](Screening/validation_title_abstract/README.md) | 80 | 40 | Agreement with human decisions and variation across validation runs |
| [Full text](Screening/validation_full_text/README.md) | 40 | 40 | Agreement with human decisions and variation across validation runs |
| [Structured extraction](Extraction/validation_extraction/README.md) | 5 | 5 | Agreement across 30 variables using aggregate comparison counts |
| [Thematic pre-coding](Precoding/validation_precoding/README.md) | 10 | 9 | Arithmetic consistency of the aggregate statistics in Table 6 |

## Run the analyses locally

From a working copy of `materiel_memoire`, run any of the following commands. The four scripts use the Python standard library and were tested with Python 3.12. Each script reads its own `data/` directory and writes CSV files to the corresponding `results/` directory. Rerunning a script replaces its generated tables.

```bash
python Screening/validation_title_abstract/screening_agreement.py
python Screening/validation_full_text/screening_agreement.py
python Extraction/validation_extraction/extraction_agreement.py
python Precoding/validation_precoding/precoding_agreement.py
```

These analyses require no API key. The pre-coding script carries forward the reported Cohen’s kappa. The [verification note](Precoding/validation_precoding/README.md) explains the differences between Table 6 and the available study-level worksheets.

## Run models on new material

Each stage guide lists the prompts, in-context learning examples and input files. The archived filenames include descriptive prefixes. Use separate working directories and the local filenames specified in each guide so that imports and relative paths resolve correctly.

Model calls require an OpenAI account and may incur charges. Set `OPENAI_API_KEY` in the local environment and keep credentials outside version control. Use only material you have permission to send to the service. The original full-text collection is outside this directory. Review new model outputs before using them in the next stage.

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

These analyses require no API key.

## In-context learning templates

To avoid redistributing article text, the four JSON files retain the field names and source identifiers. The article passages and study-specific annotations have been removed. The [source index](icl_sources.csv) lists 138 example positions across 134 distinct DOIs. Positions are numbered from 1 within each stage. The pre-coding DOIs were matched to the extraction register.

Before running a model, fill a local copy with text you may use and the corresponding reviewed annotations. Follow the stage guide for field formats. Keep the DOI aligned with the text if you substitute a different study. Do not use evaluation records as examples. Keep completed copies outside the public repository.

The loaders reject blank templates. The original model inputs cannot be reconstructed from identifiers alone. New examples can change model outputs. The four agreement scripts work independently of the JSON files.

## Run models on new material

Each stage guide lists the prompts, in-context learning examples and input files. The archived filenames include descriptive prefixes. Use separate working directories and the local filenames specified in each guide so that imports and relative paths resolve correctly.

Model calls require an OpenAI account and may incur charges. Set `OPENAI_API_KEY` in the local environment and keep credentials outside version control. Use only material you have permission to send to the service. The original full-text collection is outside this directory. Review new model outputs before using them in the next stage.

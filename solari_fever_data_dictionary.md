# Data Dictionary: Solari Fever Community Symptom Survey (Curated)

**Dataset:** `solari_fever_survey_curated.csv`
**Status:** Fictional data for GREI training-demo purposes only. "Solari virus" and
"Solari fever" are invented for this exercise and do not refer to a real pathogen
or real research.

## Overview

This dataset contains de-identified, respondent-level records from a simulated
community symptom survey conducted during a fictional outbreak investigation
of "Solari fever," a fictional acute respiratory illness. Respondents were
enrolled through community outreach; each row represents one respondent.

This is the **curated** version of the dataset, cleaned and standardized from
the original raw export (`solari_fever_survey_messy.csv`) using
`clean_analyze_solari_data.py`.

## Variables

| Column | Type | Description | Allowed values |
|---|---|---|---|
| `respondent_id` | integer | Unique respondent identifier (de-identified; not linkable to any real-world identifier) | positive integer |
| `age_years` | float | Respondent age in years at time of survey | 0-120; values >120 in the raw export were treated as data entry errors and set to missing |
| `sex` | string | Respondent sex as self-reported | `Male`, `Female`, `Unknown` |
| `symptom_onset_date` | date (YYYY-MM-DD) | Self-reported date of first symptom onset | any date within the survey window (2025-03-01 to 2025-04-15) |
| `symptom_fever` | boolean | Respondent reported fever | `True`, `False` |
| `symptom_cough` | boolean | Respondent reported cough | `True`, `False` |
| `symptom_shortness_of_breath` | boolean | Respondent reported shortness of breath | `True`, `False` |
| `symptom_fatigue` | boolean | Respondent reported fatigue | `True`, `False` |
| `test_result` | string | Result of diagnostic test, if performed | `Positive`, `Negative`, `Pending`, `Not reported` |
| `vaccination_status` | string | Self-reported vaccination status against Solari virus | `Yes`, `No`, `Unknown` |
| `hospitalized` | boolean | Respondent was hospitalized in connection with this illness episode | `True`, `False` |
| `clinical_outcome` | string | Final reported clinical outcome | `Recovered`, `Hospitalized`, `Deceased`, `Not reported` |
| `notes` | string (free text) | Optional free-text field completed by survey staff | free text; frequently blank |
| `age_group` | string (derived) | Age banded into standard groups, derived from `age_years` | `0-17`, `18-39`, `40-64`, `65+` |

## Known limitations

- Several respondents have missing values for one or more symptom fields; this
  reflects real-world survey non-response and was preserved rather than imputed.
- `test_result` includes a `Pending` category reflecting tests that had not
  returned a result at the time of data collection.
- Two duplicate respondent IDs present in the raw export were resolved by
  keeping the first occurrence; see `clean_analyze_solari_data.py` for the
  de-duplication logic.

## Provenance

- **Raw data:** `solari_fever_survey_messy.csv` (simulated raw survey export)
- **Cleaning script:** `clean_analyze_solari_data.py`
- **Related materials:** a fictional companion clinical trial dataset
  ("SOLARI-1") is available under managed access via Vivli; see
  `vivli_solari1_protocol_synopsis.md` for details. This survey is a
  secondary, community-level dataset and is not derived from trial participant
  data.

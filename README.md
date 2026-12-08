# Solari Fever Community Symptom Survey (Fictional Demo Dataset)

**⚠️ This dataset is entirely fictional and was created for GREI researcher
training webinars. "Solari virus" and "Solari fever" are invented terms; no
real pathogen, outbreak, or research is represented here.**

## What this is

A simulated community symptom survey collected during a fictional
investigation of an acute respiratory illness ("Solari fever"). 150 fictional
respondents reported demographics, symptoms, test results, vaccination
status, and clinical outcomes over a six-week survey window
(March 1 - April 15, 2025).

This dataset is used across the GREI Researcher Training Webinar Series as a
shared example, so the same underlying data can illustrate different
repository features without inventing a new scenario for each session:

| File | Purpose | Used in |
|---|---|---|
| `solari_fever_survey_messy.csv` | Raw, undocumented survey export with inconsistent formatting, mixed codes, and data entry errors | Webinar 1 (deposit + code-integration demos) |
| `clean_analyze_solari_data.py` | Script that cleans the raw export into an analysis-ready dataset and produces summary statistics/figures | Webinar 1 (GitHub → repository integration demos) |
| `solari_fever_survey_curated.csv` | Cleaned, standardized output of the script above | Webinar 2 (metadata/documentation demos); Webinar 3 (privacy/access demos, treated as a sensitive human-subjects-style dataset) |
| `solari_fever_data_dictionary.md` | Variable-level documentation for the curated dataset | Webinar 2 |
| `solari_fever_summary.png` | Example output figure from the analysis script | Webinar 1 (illustrates a reproducible analysis artifact worth depositing alongside data) |

## How to reproduce

```bash
pip install pandas matplotlib python-dateutil
python clean_analyze_solari_data.py
```

This reads `solari_fever_survey_messy.csv` and writes
`solari_fever_survey_curated.csv` and `solari_fever_summary.png`.

## Suggested use across sessions

- **Webinar 1:** Push this script (and the messy CSV) to a GitHub repository,
  then demonstrate the GitHub integration to create a DOI-citable snapshot in
  Figshare, Zenodo, Dataverse, or OSF.
- **Webinar 2:** Contrast the messy and curated CSVs side by side. Use the
  data dictionary to populate metadata fields (Dataverse), or map fields into
  a CEDAR template (OSF).
- **Webinar 3:** Treat the curated dataset as a stand-in for sensitive
  health-related survey data. Demonstrate an embargo and/or a private
  peer-review link rather than open deposit, and use it to introduce the
  distinction between these everyday privacy tools and full controlled access
  (see the companion Vivli materials).

## Fictional companion trial

For the Webinar 3 closing segment on gap-filling infrastructure, this survey
is narratively framed as a secondary, community-level dataset related to (but
independent from) a fictional clinical trial, "SOLARI-1," whose participant-level
data would live under Vivli's managed access model rather than in an open
generalist repository. See `vivli_solari1_protocol_synopsis.md` and
`vivli_solari1_participant_data.csv`.

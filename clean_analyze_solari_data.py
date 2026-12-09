"""
clean_analyze_solari_data.py

Fictional demo research object for GREI training webinars.
Cleans and analyzes community survey data from a simulated "Solari Fever"
outbreak investigation. Solari virus and Solari fever are entirely fictional
and used only for training-demo purposes.

Usage:
    python clean_analyze_solari_data.py

Inputs:
    solari_fever_survey_messy.csv   (raw survey export)

Outputs:
    solari_fever_survey_curated.csv (cleaned, analysis-ready dataset)
    solari_fever_summary.png        (summary figure: symptom onset over time
                                      and test positivity by age group)
"""

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from dateutil import parser as dateparser

INPUT_FILE = "solari_fever_survey_messy.csv"
OUTPUT_CSV = "solari_fever_survey_curated.csv"
OUTPUT_FIG = "solari_fever_summary.png"


def standardize_yn(series):
    """Map assorted yes/no-style codes to boolean."""
    mapping = {
        "Y": True, "y": True, "1": True, 1: True,
        "N": False, "n": False, "0": False, 0: False,
    }
    return series.map(mapping)


def standardize_sex(series):
    mapping = {"M": "Male", "F": "Female", "1": "Male", "2": "Female"}
    return series.map(mapping).fillna("Unknown")


def standardize_test_result(series):
    mapping = {
        "POS": "Positive", "pos": "Positive", "Positive": "Positive",
        "NEG": "Negative", "neg": "Negative", "Negative": "Negative",
        "Pending": "Pending",
    }
    return series.map(mapping).fillna("Not reported")


def standardize_vax(series):
    mapping = {"Yes": "Yes", "yes": "Yes", "No": "No", "NO": "No", "Unknown": "Unknown"}
    return series.map(mapping).fillna("Unknown")


def standardize_outcome(series):
    mapping = {
        "Recovered": "Recovered", "recovered": "Recovered",
        "Hospitalized": "Hospitalized", "Deceased": "Deceased",
    }
    return series.map(mapping).fillna("Not reported")


def main():
    df = pd.read_csv(INPUT_FILE, dtype=str)

    # --- Deduplicate on ID (keep first occurrence) ---
    df["ID"] = pd.to_numeric(df["ID"], errors="coerce")
    df = df.drop_duplicates(subset="ID", keep="first")

    # --- Rename to clear, consistent snake_case column names ---
    df = df.rename(columns={
        "ID": "respondent_id",
        "AGE": "age_years",
        "SEX": "sex",
        "dt_onset": "symptom_onset_date",
        "sx_fever": "symptom_fever",
        "sx_cough": "symptom_cough",
        "sx_sob": "symptom_shortness_of_breath",
        "sx_fatigue": "symptom_fatigue",
        "test_res": "test_result",
        "vax_status": "vaccination_status",
        "hosp": "hospitalized",
        "outcome": "clinical_outcome",
        "notes": "notes",
    })

    # --- Clean data types and value codings ---
    df["age_years"] = pd.to_numeric(df["age_years"], errors="coerce")
    # flag and drop clearly invalid ages (data entry errors) rather than
    # silently guessing a "correct" value
    df.loc[df["age_years"] > 120, "age_years"] = pd.NA

    df["sex"] = standardize_sex(df["sex"])

    def parse_messy_date(val):
        if pd.isna(val) or str(val).strip() == "":
            return pd.NaT
        try:
            return dateparser.parse(str(val))
        except (ValueError, TypeError):
            return pd.NaT

    df["symptom_onset_date"] = df["symptom_onset_date"].apply(parse_messy_date)

    for col in ["symptom_fever", "symptom_cough", "symptom_shortness_of_breath", "symptom_fatigue", "hospitalized"]:
        df[col] = standardize_yn(df[col])

    df["test_result"] = standardize_test_result(df["test_result"])
    df["vaccination_status"] = standardize_vax(df["vaccination_status"])
    df["clinical_outcome"] = standardize_outcome(df["clinical_outcome"])

    # --- Derived fields ---
    df["age_group"] = pd.cut(
        df["age_years"],
        bins=[0, 17, 39, 64, 120],
        labels=["0-17", "18-39", "40-64", "65+"],
    )

    df = df.sort_values("respondent_id").reset_index(drop=True)

    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Curated dataset written to {OUTPUT_CSV} ({len(df)} rows after de-duplication).")

    # --- Summary analysis ---
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

    onset_counts = df["symptom_onset_date"].dt.date.value_counts().sort_index()
    axes[0].bar(onset_counts.index.astype(str), onset_counts.values, color="#2E5F6E")
    axes[0].set_title("Reported Symptom Onset by Date")
    axes[0].set_xlabel("Onset date")
    axes[0].set_ylabel("Respondents")
    axes[0].tick_params(axis="x", rotation=90, labelsize=6)

    positivity = (
        df[df["test_result"].isin(["Positive", "Negative"])]
        .groupby("age_group")["test_result"]
        .apply(lambda s: (s == "Positive").mean() * 100)
    )
    axes[1].bar(positivity.index.astype(str), positivity.values, color="#C55A11")
    axes[1].set_title("Test Positivity Rate by Age Group")
    axes[1].set_xlabel("Age group")
    axes[1].set_ylabel("Percent positive")

    plt.tight_layout()
    plt.savefig(OUTPUT_FIG, dpi=150)
    print(f"Summary figure written to {OUTPUT_FIG}")


if __name__ == "__main__":
    main()

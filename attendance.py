"""Group 8 | Calculate outcome rates for distinct appointments."""

import pandas as pd


def attendance(records):
    """Return counts and percentages for visits with known outcomes."""
    clean = records[["id", "status"]].dropna().copy()
    clean["status"] = clean["status"].str.strip().str.lower()
    clean = clean.drop_duplicates()
    if clean["id"].duplicated().any():
        raise ValueError("Conflicting statuses for one appointment ID.")
    counts = clean["status"].value_counts()
    # Scheduled and cancelled visits have no attendance outcome.
    outcomes = counts.reindex(["completed", "no_show"], fill_value=0)
    total = outcomes.sum()
    if total == 0:
        raise ValueError("No completed visits or no-shows.")
    return pd.DataFrame({"visits": outcomes, "percent": (100 * outcomes / total).round(2)})


if __name__ == "__main__":
    # Standalone check for staff who only need the summary.
    try:
        print(attendance(pd.read_csv("data/appointments.csv")))
    except (OSError, ValueError, KeyError) as error:
        raise SystemExit(f"Cannot summarize appointments: {error}")

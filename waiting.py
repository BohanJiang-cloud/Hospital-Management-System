"""Group 8 | Summarize check-in delays in an independent visit log."""

import pandas as pd


def waiting_times(log):
    """Average valid waits by check-in period and return the excluded row count."""
    visits = log[["visit", "check_in", "visit_start"]].copy()
    for column in ["check_in", "visit_start"]:
        visits[column] = pd.to_datetime(visits[column], format="%Y-%m-%d %H:%M", errors="coerce")
    visits = visits.dropna().drop_duplicates()
    visits = visits[visits["visit_start"] >= visits["check_in"]].copy()
    # Exclude ambiguous visit IDs rather than choosing a timestamp arbitrarily.
    visits = visits.drop_duplicates("visit", keep=False)
    if visits.empty:
        raise ValueError("No valid visit times.")
    elapsed = visits["visit_start"] - visits["check_in"]
    visits["minutes"] = elapsed.dt.total_seconds() / 60
    visits["period"] = (visits["check_in"].dt.hour < 12).map(
        {True: "AM", False: "PM"}
    )
    summary = visits.groupby("period")["minutes"].agg(["count", "mean"])
    return summary.round(2), len(log) - len(visits)

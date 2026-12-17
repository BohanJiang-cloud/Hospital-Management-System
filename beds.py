"""Group 8 | Track simulated admissions and discharges in a ward."""

import pandas as pd


class BedManager:
    """Keep one patient per bed and one bed per current inpatient."""

    def __init__(self, records, patients):
        """Check a saved bed snapshot before accepting it."""
        self.records = records.copy().reset_index(drop=True)
        self.valid_ids = set(patients["id"])
        beds = self.records["bed"]
        if beds.isna().any() or beds.duplicated().any():
            raise ValueError("Each bed needs a unique ID.")
        self.records["patient_id"] = self.records["patient_id"].astype("Int64")
        occupied = self.records["patient_id"].dropna()
        if occupied.duplicated().any() or not set(occupied) <= self.valid_ids:
            raise ValueError("Duplicate or unknown inpatient.")

    def _index(self, bed):
        """Find a bed before changing its occupant."""
        rows = self.records.index[self.records["bed"] == bed]
        if len(rows) == 0:
            raise ValueError("Unknown bed.")
        return rows[0]

    def admit(self, bed, patient_id):
        """Assign an existing patient to a free bed."""
        index = self._index(bed)
        if patient_id not in self.valid_ids:
            raise ValueError("Unknown patient.")
        if pd.notna(self.records.at[index, "patient_id"]):
            raise ValueError("Bed is occupied.")
        if self.records["patient_id"].eq(patient_id).any():
            raise ValueError("Patient already admitted.")
        self.records.at[index, "patient_id"] = patient_id

    def discharge(self, bed):
        """Free the bed and return the discharged patient's ID."""
        index = self._index(bed)
        patient = self.records.at[index, "patient_id"]
        if pd.isna(patient):
            raise ValueError("Bed is already free.")
        self.records.at[index, "patient_id"] = pd.NA
        return int(patient)

    def status(self):
        """Derive status from occupancy so the two cannot disagree."""
        result = self.records.copy()
        result["status"] = result["patient_id"].notna().map(
            {True: "Occupied", False: "Available"}
        )
        return result

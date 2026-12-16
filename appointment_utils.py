"""Functions for searching and saving appointment records."""

import pandas as pd


def search_appointments(hospital, patient_id):
    """Search appointments by patient ID."""
    records = []

    for appointment in hospital.appointments:
        if appointment.patient_id == patient_id:
            records.append(appointment.to_dict())

    return pd.DataFrame(records)


def appointments_by_status(hospital, status):
    """Generate appointments with the selected status."""
    for appointment in hospital.appointments:
        if appointment.status == status:
            yield appointment


def save_appointments(hospital, filename):
    """Save updated appointment records to a CSV file."""
    records = []

    for appointment in hospital.appointments:
        records.append(appointment.to_dict())

    df = pd.DataFrame(records)
    df.to_csv(filename, index=False)
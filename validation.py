"""Validate patient IDs, doctor IDs and appointment dates."""

from datetime import datetime


def validate_id(input_id, valid_ids, role):
    """Check whether a patient or doctor ID exists."""
    if input_id not in valid_ids:
        raise ValueError(f"Invalid {role} ID: {input_id}")
    return True


def validate_date(date_string):
    """Validate the format and time of an appointment."""
    try:
        appointment_date = datetime.strptime(date_string, "%Y-%m-%d %H:%M")
    except ValueError:
        raise ValueError("Use the format YYYY-MM-DD HH:MM.")

    if appointment_date <= datetime.now():
        raise ValueError("Appointment must be in the future.")

    return appointment_date
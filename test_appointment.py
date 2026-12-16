"""Test hospital appointment functions."""

from datetime import datetime
from appointment import Appointment


def test_create_appointment():
    """Test appointment creation."""
    appointment = Appointment(
        1, datetime(2030, 1, 10, 10, 30),
        2, "Regular checkup", 3, "scheduled"
    )

    assert appointment.id == 1
    assert appointment.doctor_id == 2
    assert appointment.patient_id == 3
    assert appointment.status == "scheduled"


def test_cancel_appointment():
    """Test appointment cancellation."""
    appointment = Appointment(
        1, datetime(2030, 1, 10, 10, 30),
        2, "Regular checkup", 3, "scheduled"
    )

    appointment.cancel()

    assert appointment.status == "cancelled"
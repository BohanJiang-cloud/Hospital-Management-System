"""Represent hospital appointment records."""


class Appointment:
    """Represent an individual hospital appointment."""

    def __init__(self, id, appointment_date, doctor_id, notes, patient_id, status):
        """Initialize appointment information."""
        self.id = id
        self.appointment_date = appointment_date
        self.doctor_id = doctor_id
        self.notes = notes
        self.patient_id = patient_id
        self.status = status

    def __str__(self):
        """Return appointment details in a readable format."""
        return (f"Appointment ID: {self.id}\n"
                f"Patient ID: {self.patient_id}\n"
                f"Doctor ID: {self.doctor_id}\n"
                f"Date: {self.appointment_date}\n"
                f"Status: {self.status}")

    def cancel(self):
        """Cancel a scheduled appointment."""
        if self.status != "scheduled":
            raise ValueError("Only scheduled appointments can be cancelled.")
        self.status = "cancelled"

    def to_dict(self):
        """Convert appointment information into a dictionary."""
        return {
            "id": self.id,
            "appointment_date": self.appointment_date,
            "doctor_id": self.doctor_id,
            "notes": self.notes,
            "patient_id": self.patient_id,
            "status": self.status
        }
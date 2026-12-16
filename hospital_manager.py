"""Manage hospital appointments."""

from appointment import Appointment
from validation import validate_id, validate_date


class HospitalManager:
    """Manage hospital appointments and related records."""

    def __init__(self, appointments, patients, doctors):
        """Initialize hospital appointment records."""
        self.appointments = []
        self.patients = patients
        self.doctors = doctors
        self.patient_ids = set(patients["id"])
        self.doctor_ids = set(doctors["id"])

        for index, row in appointments.iterrows():
            appointment = Appointment(
                row["id"],
                row["appointment_date"],
                row["doctor_id"],
                row["notes"],
                row["patient_id"],
                row["status"]
            )
            self.appointments.append(appointment)

    def __len__(self):
        """Return the total number of appointment records."""
        return len(self.appointments)

    def add_appointment(self, patient_id, doctor_id, date_string, notes=""):
        """Create a new appointment after validation."""
        validate_id(patient_id, self.patient_ids, "patient")
        validate_id(doctor_id, self.doctor_ids, "doctor")
        appointment_date = validate_date(date_string)

        for appointment in self.appointments:
            if appointment.status == "scheduled":
                if appointment.appointment_date == appointment_date:
                    if appointment.doctor_id == doctor_id:
                        raise ValueError("Doctor is already booked.")
                    if appointment.patient_id == patient_id:
                        raise ValueError("Patient is already booked.")

        new_id = max([a.id for a in self.appointments], default=0) + 1

        new_appointment = Appointment(
            new_id, appointment_date, doctor_id,
            notes, patient_id, "scheduled"
        )

        self.appointments.append(new_appointment)
        return new_appointment

    def cancel_appointment(self, appointment_id):
        """Cancel an existing appointment."""
        for appointment in self.appointments:
            if appointment.id == appointment_id:
                appointment.cancel()
                return appointment

        raise ValueError("Appointment ID not found.")
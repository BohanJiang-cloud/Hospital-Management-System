"""Group 8 | Regression tests for resource management and reporting."""

import unittest
import pandas as pd

from attendance import attendance
from beds import BedManager
from waiting import waiting_times
from hospital_manager import HospitalManager


class ReportTests(unittest.TestCase):
    """Check outcomes, invalid transitions and time boundaries."""

    def setUp(self):
        """Start each test with the same small ward."""
        self.people = pd.DataFrame({"id": [1, 2, 3]})
        self.ward = BedManager(pd.read_csv("data/demo_beds.csv"), pd.read_csv("data/patients.csv"))

    def test_admission(self):
        """Verify discharge and reuse of the same bed."""
        self.assertEqual(self.ward.discharge("C01"), 1)
        self.ward.admit("C01", 2)
        self.assertEqual(self.ward.status().loc[0, "patient_id"], 2)

    def test_invalid_changes(self):
        """Reject double bookings and leave the snapshot unchanged."""
        before = self.ward.status()
        for bed, patient in [("C01", 2), ("C02", 1), ("C02", -1), ("X", 2)]:
            self.assertRaises(ValueError, self.ward.admit, bed, patient)
        self.assertRaises(ValueError, self.ward.discharge, "C02")
        pd.testing.assert_frame_equal(before, self.ward.status())

    def test_rates(self):
        """Exclude cancellations, missing values and repeated rows."""
        data = pd.DataFrame({"id": [1, 1, 2, 3, 4], "status":
                             ["completed", "completed", "no_show", "cancelled", None]})
        self.assertEqual(attendance(data).loc["no_show", "percent"], 50)
        self.assertRaises(ValueError, attendance, data.tail(2))

    def test_waits(self):
        """Keep a visit crossing noon in AM and skip invalid records."""
        data = pd.read_csv("data/demo_waits.csv")
        data.loc[0, "visit_start"] = "bad"
        data.loc[1, "visit_start"] = "2026-10-05 08:00"
        result, removed = waiting_times(data)
        self.assertEqual(removed, 2)
        self.assertEqual(result.loc["AM", "mean"], 11)

    def test_conflicts(self):
        """Block doctor and patient conflicts until cancellation."""
        manager = HospitalManager(pd.DataFrame(), self.people, self.people)
        time = "2099-01-01 10:00"
        first = manager.add_appointment(1, 2, time)
        self.assertRaises(ValueError, manager.add_appointment, 3, 2, time)
        self.assertRaises(ValueError, manager.add_appointment, 1, 3, time)
        manager.cancel_appointment(first.id)
        self.assertEqual(manager.add_appointment(1, 2, time).status, "scheduled")

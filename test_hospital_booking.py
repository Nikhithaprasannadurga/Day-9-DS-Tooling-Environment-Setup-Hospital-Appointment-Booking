import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import unittest
from hospital_booking import create_booking, booking_report, BookingError

class BookingTests(unittest.TestCase):
    def setUp(self):
        self.bookings = []

    def test_valid_booking(self):
        item = create_booking("Asha", "Dr Rao", "2026-12-15T10:00", self.bookings)
        self.assertEqual(item["status"], "CONFIRMED")
        self.assertEqual(len(self.bookings), 1)

    def test_empty_patient_rejected(self):
        with self.assertRaises(BookingError):
            create_booking(" ", "Dr Rao", "2026-12-15T10:00", self.bookings)

    def test_bad_datetime_rejected(self):
        with self.assertRaises(BookingError):
            create_booking("Asha", "Dr Rao", "tomorrow", self.bookings)

    def test_duration_limits(self):
        with self.assertRaises(BookingError):
            create_booking("Asha", "Dr Rao", "2026-12-15T10:00", self.bookings, 0)

    def test_overlapping_doctor_booking_rejected(self):
        create_booking("Asha", "Dr Rao", "2026-12-15T10:00", self.bookings, 45)
        with self.assertRaises(BookingError):
            create_booking("Ravi", "Dr Rao", "2026-12-15T10:30", self.bookings, 30)

    def test_adjacent_booking_allowed(self):
        create_booking("Asha", "Dr Rao", "2026-12-15T10:00", self.bookings, 30)
        create_booking("Ravi", "Dr Rao", "2026-12-15T10:30", self.bookings, 30)
        self.assertEqual(len(self.bookings), 2)

    def test_report_empty_and_populated(self):
        empty, summary = booking_report([])
        self.assertTrue(empty.empty)
        self.assertEqual(summary["total_bookings"], 0)
        create_booking("Asha", "Dr Rao", "2026-12-15T10:00", self.bookings, 30)
        create_booking("Ravi", "Dr Mehta", "2026-12-15T11:00", self.bookings, 60)
        df, summary = booking_report(self.bookings)
        self.assertEqual(len(df), 2)
        self.assertEqual(summary["mean_duration"], 45.0)

if __name__ == "__main__":
    unittest.main()

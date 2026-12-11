"""Hospital appointment booking demo with validation, conflict checks and analytics."""
from __future__ import annotations
import json
from pathlib import Path
from datetime import datetime
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.preprocessing import StandardScaler

class BookingError(ValueError):
    """Raised when appointment input or booking rules are invalid."""

def load_settings(path="config/settings.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def validate_appointment(patient_name, doctor, appointment_time, duration_minutes=30):
    if not isinstance(patient_name, str) or not patient_name.strip():
        raise BookingError("Patient name is required.")
    if not isinstance(doctor, str) or not doctor.strip():
        raise BookingError("Doctor name is required.")
    try:
        start = datetime.fromisoformat(appointment_time)
    except (TypeError, ValueError):
        raise BookingError("appointment_time must be ISO format, e.g. 2026-12-15T10:30.")
    if duration_minutes <= 0 or duration_minutes > 240:
        raise BookingError("Duration must be between 1 and 240 minutes.")
    return start

def create_booking(patient_name, doctor, appointment_time, bookings, duration_minutes=30):
    start = validate_appointment(patient_name, doctor, appointment_time, duration_minutes)
    end = start + pd.Timedelta(minutes=duration_minutes)
    for item in bookings:
        if item["doctor"].casefold() == doctor.strip().casefold():
            old_start = pd.Timestamp(item["appointment_time"])
            old_end = old_start + pd.Timedelta(minutes=item["duration_minutes"])
            if start < old_end and old_start < end:
                raise BookingError("Doctor already has an overlapping appointment.")
    booking = {
        "booking_id": f"APT-{len(bookings)+1:04d}",
        "patient_name": patient_name.strip(),
        "doctor": doctor.strip(),
        "appointment_time": start.isoformat(timespec="minutes"),
        "duration_minutes": int(duration_minutes),
        "status": "CONFIRMED",
    }
    bookings.append(booking)
    return booking

def booking_report(bookings):
    """Return a DataFrame and a small numeric summary."""
    df = pd.DataFrame(bookings, columns=[
        "booking_id", "patient_name", "doctor", "appointment_time",
        "duration_minutes", "status"
    ])
    if df.empty:
        return df, {"total_bookings": 0, "mean_duration": 0.0, "duration_zscore": []}
    durations = df["duration_minutes"].astype(float).to_numpy()
    zscores = stats.zscore(durations).tolist() if len(durations) > 1 and np.std(durations) else [0.0] * len(durations)
    # StandardScaler demonstrates a common ML preprocessing step for numeric features.
    StandardScaler().fit_transform(durations.reshape(-1, 1))
    summary = {
        "total_bookings": int(len(df)),
        "mean_duration": float(np.mean(durations)),
        "duration_zscore": [float(x) for x in zscores],
    }
    return df, summary

def main():
    settings = load_settings()
    bookings = []
    print(f'{settings["hospital_name"]} — Appointment Booking')
    print("Demo booking records will be created.")
    for name, doctor, when, duration in [
        ("Asha", "Dr Rao", "2026-12-15T10:00", 30),
        ("Rahul", "Dr Mehta", "2026-12-15T11:00", 45),
    ]:
        create_booking(name, doctor, when, bookings, duration)
    df, summary = booking_report(bookings)
    print(df.to_string(index=False))
    print("Summary:", summary)

if __name__ == "__main__":
    main()

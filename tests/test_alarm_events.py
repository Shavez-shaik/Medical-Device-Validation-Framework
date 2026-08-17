import sqlite3

import pytest

from device_simulator.patient_monitor import PatientMonitorSimulator


@pytest.mark.tc_id("TC-ALARM-002")
def test_abnormal_reading_creates_alarm_event():

    device = PatientMonitorSimulator()

    reading = device.generate_abnormal_reading()

    result = device.evaluate_reading(reading)

    assert result == "ALARM"

    connection = sqlite3.connect("database/medical_device.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            device_id,
            alarm_type,
            heart_rate,
            spo2,
            temperature,
            battery
        FROM alarm_events
        ORDER BY id DESC
        LIMIT 1
    """)

    alarm = cursor.fetchone()

    connection.close()

    assert alarm is not None
    assert alarm[0] == "PM001"
    assert alarm[1] == "PHYSIOLOGICAL_ALARM"
    assert alarm[2] == 145
    assert alarm[3] == 88
    assert alarm[4] == 39.2
    assert alarm[5] == 10
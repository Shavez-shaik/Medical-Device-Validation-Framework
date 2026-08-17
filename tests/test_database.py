import sqlite3

from database.device_database import create_tables, save_reading, get_connection


def test_device_reading_can_be_stored_and_retrieved():

    create_tables()

    reading = {
        "device_id": "TEST001",
        "heart_rate": 80,
        "spo2": 98,
        "temperature": 36.5,
        "battery": 90,
        "status": "OK"
    }

    save_reading(reading)

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT device_id, heart_rate, spo2, temperature, battery, status
        FROM device_readings
        WHERE device_id = ?
        ORDER BY id DESC
        LIMIT 1
    """, (reading["device_id"],))

    stored_reading = cursor.fetchone()

    connection.close()

    assert stored_reading == (
        reading["device_id"],
        reading["heart_rate"],
        reading["spo2"],
        reading["temperature"],
        reading["battery"],
        reading["status"]
    )

def test_abnormal_device_reading_can_be_stored():

    create_tables()

    abnormal_reading = {
        "device_id": "TEST002",
        "heart_rate": 150,
        "spo2": 90,
        "temperature": 39.0,
        "battery": 15,
        "status": "ALARM"
    }

    save_reading(abnormal_reading)

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT heart_rate, spo2, temperature, battery, status
        FROM device_readings
        WHERE device_id = ?
        ORDER BY id DESC
        LIMIT 1
    """, (abnormal_reading["device_id"],))

    stored_reading = cursor.fetchone()

    connection.close()

    assert stored_reading == (
        abnormal_reading["heart_rate"],
        abnormal_reading["spo2"],
        abnormal_reading["temperature"],
        abnormal_reading["battery"],
        abnormal_reading["status"]
    )
from utils.logger import logger
import sqlite3
import os


DATABASE_DIR = os.path.dirname(__file__)

DATABASE_FILE = os.path.join(
    DATABASE_DIR,
    "medical_device.db"
)


def get_connection():
    return sqlite3.connect(DATABASE_FILE)


def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS device_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device_id TEXT NOT NULL,
            heart_rate INTEGER NOT NULL,
            spo2 INTEGER NOT NULL,
            temperature REAL NOT NULL,
            battery INTEGER NOT NULL,
            status TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alarm_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device_id TEXT NOT NULL,
            alarm_type TEXT NOT NULL,
            heart_rate INTEGER,
            spo2 INTEGER,
            temperature REAL,
            battery INTEGER,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_reading(data):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO device_readings (
            device_id,
            heart_rate,
            spo2,
            temperature,
            battery,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        data["device_id"],
        data["heart_rate"],
        data["spo2"],
        data["temperature"],
        data["battery"],
        data["status"]
    ))

    connection.commit()
    connection.close()

    logger.info(
        "Device reading stored in database: device_id=%s, "
        "heart_rate=%s, spo2=%s, temperature=%s, battery=%s, status=%s",
        data["device_id"],
        data["heart_rate"],
        data["spo2"],
        data["temperature"],
        data["battery"],
        data["status"]
    )


def save_alarm_event(data, alarm_type="PHYSIOLOGICAL_ALARM"):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO alarm_events (
            device_id,
            alarm_type,
            heart_rate,
            spo2,
            temperature,
            battery
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        data["device_id"],
        alarm_type,
        data["heart_rate"],
        data["spo2"],
        data["temperature"],
        data["battery"]
    ))

    connection.commit()
    connection.close()

    logger.warning(
        "Alarm event stored in database: device_id=%s, "
        "alarm_type=%s, heart_rate=%s, spo2=%s, "
        "temperature=%s, battery=%s",
        data["device_id"],
        alarm_type,
        data["heart_rate"],
        data["spo2"],
        data["temperature"],
        data["battery"]
    )
import pytest

from device_simulator.packet_parser import parse_packet
from validation.validation_rules import validate_heart_rate
from database.device_database import create_tables, save_reading, get_connection


@pytest.mark.tc_id("TC-HR-001")
def test_simulated_device_heart_rate(device):

    packet = device.generate_raw_packet()

    data = parse_packet(packet)

    assert validate_heart_rate(data["heart_rate"])


@pytest.mark.tc_id("TC-ALARM-001")
def test_simulated_device_abnormal_heart_rate(device):

    reading = device.generate_abnormal_reading()

    assert not validate_heart_rate(reading["heart_rate"])


@pytest.mark.tc_id("TC-DB-001")
def test_simulated_device_reading_stored_in_database(device):

    create_tables()

    packet = device.generate_raw_packet()

    data = parse_packet(packet)

    save_reading(data)

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT device_id, heart_rate, spo2, temperature, battery, status
        FROM device_readings
        ORDER BY id DESC
        LIMIT 1
    """)

    stored_data = cursor.fetchone()

    connection.close()

    assert stored_data == (
        data["device_id"],
        data["heart_rate"],
        data["spo2"],
        data["temperature"],
        data["battery"],
        data["status"]
    )
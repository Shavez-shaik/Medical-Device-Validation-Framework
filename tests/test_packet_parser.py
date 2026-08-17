import pytest

from device_simulator.patient_monitor import PatientMonitorSimulator
from device_simulator.packet_parser import parse_packet


@pytest.mark.tc_id("TC-PACKET-001")
def test_parse_normal_packet():

    device = PatientMonitorSimulator()

    packet = device.generate_raw_packet()

    data = parse_packet(packet)

    assert data["device_id"] == "PM001"
    assert 60 <= data["heart_rate"] <= 100
    assert 95 <= data["spo2"] <= 100
    assert 36.0 <= data["temperature"] <= 37.5
    assert 20 <= data["battery"] <= 100
    assert data["status"] == "MEASURING"


@pytest.mark.tc_id("TC-PARSER-001")
def test_invalid_heart_rate():

    packet = (
        "DEVICE_ID=PM001|"
        "HR=150|"
        "SPO2=98|"
        "TEMP=36.5|"
        "BAT=90|"
        "STATUS=MEASURING"
    )

    data = parse_packet(packet)

    assert data["heart_rate"] == 150
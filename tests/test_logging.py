import os

from device_simulator.patient_monitor import PatientMonitorSimulator


LOG_FILE = "logs/test_execution.log"


def read_log_file():
    with open(LOG_FILE, "r", encoding="utf-8") as file:
        return file.read()


def test_device_power_on_is_logged():

    device = PatientMonitorSimulator()

    device.power_on()

    log_content = read_log_file()

    assert "Device state changed" in log_content
    assert "device_id=PM001" in log_content
    assert "state=READY" in log_content


def test_device_start_monitoring_is_logged():

    device = PatientMonitorSimulator()

    device.power_on()
    device.start_monitoring()

    log_content = read_log_file()

    assert "Device state changed" in log_content
    assert "device_id=PM001" in log_content
    assert "state=MONITORING" in log_content


def test_alarm_trigger_is_logged():

    device = PatientMonitorSimulator()

    device.power_on()
    device.start_monitoring()
    device.trigger_alarm()

    log_content = read_log_file()

    assert "Device alarm triggered" in log_content
    assert "device_id=PM001" in log_content
    assert "state=ALARM" in log_content


def test_abnormal_reading_is_logged():

    device = PatientMonitorSimulator()

    reading = device.generate_abnormal_reading()

    device.evaluate_reading(reading)

    log_content = read_log_file()

def test_normal_reading_is_logged():

    device = PatientMonitorSimulator()

    reading = device.generate_reading()

    device.evaluate_reading(reading)

    log_content = read_log_file()

    assert "Normal reading detected" in log_content
    assert "device_id=PM001" in log_content
    assert "Abnormal reading detected" in log_content
    assert "device_id=PM001" in log_content
    assert "heart_rate=145" in log_content
    assert "spo2=88" in log_content
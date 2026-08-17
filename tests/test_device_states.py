from device_simulator.patient_monitor import PatientMonitorSimulator


def test_device_initial_state():
    device = PatientMonitorSimulator()

    assert device.state == "OFF"


def test_device_power_on():
    device = PatientMonitorSimulator()

    device.power_on()

    assert device.state == "READY"


def test_device_start_monitoring():
    device = PatientMonitorSimulator()

    device.power_on()
    device.start_monitoring()

    assert device.state == "MONITORING"


def test_device_trigger_alarm():
    device = PatientMonitorSimulator()

    device.power_on()
    device.start_monitoring()
    device.trigger_alarm()

    assert device.state == "ALARM"


def test_device_power_off():
    device = PatientMonitorSimulator()

    device.power_on()
    device.start_monitoring()
    device.power_off()

    assert device.state == "OFF"
    
def test_abnormal_reading_triggers_alarm():
    device = PatientMonitorSimulator()

    device.power_on()
    device.start_monitoring()

    reading = device.generate_abnormal_reading()

    result = device.evaluate_reading(reading)

    assert result == "ALARM"
    assert device.state == "ALARM"
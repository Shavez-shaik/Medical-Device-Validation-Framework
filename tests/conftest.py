import pytest
from device_simulator.patient_monitor import PatientMonitorSimulator


@pytest.fixture
def device():
    return PatientMonitorSimulator()
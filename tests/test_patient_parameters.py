import pytest

from validation.validation_rules import (
    validate_spo2,
    validate_temperature,
    validate_battery
)


@pytest.mark.tc_id("TC-SPO2-001")
@pytest.mark.parametrize(
    "spo2, expected",
    [
        (94.0, False),
        (95.0, True),
        (97.0, True),
        (100.0, True),
        (101.0, False),
    ]
)
def test_spo2_validation(spo2, expected):
    assert validate_spo2(spo2) == expected


@pytest.mark.tc_id("TC-TEMP-001")
@pytest.mark.parametrize(
    "temperature, expected",
    [
        (35.9, False),
        (36.0, True),
        (36.5, True),
        (37.5, True),
        (37.6, False),
    ]
)
def test_temperature_validation(temperature, expected):
    assert validate_temperature(temperature) == expected


@pytest.mark.tc_id("TC-BAT-001")
@pytest.mark.parametrize(
    "battery, expected",
    [
        (19.0, False),
        (20.0, True),
        (50.0, True),
        (100.0, True),
    ]
)
def test_battery_validation(battery, expected):
    assert validate_battery(battery) == expected
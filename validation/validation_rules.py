from utils.logger import logger


def validate_heart_rate(value):
    result = 60 <= value <= 100
    logger.info(
        "Heart rate validation: value=%s, result=%s",
        value,
        result
    )
    return result


def validate_spo2(value):
    result = 95 <= value <= 100
    logger.info(
        "SpO2 validation: value=%s, result=%s",
        value,
        result
    )
    return result


def validate_temperature(value):
    result = 36.0 <= value <= 37.5
    logger.info(
        "Temperature validation: value=%s, result=%s",
        value,
        result
    )
    return result


def validate_battery(value):
    result = value >= 20
    logger.info(
        "Battery validation: value=%s, result=%s",
        value,
        result
    )
    return result
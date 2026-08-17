from utils.logger import logger


def parse_packet(packet):
    logger.info("Raw packet received: %s", packet)

    fields = packet.split("|")

    data = {}

    for field in fields:
        key, value = field.split("=", 1)
        data[key] = value

    parsed_data = {
        "device_id": data["DEVICE_ID"],
        "heart_rate": int(data["HR"]),
        "spo2": int(data["SPO2"]),
        "temperature": float(data["TEMP"]),
        "battery": int(data["BAT"]),
        "status": data["STATUS"]
    }

    logger.info(
        "Packet parsed successfully: device_id=%s, heart_rate=%s, "
        "spo2=%s, temperature=%s, battery=%s, status=%s",
        parsed_data["device_id"],
        parsed_data["heart_rate"],
        parsed_data["spo2"],
        parsed_data["temperature"],
        parsed_data["battery"],
        parsed_data["status"]
    )

    return parsed_data
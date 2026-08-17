import random
from datetime import datetime

from utils.logger import logger
from database.device_database import save_alarm_event


class PatientMonitorSimulator:

    def __init__(self, device_id="PM001"):
        self.device_id = device_id
        self.state = "OFF"

    # Device State Management
    def power_on(self):
        self.state = "READY"
        logger.info(
            "Device state changed: device_id=%s, state=%s",
            self.device_id,
            self.state
        )

    def start_monitoring(self):
        if self.state == "READY":
            self.state = "MONITORING"
            logger.info(
                "Device state changed: device_id=%s, state=%s",
                self.device_id,
                self.state
            )

    def trigger_alarm(self):
        self.state = "ALARM"
        logger.warning(
            "Device alarm triggered: device_id=%s, state=%s",
            self.device_id,
            self.state
        )

    def power_off(self):
        self.state = "OFF"
        logger.info(
            "Device state changed: device_id=%s, state=%s",
            self.device_id,
            self.state
        )

    # Reading Evaluation and Alarm Detection
    def evaluate_reading(self, reading):
        if (
            reading["heart_rate"] < 60
            or reading["heart_rate"] > 100
            or reading["spo2"] < 95
            or reading["temperature"] < 36.0
            or reading["temperature"] > 37.5
            or reading["battery"] < 20
        ):
            logger.warning(
                "Abnormal reading detected: device_id=%s, heart_rate=%s, "
                "spo2=%s, temperature=%s, battery=%s",
                self.device_id,
                reading["heart_rate"],
                reading["spo2"],
                reading["temperature"],
                reading["battery"]
            )

            self.trigger_alarm()

            save_alarm_event(reading)

            return "ALARM"

        logger.info(
            "Normal reading detected: device_id=%s",
            self.device_id
        )

        return "NORMAL"

    # Normal Reading Generation
    def generate_reading(self):
        heart_rate = random.randint(60, 100)
        spo2 = random.randint(95, 100)
        temperature = round(random.uniform(36.0, 37.5), 1)
        battery = random.randint(20, 100)

        return {
            "device_id": self.device_id,
            "timestamp": datetime.now().isoformat(),
            "heart_rate": heart_rate,
            "spo2": spo2,
            "temperature": temperature,
            "battery": battery,
            "status": "MEASURING"
        }

    # Abnormal Reading Generation
    def generate_abnormal_reading(self):
        return {
            "device_id": self.device_id,
            "timestamp": datetime.now().isoformat(),
            "heart_rate": 145,
            "spo2": 88,
            "temperature": 39.2,
            "battery": 10,
            "status": "ALARM"
        }

    # Raw Packet Generation
    def generate_raw_packet(self):
        reading = self.generate_reading()

        return (
            f"DEVICE_ID={reading['device_id']}|"
            f"HR={reading['heart_rate']}|"
            f"SPO2={reading['spo2']}|"
            f"TEMP={reading['temperature']}|"
            f"BAT={reading['battery']}|"
            f"STATUS={reading['status']}"
        )
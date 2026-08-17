import csv
import os
import pytest

from validation.validation_rules import validate_heart_rate


CSV_FILE = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "test_data",
    "heart_rate_negative_test_data.csv"
)


def load_negative_test_data():
    test_data = []

    with open(CSV_FILE, newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            heart_rate = int(row["heart_rate"])
            expected_result = row["expected_result"].lower() == "true"

            test_data.append((heart_rate, expected_result))

    return test_data


@pytest.mark.parametrize(
    "heart_rate, expected_result",
    load_negative_test_data()
)
@pytest.mark.xfail(reason="Out-of-Range Value Validation")
def test_intentional_heart_rate_failure(heart_rate, expected_result):

    actual_result = validate_heart_rate(heart_rate)

    assert actual_result == expected_result
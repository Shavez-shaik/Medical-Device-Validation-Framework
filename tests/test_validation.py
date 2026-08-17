import csv
import os

import pytest

from validation.validation_rules import validate_heart_rate


def load_heart_rate_test_data():

    file_path = os.path.join(
        os.path.dirname(__file__),
        "..",
        "test_data",
        "heart_rate_test_data.csv"
    )

    test_data = []

    with open(file_path, newline="") as csvfile:

        reader = csv.DictReader(csvfile)

        for row in reader:
            heart_rate = int(row["heart_rate"])
            expected_result = row["expected_result"].strip().lower() == "true"

            test_data.append(
                (heart_rate, expected_result)
            )

    return test_data


@pytest.mark.tc_id("TC-HR-001")
@pytest.mark.parametrize(
    "heart_rate, expected_result",
    load_heart_rate_test_data()
)
def test_heart_rate_validation(heart_rate, expected_result):

    actual_result = validate_heart_rate(heart_rate)

    assert actual_result == expected_result
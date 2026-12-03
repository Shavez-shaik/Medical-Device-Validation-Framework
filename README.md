# Medical Device Validation Framework

A software-based **Medical Device Verification & Validation (V&V) framework** built with Python and Pytest to demonstrate requirements-based testing, automated verification, traceability, alarm validation, database verification, logging, and test evidence generation.

> **Note:** This project is a simulated software framework for QA/V&V demonstration. It is not a validation of a commercial or physical medical device and does not use real patient data.

---

## 1. Project Overview

The Medical Device Validation Framework simulates a patient monitoring device that generates physiological and device readings such as:

* Heart rate
* SpO2
* Temperature
* Battery level
* Device status

The generated readings are processed through packet generation, packet parsing, validation rules, alarm evaluation, logging, and SQLite database persistence.

The project demonstrates how a medical-device software verification workflow can be structured around:

**Requirements → Test Cases → Automated Tests → Execution Results → Test Evidence**

---

## 2. Project Objectives

The framework was developed to demonstrate:

* Requirements-based verification
* Medical-device software QA practices
* Functional and negative testing
* Boundary value analysis
* Equivalence partitioning
* Risk-based testing
* Automated testing using Pytest
* Device state verification
* Alarm verification
* Packet parsing verification
* Database persistence verification
* Application log verification
* Requirements traceability
* Automated HTML test reporting
* Validation documentation

---

## 3. System Architecture

```text
                 Patient Monitor Simulator
                           |
                           v
                  Reading Generation
                           |
                           v
                   Raw Packet Generation
                           |
                           v
                     Packet Parser
                           |
                           v
                   Validation Rules
                           |
                  +--------+--------+
                  |                 |
                  v                 v
             Normal Reading    Abnormal Reading
                  |                 |
                  v                 v
          SQLite Persistence   Alarm Evaluation
                                    |
                                    v
                              ALARM State
                                    |
                           +--------+--------+
                           |                 |
                           v                 v
                        Logging       Alarm Database
```

---

## 4. Verification Workflow

The project follows a requirements-driven verification workflow:

```text
Medical Device Requirements
            |
            v
        Test Cases
            |
            v
      Pytest Automation
            |
            v
       Test Execution
            |
            v
      Test Results
            |
            v
      Test Evidence
            |
            v
   Validation Summary
```

---

## 5. Requirements Coverage

The project contains **22 documented medical-device software requirements** covering:

| Requirement Area     | Coverage                                          |
| -------------------- | ------------------------------------------------- |
| Heart Rate           | Range and abnormal conditions                     |
| SpO2                 | Range and abnormal conditions                     |
| Temperature          | Range and abnormal conditions                     |
| Battery              | Valid range and low battery                       |
| Device Communication | Raw packet generation                             |
| Packet Processing    | Parsing and data type conversion                  |
| Alarm Management     | Detection, state transition, persistence, logging |
| Data Persistence     | Device reading storage and integrity              |
| Logging              | Device state and reading events                   |
| Device Behavior      | Power on, monitoring, power off                   |

Requirements are maintained in:

```text
requirements/medical_device_requirements.csv
```

---

## 6. Requirements Traceability

Requirements are mapped to verification test cases using:

```text
requirements/traceability_matrix.csv
```

The traceability workflow is:

```text
Requirement ID
      |
      v
Test Case ID
      |
      v
Automated Pytest Test
      |
      v
Test File
      |
      v
Verification Status
```

### Traceability Baseline

| Metric                         |      Result |
| ------------------------------ | ----------: |
| Requirements                   |      **22** |
| Traceability Mappings          |      **22** |
| Requirements with Test Mapping | **22 / 22** |
| Traceability Coverage          |    **100%** |

---

## 7. Test Strategy

The framework uses a combination of:

* Unit Testing
* Component Testing
* Integration Testing
* System-Level Verification
* Functional Testing
* Negative Testing
* Boundary Value Analysis
* Equivalence Partitioning
* Risk-Based Testing
* Database Verification
* Alarm Verification
* Logging Verification
* Regression Testing
* Automated Testing

---

## 8. Automated Test Coverage

The automated test suite verifies:

### Physiological Parameters

* Heart rate
* SpO2
* Temperature
* Battery

### Device Behavior

* Initial device state
* Power on
* Start monitoring
* Alarm state
* Power off
* Abnormal reading handling

### Packet Processing

* Raw packet generation
* Packet parsing
* Invalid packet data
* Data type conversion

### Alarm Management

* Abnormal reading detection
* Alarm state transition
* Alarm event persistence
* Alarm logging

### Database

* Normal reading persistence
* Abnormal reading persistence
* Stored data integrity

### Logging

* Device state logging
* Monitoring state logging
* Alarm logging
* Abnormal reading logging

---

## 9. Final Test Execution Results

The final Pytest execution baseline is:

| Test Metric               | Result |
| ------------------------- | -----: |
| Tests Collected           | **41** |
| Passed                    | **40** |
| Expected Failures (XFAIL) |  **1** |
| Skipped                   |  **0** |
| Unexpected Failures       |  **0** |

### Execution Result

```text
41 tests collected
40 passed
1 xfailed
0 skipped
```

The single XFAIL represents an intentionally demonstrated failure condition and is not treated as an unexpected product defect.

---

## 10. Test Reporting

HTML test execution evidence is generated using `pytest-html`.

Command:

```powershell
python -m pytest -v --html=reports/test_report.html --self-contained-html
```

The generated report contains:

* Test execution summary
* Pass/fail results
* Expected failure information
* Test duration
* Environment information
* Failure details where applicable

Generated reports are maintained locally and excluded from source control through `.gitignore`.

---

## 11. Database Verification

SQLite is used to simulate persistent storage.

The framework verifies:

### `device_readings`

Stores generated device readings including:

* Device ID
* Heart rate
* SpO2
* Temperature
* Battery
* Status

### `alarm_events`

Stores abnormal-condition alarm events including:

* Device ID
* Alarm type
* Physiological values
* Battery level

Database persistence is verified through automated Pytest tests and SQL queries.

---

## 12. Logging Verification

Application logging provides additional execution evidence.

The framework verifies logging for:

* Device state changes
* Monitoring state
* Alarm activation
* Abnormal readings

Log output is maintained under:

```text
logs/
```

Logs are generated during test execution and are excluded from source control.

---

## 13. Risk-Based Verification

Higher-risk functionality receives greater verification priority.

Examples include:

| Risk                            | Priority | Verification                  |
| ------------------------------- | -------- | ----------------------------- |
| Alarm not triggered             | Critical | Alarm integration testing     |
| Alarm event not persisted       | Critical | Database verification         |
| Incorrect heart-rate validation | High     | Boundary and negative testing |
| Incorrect SpO2 validation       | High     | Boundary testing              |
| Packet parsing failure          | High     | Parser testing                |
| Device reading not persisted    | High     | Database verification         |

---

## 14. Project Structure

```text
Medical-Device-Validation-Framework/
│
├── database/
│   └── device_database.py
│
├── device_simulator/
│   ├── patient_monitor.py
│   └── packet_parser.py
│
├── docs/
│   ├── Test Plan.md
│   ├── Test Cases.md
│   └── Validation_Summary.md
│
├── logs/
│
├── reports/
│
├── requirements/
│   ├── medical_device_requirements.csv
│   └── traceability_matrix.csv
│
├── test_data/
│
├── tests/
│   ├── test_alarm_events.py
│   ├── test_database.py
│   ├── test_device.py
│   ├── test_device_states.py
│   ├── test_intentional_failures.py
│   ├── test_logging.py
│   ├── test_packet_parser.py
│   ├── test_patient_parameters.py
│   └── test_validation.py
│
├── utils/
│
├── validation/
│   └── validation_rules.py
│
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## 15. Documentation

The repository contains the following V&V documentation:

### Test Plan

Defines:

* Test objectives
* Scope
* Test strategy
* Test levels
* Test types
* Test design techniques
* Risk-based testing
* Test data
* Entry and exit criteria
* Test evidence
* Roles and responsibilities

### Test Cases

Documents the verification scenarios and their relationship to automated tests.

### Requirements

Defines the 22 software requirements used as the basis for verification.

### Traceability Matrix

Maps requirements to test cases and automated verification tests.

### Validation Summary

Summarizes the final verification execution and overall validation evidence.

---

## 16. Technology Stack

| Technology         | Purpose                             |
| ------------------ | ----------------------------------- |
| Python             | Application and test implementation |
| Pytest             | Automated verification              |
| pytest-html        | HTML test reporting                 |
| SQLite             | Persistent data simulation          |
| SQL                | Database verification               |
| Git                | Version control                     |
| GitHub             | Repository and portfolio            |
| Visual Studio Code | Development environment             |

---

## 17. How to Run

Clone the repository and navigate to the project directory.

Create and activate a Python virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run the complete test suite:

```powershell
python -m pytest -v
```

---

## 18. Verify Test Collection

To verify the number of collected tests:

```powershell
python -m pytest --collect-only -q
```

Expected baseline:

```text
41 tests collected
```

---

## 19. Generate HTML Test Report

Run:

```powershell
python -m pytest -v --html=reports/test_report.html --self-contained-html
```

Open the report on Windows:

```powershell
explorer reports\test_report.html
```

---

## 20. Test Evidence

The project maintains verification evidence through:

* Automated Pytest results
* HTML test execution report
* Application logs
* SQLite database verification
* Automated test source code
* Requirements document
* Traceability matrix
* Test Plan
* Test Cases
* Validation Summary

---

## 21. Limitations

This project is a **software-based simulation** and does not represent validation of a physical commercial medical device.

The framework does not perform:

* Clinical validation
* Real patient testing
* Real sensor validation
* Hardware verification
* Electrical safety testing
* Electromagnetic compatibility testing
* Clinical performance evaluation
* Regulatory submission
* Production hospital integration

The physiological values used by the simulator are synthetic and are intended only for software verification and QA demonstration.

---

## 22. Future Enhancements

Potential future extensions include:

* API testing layer
* REST API simulation
* Additional medical-device parameters
* More comprehensive alarm scenarios
* Parameterized end-to-end workflows
* CI/CD execution using GitHub Actions
* Automated test result publishing
* Enhanced test evidence dashboards
* Additional database integrity checks
* Software risk-to-test traceability
* Expanded negative and fault-injection testing

---

## 23. Project Outcome

This project demonstrates a structured approach to **medical-device software QA and verification/validation**, combining:

**Requirements + Risk-Based Testing + Test Cases + Pytest Automation + Traceability + Database Verification + Alarm Verification + Logging + Test Evidence**

Final verification baseline:

```text
22 Requirements
22 Traceability Mappings
41 Test Instances
40 Passed
1 XFAIL
0 Skipped
0 Unexpected Failures
```

The project is intended as a QA/V&V portfolio demonstration of requirements-based software testing practices in a simulated medical-device environment.

# Medical Device Validation Framework — Test Plan

## 1. Document Information

| Field | Details |
|---|---|
| Document | Test Plan |
| Project | Medical Device Validation Framework |
| Version | 1.0 |
| Test Framework | Pytest |
| Programming Language | Python |
| Database | SQLite |
| Reporting | `pytest-html` |
| Status | Active |

---

## 2. Purpose

The purpose of this test plan is to define the verification and validation approach for the simulated medical device monitoring system.

The framework simulates a patient monitoring device that generates physiological readings such as:

- Heart rate
- SpO2
- Temperature
- Battery level
- Device status

The generated data is processed, validated, logged, and persisted in a SQLite database.

---

## 3. Objectives

The primary objectives are:

1. Verify that the simulated device generates valid physiological readings.
2. Verify that raw device packets are generated correctly.
3. Verify that raw packets can be parsed into structured data.
4. Verify physiological parameter validation rules.
5. Verify abnormal reading detection.
6. Verify device alarm state transitions.
7. Verify alarm events are stored in the database.
8. Verify normal device readings are stored in the database.
9. Verify important device activities are recorded in application logs.
10. Generate automated test execution evidence using Pytest and HTML reporting.

---

## 4. Scope

### 4.1 In Scope

The following functionality is covered:

- Patient monitor simulation
- Normal reading generation
- Abnormal reading generation
- Heart rate validation
- SpO2 validation
- Temperature validation
- Battery validation
- Raw packet generation
- Packet parsing
- Device state management
- Alarm triggering
- Alarm event persistence
- Device reading persistence
- Application logging
- Automated verification using Pytest
- HTML test reporting

### 4.2 Out of Scope

The following are outside the scope of this simulated framework:

- Physical medical device hardware
- Real patient data
- Real sensor interfaces
- Clinical validation
- Electrical safety testing
- Electromagnetic compatibility testing
- Hardware/software integration with a real medical device
- Regulatory submission
- Real-time hospital system integration

---

## 5. System Under Test

The System Under Test (SUT) is a software-based patient monitoring device simulator.

The simulator produces physiological readings and processes them through the following workflow:

```text
Patient Monitor Simulator
        ↓
Reading Generation
        ↓
Raw Packet Generation
        ↓
Packet Parser
        ↓
Validation
        ↓
Alarm Evaluation
        ↓
    Logging
        ↓
SQLite Database
         ↓
Device Readings / Alarm Events
```
## 6. Requirements Overview

The framework is based on defined software requirements covering physiological parameters, packet processing, alarm behavior, logging, and database persistence.

Requirements are maintained in:
```text
requirements/medical_device_requirements.csv
```
The primary requirement categories are:

- Patient physiological parameters
- Device communication
- Packet parsing
- Alarm management
- Data persistence
- Logging

Each requirement is mapped to one or more verification test cases through the traceability matrix.

## 7. Test Strategy

A requirements-based verification approach is used.

The testing strategy combines:

- Unit testing
- Component testing
- Integration testing
- System-level verification
- Functional testing
- Negative testing
- Boundary value testing
- Database verification
- Alarm verification
- Regression testing
- Automated testing

The strategy is designed to verify both individual functions and the interaction between major components.

## 8. Test Levels
# 8.1 Unit Testing

Individual validation functions are tested independently.

Examples:

- Heart rate validation
- SpO2 validation
- Temperature validation
- Battery validation

# 8.2 Component Testing

Individual software components are verified.

Examples:

- Patient monitor simulator
- Raw packet generation
- Packet parser
- Validation rules
- Database functions

# 8.3 Integration Testing

Interactions between multiple components are verified.
```text
Example:

Simulator
    ↓
Raw Packet
    ↓
Packet Parser
    ↓
Validation
```
Another integration workflow is:
```text
Abnormal Reading
    ↓
Alarm Evaluation
    ↓
Alarm State
    ↓
Database Persistence
```
# 8.4 System-Level Verification

The complete simulated device workflow is exercised through automated tests to verify that the major components work together as expected.

## 9. Test Types

The following test types are included:

- Functional Testing
- Negative Testing
- Boundary Value Testing
- Data Validation Testing
- Packet Parsing Testing
- Alarm Testing
- Database Testing
- Integration Testing
- System-Level Testing
- Regression Testing
- Automated Testing

## 10. Test Design Techniques
## 10.1 Boundary Value Analysis

Boundary values are tested to verify correct behavior at the limits of defined acceptable ranges.

| Parameter | Invalid Lower | Valid Lower | Valid Upper | Invalid Upper |
|---|---:|---:|---:|---:|
| Heart Rate | 59 | 60 | 100 | 101 |
| SpO2 | 94 | 95 | 100 | 101 |
| Temperature | 35.9 | 36.0 | 37.5 | 37.6 |
| Battery | 19 | 20 | 100 | 101 |

## 10.2 Equivalence Partitioning

Input values are divided into valid and invalid partitions.

Example:

Heart Rate


Valid:
60–100 BPM


Invalid:
Below 60 BPM
Above 100 BPM

## 10.3 Negative Testing

Invalid physiological values and abnormal device conditions are intentionally introduced to verify that the system detects and handles them correctly.

## 11. Risk-Based Testing

Testing priority is based on the potential impact of incorrect system behavior.

| Risk | Impact | Verification Approach |
|---|---|---|
| Incorrect heart-rate validation | High | Boundary and negative testing |
| Incorrect SpO2 validation | High | Boundary testing |
| Alarm not triggered | Critical | Alarm integration testing |
| Alarm event not stored | High | Database verification |
| Packet parsing failure | High | Parser testing |
| Device reading not stored | High | Database verification |
| Missing abnormal-event logging | Medium | Log verification |

Critical and high-risk functionality receives higher verification priority.

## 12. Test Data Strategy

Test data is organized by physiological parameter and assigned unique test data IDs for traceability.

### 12.1 Heart Rate Test Data

| Parameter | Test Data ID | Test Value | Test Condition | Expected Result |
|---|---|---:|---|---|
| Heart Rate | HR1 | 59 BPM | Below minimum boundary | Invalid |
| Heart Rate | HR2 | 60 BPM | Valid lower boundary | Valid |
| Heart Rate | HR3 | 80 BPM | Normal value | Valid |
| Heart Rate | HR4 | 100 BPM | Valid upper boundary | Valid |
| Heart Rate | HR5 | 101 BPM | Above maximum boundary | Invalid |
| Heart Rate | HR6 | 120 BPM | Abnormal high value | Invalid |

### 12.2 SpO2 Test Data

| Parameter | Test Data ID | Test Value | Test Condition | Expected Result |
|---|---|---:|---|---|
| SpO2 | SPO2-1 | 94% | Below minimum boundary | Invalid |
| SpO2 | SPO2-2 | 95% | Valid lower boundary | Valid |
| SpO2 | SPO2-3 | 97% | Normal value | Valid |
| SpO2 | SPO2-4 | 100% | Valid upper boundary | Valid |
| SpO2 | SPO2-5 | 101% | Above maximum boundary | Invalid |

### 12.3 Temperature Test Data

| Parameter | Test Data ID | Test Value | Test Condition | Expected Result |
|---|---|---:|---|---|
| Temperature | TEMP-1 | 35.9°C | Below minimum boundary | Invalid |
| Temperature | TEMP-2 | 36.0°C | Valid lower boundary | Valid |
| Temperature | TEMP-3 | 36.5°C | Normal value | Valid |
| Temperature | TEMP-4 | 37.5°C | Valid upper boundary | Valid |
| Temperature | TEMP-5 | 37.6°C | Above maximum boundary | Invalid |

### 12.4 Battery Test Data

| Parameter | Test Data ID | Test Value | Test Condition | Expected Result |
|---|---|---:|---|---|
| Battery | BAT-1 | 19% | Below minimum boundary | Invalid |
| Battery | BAT-2 | 20% | Valid lower boundary | Valid |
| Battery | BAT-3 | 50% | Normal value | Valid |
| Battery | BAT-4 | 100% | Valid upper boundary | Valid |

Test data is designed to support **boundary value analysis, normal-condition testing, negative testing, and traceability to the corresponding test cases**.

## 13. Test Environment

| Component | Configuration |
|---|---|
| Operating System | Windows 11 |
| Programming Language | Python 3.14 |
| Test Framework | Pytest |
| Database | SQLite |
| Reporting | `pytest-html` |
| IDE | Visual Studio Code |
| Version Control | Git / GitHub |

The tests are executed within the project's Python virtual environment.

## 14. Automation Strategy

Pytest is used to automate repeatable verification activities.

The automation framework covers:

- Physiological parameter validation
- Packet generation and parsing
- Abnormal reading detection
- Alarm behavior
- Database persistence
- Device behavior
- Regression execution

Parameterized testing is used where multiple input values must be evaluated against the same validation rule.

Automated testing provides repeatable execution, faster regression testing, and consistent test evidence.

## 15. Test Execution Strategy 

Tests are executed from the project root using Pytest.

Standard execution: 

`python -m pytest -v`

Test collection can be verified using:

`python -m pytest --collect-only -q`

HTML execution evidence is generated using:

`python -m pytest -v --html=reports/test_report.html --self-contained-html`

The test suite is executed after significant changes to the simulator, validation logic, database functionality, or automated tests.

## 16. Test Reporting

The pytest-html plugin is used to generate HTML-based test execution reports.

The report provides:

- Total test count
- Passed tests
- Failed tests
- Test execution details
- Execution duration
- Environment information
- Failure information

Reports are maintained under:
```text
reports/
```
Generated reports are excluded from source control using .gitignore.

## 17. Logging Strategy

Application logging provides execution evidence for important device activities.

The framework logs:

- Device state changes
- Normal readings
- Abnormal readings
- Alarm events
- Database persistence events

Log files are maintained under:
```text
logs/
```
Logs provide additional evidence for troubleshooting, debugging, and verification.

## 18. Alarm Verification Strategy

Alarm verification covers the abnormal-condition workflow:
```text
Abnormal Reading
       ↓
Parameter Evaluation
       ↓
Alarm Detection
       ↓
Device State = ALARM
       ↓
Alarm Logging
       ↓
Alarm Event Database Storage
```
The verification confirms that abnormal physiological conditions result in the expected alarm behavior and that alarm events are persisted.

## 19. Database Verification Strategy

SQLite is used to simulate persistent storage for the medical device system.

The framework verifies two primary database entities.

Device Readings

Stored in:
```text
device_readings
```
The verification confirms that generated device readings are correctly persisted.

Alarm Events

Stored in:
```text
alarm_events
```
The verification confirms that abnormal readings resulting in an alarm are stored as alarm events.

Database verification is performed using automated Pytest tests and SQL queries.

## 20. Requirements Traceability

Requirements are maintained in:
```text
requirements/medical_device_requirements.csv
```
Requirement-to-test mapping is maintained in:
```text
requirements/traceability_matrix.csv
```
The traceability relationship is:
```text
Requirement
     ↓
Test Case
     ↓
Automated Test
     ↓
Test Result
     ↓
Test Evidence
```
Test case identifiers are implemented using the custom Pytest marker:

@pytest.mark.tc_id("TC-HR-001")

This provides a direct relationship between documented test cases and automated verification tests.

## 21. Defect and Failure Handling

Test failures are reviewed to determine whether they represent:

- Application defects
- Test implementation defects
- Test data issues
- Configuration issues
- Environment issues
- Intentional failure demonstrations

Intentional failures are maintained separately and clearly identified so that they are not confused with unexpected application defects.

## 22. Configuration Management

Git is used for version control of:

- Source code
- Automated tests
- Requirements
- Test cases
- Traceability documentation
- Test plans
- Validation documentation

Changes are committed to the repository to maintain a history of project development.

## 23. Change Control

Changes to requirements or system behavior should follow this general process:

### Change Control Workflow

```text
Requirement Change
        ↓
Impact Assessment
        ↓
Requirement Update
        ↓
Test Case Review
        ↓
Automation Update
        ↓
Regression Testing
        ↓
Traceability Update
        ↓
Test Evidence Update
```

### Change Control Principle

Changes affecting validated functionality should trigger an appropriate regression test.

## 24. Test Evidence

The following artifacts are maintained as verification evidence:

- Pytest execution results
- HTML test reports
- Application logs
- SQLite database records
- Automated test source code
- Requirements document
- Traceability matrix
- Test cases
- Test plan
- Validation summary

## 25. Entry Criteria

Testing can begin when:

- Source code is available.
- Validation rules are implemented.
- Test data is available.
- Database tables can be created.
- Pytest environment is configured.
- Required dependencies are installed.
- Test cases are available for the functionality under verification.

## 26. Exit Criteria

Testing is considered complete when:

- Planned automated tests have been executed.
- Requirements have corresponding verification tests.
- Critical functionality has been verified.
- Database persistence has been verified.
- Alarm behavior has been verified.
- Test execution evidence has been generated.
- Known failures have been documented.
- Traceability has been reviewed.

## 27. Assumptions

The following assumptions apply:

- The simulator represents a simplified software model of a patient monitoring device.
- Physiological values are simulated and are not real patient measurements.
- SQLite is used for demonstration and software verification purposes.
- Testing is performed in a controlled local environment.
- The configured Python virtual environment is used for test execution.

## 28. Limitations

This project is a software-based simulation and does not represent validation of a physical commercial medical device.

The framework does not perform:

- Clinical validation
- Real sensor validation
- Hardware verification
- Electrical safety testing
- Electromagnetic compatibility testing
- Real patient testing
- Clinical performance evaluation
- Regulatory submission
- Production hospital integration

The project demonstrates software QA, verification, validation, automation, traceability, and risk-based testing practices.

## 29. Roles and Responsibilities

Role	Responsibility
QA / Validation Engineer	Test planning, test design, automation, execution and reporting
Developer	Software implementation and defect resolution
Reviewer	Review requirements, test cases and test evidence
Approver	Review and approve validation deliverables

## 30. Test Deliverables

The following deliverables are maintained as part of the project:

- Source code
- Automated test suite
- Test data
- Requirements
- Traceability matrix
- Test plan
- Test cases
- Validation summary
- Application logs
- HTML test execution report

---

## 31. Review and Approval

Test documentation should be reviewed before being considered finalized.

| Role | Name | Status |
|---|---|---|
| QA / Validation Engineer | Project Author | Draft |
| Reviewer | TBD | Pending |
| Approver | TBD | Pending |

---

## 32. Revision History

| Version | Date | Description | Author |
|---|---|---|---|
| 1.0 | 2026-08-26 | Initial Test Plan | Project Author |
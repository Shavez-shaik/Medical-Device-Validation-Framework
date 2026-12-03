# Medical Device Validation Framework — Test Cases

## 1. Document Information

| Field | Details |
|---|---|
| Document | Test Cases |
| Project | Medical Device Validation Framework |
| Version | 1.0 |
| Test Framework | Pytest |
| Status | Active |

---

## 2. Test Case Structure

Each test case contains:

- Test Case ID
- Requirement ID
- Test Scenario
- Preconditions
- Test Data
- Test Steps
- Expected Result
- Test Type
- Risk
- Automation Status

---

# 3. Physiological Parameter Test Cases

## TC-HR-001 — Valid Minimum Heart Rate

| Field | Details |
|---|---|
| Test Case ID | TC-HR-001 |
| Requirement ID | REQ-HR-001 |
| Test Scenario | Validate minimum acceptable heart rate |
| Preconditions | Validation function is available |
| Test Data | Heart Rate = 60 BPM |
| Test Type | Boundary Value |
| Risk | High |
| Automation Status | Automated |

### Test Steps

1. Provide heart rate value of 60 BPM.
2. Execute heart rate validation.
3. Verify the validation result.

### Expected Result

Heart rate of 60 BPM should be accepted as valid.

---

## TC-HR-002 — Valid Maximum Heart Rate

| Field | Details |
|---|---|
| Test Case ID | TC-HR-002 |
| Requirement ID | REQ-HR-001 |
| Test Scenario | Validate maximum acceptable heart rate |
| Preconditions | Validation function is available |
| Test Data | Heart Rate = 100 BPM |
| Test Type | Boundary Value |
| Risk | High |
| Automation Status | Automated |

### Test Steps

1. Provide heart rate value of 100 BPM.
2. Execute heart rate validation.
3. Verify the validation result.

### Expected Result

Heart rate of 100 BPM should be accepted as valid.

---

## TC-HR-003 — Invalid Low Heart Rate

| Field | Details |
|---|---|
| Test Case ID | TC-HR-003 |
| Requirement ID | REQ-HR-002 |
| Test Scenario | Validate heart rate below acceptable range |
| Preconditions | Validation function is available |
| Test Data | Heart Rate = 59 BPM |
| Test Type | Negative / Boundary |
| Risk | High |
| Automation Status | Automated |

### Test Steps

1. Provide heart rate value of 59 BPM.
2. Execute heart rate validation.
3. Verify the validation result.

### Expected Result

Heart rate of 59 BPM should be rejected as invalid.

---

## TC-HR-004 — Invalid High Heart Rate

| Field | Details |
|---|---|
| Test Case ID | TC-HR-004 |
| Requirement ID | REQ-HR-002 |
| Test Scenario | Validate heart rate above acceptable range |
| Preconditions | Validation function is available |
| Test Data | Heart Rate = 101 BPM |
| Test Type | Negative / Boundary |
| Risk | High |
| Automation Status | Automated |

### Test Steps

1. Provide heart rate value of 101 BPM.
2. Execute heart rate validation.
3. Verify the validation result.

### Expected Result

Heart rate of 101 BPM should be rejected as invalid.

---

# 4. SpO2 Test Cases

## TC-SPO2-001 — Valid Minimum SpO2

| Field | Details |
|---|---|
| Test Case ID | TC-SPO2-001 |
| Requirement ID | REQ-SPO2-001 |
| Test Scenario | Validate minimum acceptable SpO2 |
| Test Data | SpO2 = 95% |
| Test Type | Boundary Value |
| Risk | High |
| Automation Status | Automated |

### Test Steps

1. Provide SpO2 value of 95%.
2. Execute SpO2 validation.
3. Verify the validation result.

### Expected Result

SpO2 of 95% should be accepted as valid.

---

## TC-SPO2-002 — Valid Maximum SpO2

| Field | Details |
|---|---|
| Test Case ID | TC-SPO2-002 |
| Requirement ID | REQ-SPO2-001 |
| Test Scenario | Validate maximum acceptable SpO2 |
| Test Data | SpO2 = 100% |
| Test Type | Boundary Value |
| Risk | High |
| Automation Status | Automated |

### Expected Result

SpO2 of 100% should be accepted as valid.

---

## TC-SPO2-003 — Invalid Low SpO2

| Field | Details |
|---|---|
| Test Case ID | TC-SPO2-003 |
| Requirement ID | REQ-SPO2-002 |
| Test Scenario | Validate SpO2 below acceptable range |
| Test Data | SpO2 = 94% |
| Test Type | Negative / Boundary |
| Risk | High |
| Automation Status | Automated |

### Expected Result

SpO2 of 94% should be rejected as invalid.

---

## TC-SPO2-004 — Invalid High SpO2

| Field | Details |
|---|---|
| Test Case ID | TC-SPO2-004 |
| Requirement ID | REQ-SPO2-002 |
| Test Scenario | Validate SpO2 above acceptable range |
| Test Data | SpO2 = 101% |
| Test Type | Negative / Boundary |
| Risk | High |
| Automation Status | Automated |

### Expected Result

SpO2 of 101% should be rejected as invalid.

---

# 5. Temperature Test Cases

## TC-TEMP-001 — Valid Minimum Temperature

| Field | Details |
|---|---|
| Test Case ID | TC-TEMP-001 |
| Requirement ID | REQ-TEMP-001 |
| Test Data | Temperature = 36.0°C |
| Test Type | Boundary Value |
| Risk | High |
| Automation Status | Automated |

### Expected Result

Temperature of 36.0°C should be accepted as valid.

---

## TC-TEMP-002 — Valid Maximum Temperature

| Field | Details |
|---|---|
| Test Case ID | TC-TEMP-002 |
| Requirement ID | REQ-TEMP-001 |
| Test Data | Temperature = 37.5°C |
| Test Type | Boundary Value |
| Risk | High |
| Automation Status | Automated |

### Expected Result

Temperature of 37.5°C should be accepted as valid.

---

## TC-TEMP-003 — Invalid Low Temperature

| Field | Details |
|---|---|
| Test Case ID | TC-TEMP-003 |
| Requirement ID | REQ-TEMP-002 |
| Test Data | Temperature = 35.9°C |
| Test Type | Negative / Boundary |
| Risk | High |
| Automation Status | Automated |

### Expected Result

Temperature of 35.9°C should be rejected as invalid.

---

## TC-TEMP-004 — Invalid High Temperature

| Field | Details |
|---|---|
| Test Case ID | TC-TEMP-004 |
| Requirement ID | REQ-TEMP-002 |
| Test Data | Temperature = 37.6°C |
| Test Type | Negative / Boundary |
| Risk | High |
| Automation Status | Automated |

### Expected Result

Temperature of 37.6°C should be rejected as invalid.

---

# 6. Battery Test Cases

## TC-BAT-001 — Valid Minimum Battery

| Field | Details |
|---|---|
| Test Case ID | TC-BAT-001 |
| Requirement ID | REQ-BAT-001 |
| Test Data | Battery = 20% |
| Test Type | Boundary Value |
| Risk | Medium |
| Automation Status | Automated |

### Expected Result

Battery level of 20% should be accepted as valid.

---

## TC-BAT-002 — Valid Maximum Battery

| Field | Details |
|---|---|
| Test Case ID | TC-BAT-002 |
| Requirement ID | REQ-BAT-001 |
| Test Data | Battery = 100% |
| Test Type | Boundary Value |
| Risk | Medium |
| Automation Status | Automated |

### Expected Result

Battery level of 100% should be accepted as valid.

---

## TC-BAT-003 — Invalid Low Battery

| Field | Details |
|---|---|
| Test Case ID | TC-BAT-003 |
| Requirement ID | REQ-BAT-002 |
| Test Data | Battery = 19% |
| Test Type | Negative / Boundary |
| Risk | Medium |
| Automation Status | Automated |

### Expected Result

Battery level of 19% should be rejected as invalid.

---

# 7. Packet Parser Test Cases

## TC-PARSER-001 — Parse Valid Device Packet

| Field | Details |
|---|---|
| Test Case ID | TC-PARSER-001 |
| Requirement ID | REQ-PKT-002, REQ-PKT-003 |
| Test Scenario | Parse a valid raw device packet |
| Test Type | Functional |
| Risk | High |
| Automation Status | Automated |

### Test Data


DEVICE_ID=PM001|HR=80|SPO2=98|TEMP=36.5|BAT=75|STATUS=MEASURING

### Test Steps

1. Provide the raw packet to `parse_packet()`.
2. Parse the packet.
3. Verify the returned structured data.

### Expected Result

The packet should be successfully converted into structured device data.

---

# 8. Device Simulator Test Cases

## TC-DEVICE-001 — Generate Normal Reading

| Field | Details |
|---|---|
| Test Case ID | TC-DEVICE-001 |
| Requirement ID | REQ-PKT-001 |
| Test Scenario | Generate a normal physiological reading |
| Test Type | Functional |
| Risk | High |
| Automation Status | Automated |

### Expected Result

The simulator should generate a reading containing:

- Device ID
- Heart rate
- SpO2
- Temperature
- Battery
- Timestamp
- Device status

The generated physiological values should fall within the configured normal ranges.

---

## TC-DEVICE-002 — Generate Abnormal Reading

| Field | Details |
|---|---|
| Test Case ID | TC-DEVICE-002 |
| Requirement ID | REQ-ALM-001 |
| Test Scenario | Generate an abnormal physiological reading |
| Test Type | Negative |
| Risk | Critical |
| Automation Status | Automated |

### Expected Result

The simulator should generate abnormal physiological values and an alarm status.

---

# 9. Device State Test Cases

## TC-STATE-001 — Power On Device

| Field | Details |
|---|---|
| Test Case ID | TC-STATE-001 |
| Requirement ID | REQ-DEV-001 |
| Test Scenario | Power on the device |
| Test Type | Functional |
| Risk | High |
| Automation Status | Automated |

### Expected Result

Device state should change from: OFF → READY

# 9. Device State Test Cases

## TC-STATE-002 — Start Monitoring

| Field | Details |
|---|---|
| Test Case ID | TC-STATE-002 |
| Requirement ID | REQ-DEV-002 |
| Test Scenario | Start patient monitoring |
| Test Type | Functional |
| Risk | High |
| Automation Status | Automated |

### Expected Result

Device state should change from: READY → MONITORING

## TC-STATE-003 — Power Off Device

| Field | Details |
|---|---|
| Test Case ID | TC-STATE-003 |
| Requirement ID | REQ-DEV-003 |
| Test Scenario | Power off the device |
| Test Type | Functional |
| Risk | Medium |
| Automation Status | Automated |

### Expected Result

Device state should change to: OFF

# 10. Alarm Test Cases

## TC-ALARM-001 — Detect Abnormal Reading

| Field | Details |
|---|---|
| Test Case ID | TC-ALARM-001 |
| Requirement ID | REQ-ALM-001, REQ-ALM-002 |
| Test Scenario | Evaluate an abnormal physiological reading |
| Test Type | Integration |
| Risk | Critical |
| Automation Status | Automated |

### Test Steps

1. Generate an abnormal reading.
2. Pass the reading to `evaluate_reading()`.
3. Verify the returned result.
4. Verify the device state.

### Expected Result

The result should be: ALARM
# 11. Database Test Cases

## TC-DB-001 — Device Reading Persistence

| Field | Details |
|---|---|
| **Test Case ID** | TC-DB-001 |
| **Requirement ID** | REQ-DB-001, REQ-DB-002 |
| **Test Scenario** | Verify normal device reading persistence |
| **Test Type** | Database / Integration |
| **Risk** | High |
| **Automation Status** | Automated |

### Test Steps

1. Generate a device reading.
2. Parse the reading if required.
3. Save the reading using `save_reading()`.
4. Query the `device_readings` table.
5. Compare stored values with the generated values.

### Expected Result

The stored database record should match the generated device reading.

---

## TC-DB-002 — Alarm Event Persistence

| Field | Details |
|---|---|
| **Test Case ID** | TC-DB-002 |
| **Requirement ID** | REQ-ALM-003 |
| **Test Scenario** | Verify alarm event persistence |
| **Test Type** | Database |
| **Risk** | Critical |
| **Automation Status** | Automated |

### Expected Result

The abnormal reading should be stored in the `alarm_events` table.

# 12. Logging Test Cases

## TC-LOG-001 — Device State Logging

| Field | Details |
|---|---|
| Test Case ID | TC-LOG-001 |
| Requirement ID | REQ-LOG-001 |
| Test Scenario | Verify device state changes are logged |
| Test Type | Functional |
| Risk | Medium |
| Automation Status | Automated / Evidence |

## Expected Result

Device state transitions should generate corresponding log entries.

---

## TC-LOG-002 — Alarm Logging

| Field | Details |
|---|---|
| Test Case ID | TC-LOG-002 |
| Requirement ID | REQ-LOG-002, REQ-ALM-004 |
| Test Scenario | Verify abnormal/alarm events are logged |
| Test Type | Functional |
| Risk | High |
| Automation Status | Automated / Evidence |

## Expected Result

An alarm event should generate a warning log containing relevant device and physiological information.
# 13. End-to-End Test Cases

## TC-E2E-001 — Normal Device Workflow

| Field | Details |
|---|---|
| **Test Case ID** | TC-E2E-001 |
| **Requirement ID** | REQ-PKT-001, REQ-PKT-002, REQ-DB-001 |
| **Test Scenario** | Verify normal device workflow |
| **Test Type** | System-Level |
| **Risk** | High |
| **Automation Status** | Automated |

### Workflow

<div align="center">

**Device**

↓

**Generate Reading**

↓

**Generate Raw Packet**

↓

**Parse Packet**

↓

**Validate Reading**

↓

**Save Reading**

↓

**Verify Database**

</div>

### Expected Result

The complete normal workflow should execute successfully and the device reading should be persisted.

---

## TC-E2E-002 — Abnormal Device Workflow

| Field | Details |
|---|---|
| **Test Case ID** | TC-E2E-002 |
| **Requirement ID** | REQ-ALM-001, REQ-ALM-002, REQ-ALM-003, REQ-ALM-004 |
| **Test Scenario** | Verify abnormal device workflow |
| **Test Type** | System-Level |
| **Risk** | Critical |
| **Automation Status** | Automated |

### Workflow

<div align="center">

**Abnormal Reading**

↓

**Parameter Evaluation**

↓

**Alarm Detection**

↓

**Device State = ALARM**

↓

**Alarm Logging**

↓

**Alarm Event Database Storage**

</div>

### Expected Result

The abnormal workflow should result in an alarm state, corresponding log evidence, and alarm-event database persistence.

# 14. Regression Test Cases

## TC-REG-001 — Full Automated Regression Suite

| Field | Details |
|---|---|
| **Test Case ID** | TC-REG-001 |
| **Requirement ID** | All (regression) |
| **Test Scenario** | Execute the complete automated regression suite |
| **Test Type** | Regression |
| **Risk** | High |
| **Automation Status** | Automated |

## Test Steps

1. Execute the complete Pytest regression suite.
2. Verify that all expected test cases are collected.
3. Review passed, failed, and skipped tests.
4. Review the generated HTML test report.
5. Review any intentional/expected failure separately.

## Expected Result

All expected regression tests should execute successfully. Any known intentional failure should be clearly identified and excluded from defect interpretation. The HTML test report should accurately reflect the test execution results.

# 15. Test Case Automation Mapping

The documented test cases are mapped to automated Pytest tests using the custom test-case marker.

### Example

```python
@pytest.mark.tc_id("TC-HR-001")
def test_valid_minimum_heart_rate():
    assert validate_heart_rate(60)
```

### Traceability Mapping

```text
                    Requirement
                         ↓
                   Test Case ID
                         ↓
                    Pytest Test
                         ↓
                  Execution Result
                         ↓
                    Test Evidence
```

---

# 16. Test Case Summary

| Test Area | Test Cases |
|---|---:|
| Heart Rate | 4 |
| SpO2 | 4 |
| Temperature | 4 |
| Battery | 3 |
| Packet Parser | 1 |
| Device Simulator | 2 |
| Device State | 3 |
| Alarm | 2 |
| Database | 2 |
| Logging | 2 |
| End-to-End | 2 |
| Regression | 1 |
| **Total Documented Test Cases** | **30** |

> **Note:** The number of documented test cases may differ from the number of automated Pytest test functions because parameterized tests can execute multiple test cases from a single test function.

---

# 17. Test Execution Status

| Test Case ID | Execution Status | Evidence |
|---|---|---|
| TC-HR-001 | Automated | Pytest |
| TC-HR-002 | Automated | Pytest |
| TC-HR-003 | Automated | Pytest |
| TC-HR-004 | Automated | Pytest |
| TC-SPO2-001 | Automated | Pytest |
| TC-SPO2-002 | Automated | Pytest |
| TC-SPO2-003 | Automated | Pytest |
| TC-SPO2-004 | Automated | Pytest |
| TC-TEMP-001 | Automated | Pytest |
| TC-TEMP-002 | Automated | Pytest |
| TC-TEMP-003 | Automated | Pytest |
| TC-TEMP-004 | Automated | Pytest |
| TC-BAT-001 | Automated | Pytest |
| TC-BAT-002 | Automated | Pytest |
| TC-BAT-003 | Automated | Pytest |
| TC-PARSER-001 | Automated | Pytest |
| TC-DEVICE-001 | Automated | Pytest |
| TC-DEVICE-002 | Automated | Pytest |
| TC-STATE-001 | Automated | Pytest |
| TC-STATE-002 | Automated | Pytest |
| TC-STATE-003 | Automated | Pytest |
| TC-ALARM-001 | Automated | Pytest |
| TC-ALARM-002 | Automated | Pytest / Database |
| TC-DB-001 | Automated | Pytest / Database |
| TC-DB-002 | Automated | Pytest / Database |
| TC-LOG-001 | Automated / Evidence | Application Log |
| TC-LOG-002 | Automated / Evidence | Application Log |
| TC-E2E-001 | Automated | Pytest / Database |
| TC-E2E-002 | Automated | Pytest / Database / Logs |
| TC-REG-001 | Automated | HTML Test Report |

---

# 18. Review and Approval

| Role | Name | Status |
|---|---|---|
| QA / Validation Engineer | Project Author | Draft |
| Reviewer | TBD | Pending |
| Approver | TBD | Pending |

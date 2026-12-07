# Project Timesheet Status Reporter
## Software Testing Documentation

### 1. Introduction

This document describes the testing process performed for the Project Timesheet Status Reporter. The application was tested using different CSV datasets to verify data validation, project budget calculations, duplicate detection, unusual working hours detection, and AI report generation.

### 2. Testing Environment

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Data Processing | Pandas |
| AI Integration | Groq API |
| Dataset Format | CSV |
| Development Environment | Visual Studio Code |

### 3. Test Cases

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC01 | Upload normal CSV dataset | Dataset should upload and display correctly |
| TC02 | Upload empty CSV | Application should display an empty dataset error |
| TC03 | Upload CSV with missing columns | Application should identify missing columns |
| TC04 | Upload dataset with zero budget | Project status should display Invalid Budget |
| TC05 | Upload project exceeding 100% budget | Project status should display Red |
| TC06 | Upload entry exceeding 12 working hours | Application should display a warning |
| TC07 | Upload duplicate entry IDs | Application should identify duplicate IDs |
| TC08 | Upload invalid date | Application should display an invalid date error |
| TC09 | Upload negative working hours | Application should reject negative hours |
| TC10 | Upload valid dataset | Dashboard and available features should work correctly |

### 4. Test Execution Summary

| Test ID | Scenario | Execution Status |
|---|---|---|
| TC01 | Normal CSV dataset | Completed |
| TC02 | Empty CSV | Completed |
| TC03 | Missing columns | Completed |
| TC04 | Zero budget | Awaiting output verification |
| TC05 | Budget exceeded 100% | Awaiting output verification |
| TC06 | Working hours above 12 | Awaiting output verification |
| TC07 | Duplicate entry detection | Completed |
| TC08 | Invalid date detection | Completed |
| TC09 | Negative working hours | Completed |
| TC10 | Valid dataset | Completed |

**Note:** Completed means the test was performed and reported as done. The exact displayed outputs for some tests still need confirmation before marking them as Passed.

### 5. Features Tested

1. CSV file upload and validation.
2. Required column verification.
3. Empty dataset detection.
4. Project-wise working hour calculation.
5. Budget utilization percentage calculation.
6. Green, Amber, and Red project status classification.
7. Duplicate timesheet entry detection.
8. Invalid date detection.
9. Negative working hours validation.
10. Unusual working hours detection.
11. AI-generated project status reports.
12. Weekly status email generation.

### 6. Conclusion

The testing process covered the major functionalities of the Project Timesheet Status Reporter. Different input datasets were used to examine normal and invalid conditions.

The application includes data validation, project budget analysis, duplicate entry detection, unusual working hour identification, and AI-powered reporting capabilities.

Further verification of individual test outputs and AI-generated report consistency is required before final submission.
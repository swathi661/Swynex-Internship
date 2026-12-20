# Swynex Internship - Task 01
## Lab Asset Inventory

### Objective
To create an asset register from synthetic practice event data.

### Tools Used
- Kali Linux
- Python 3
- CSV module

### Input Files
- practice-data.csv
- data-dictionary.csv
- validation-template.csv

### Process
1. Created working copies of the supplied input files.
2. Read event records using Python CSV module.
3. Grouped records by asset.
4. Counted events and identified unique services.
5. Generated asset-register.csv.
6. Validated normal, empty and invalid asset inputs.

### Asset Summary
- LAB-01: 8 events
- LAB-02: 10 events
- LAB-03: 6 events
- Total: 24 events
- Unique assets: 3

### Assumptions
- Only supplied fictional assets were included.
- Valid asset identifiers are LAB-01, LAB-02 and LAB-03.
- Owner information was not supplied, so it is marked as Not supplied.
- No owner details were invented.

### Validation
Three test cases were executed:
- T01: Normal input - PASS
- T02: Empty input - PASS
- T03: Invalid asset - PASS

See validation/validation-results.csv.

### Limitations
The source data does not contain owner information.
An owner mapping must be supplied to complete owner identification.

### Safety
All data used is synthetic practice data.
No production systems or real customer information were accessed.

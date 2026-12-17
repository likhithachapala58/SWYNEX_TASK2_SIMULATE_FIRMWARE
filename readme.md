# SWYNEX INTERNSHIP – TASK 02
## Simulate Firmware

### 1. Project Overview
This project implements a simulated sensor monitoring system using Python. It reads sensor records from a CSV file, compares sensor readings against their configured thresholds, and generates simulated sensor states.

### 2. Tools Used
- Python
- Visual Studio Code
- CSV files
- Windows 11

### 3. Input Files
- practice-data.csv
- data-dictionary.csv
- validation-template.csv

### 4. Implementation
The simulator performs the following operations:
1. Reads sensor records from the input CSV.
2. Checks required fields.
3. Converts sensor values and thresholds into numeric values.
4. Rejects missing fields and negative readings or thresholds.
5. Compares each reading with its threshold.
6. Generates NORMAL or ALERT states.
7. Saves the results into output CSV files.

### 5. Threshold Logic
- If value is greater than threshold: ALERT.
- If value is less than or equal to threshold: NORMAL.
- If required data is missing or invalid: INVALID / rejected record.

These are documented simulation assumptions for this task.

### 6. Validation Results
- T01: Normal input – PASS.
- T02: Empty input – PASS.
- T03: Negative value constraint – PASS.

### 7. Output Files
- simulated-output.csv
- validation-results.csv

### 8. Execution Command
python src/firmware_simulator.py

### 9. Limitations
- This is a software-based firmware simulation.
- No physical sensors or microcontrollers are connected.
- Threshold logic uses a simplified comparison.
- Negative readings are rejected under the documented input constraint.

### 10. Conclusion
The project demonstrates simulated sensor reading, threshold comparison, state generation, and basic input validation using Python.
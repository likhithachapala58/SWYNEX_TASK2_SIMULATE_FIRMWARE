
import csv
from pathlib import Path

# Project folder locations
BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = BASE_DIR / "input" / "practice-data.csv"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_FILE = OUTPUT_DIR / "simulated-output.csv"
VALIDATION_FILE = OUTPUT_DIR / "validation-results.csv"

# Required input fields
REQUIRED_FIELDS = [
    "sample_id",
    "timestamp",
    "sensor",
    "value",
    "threshold",
    "status"
]


def simulate_firmware(records):
    """Simulate sensor reading and threshold state logic."""

    valid_records = []
    rejected_records = []

    for record in records:
        try:
            # Check required fields
            if any(not record.get(field, "").strip()
                   for field in REQUIRED_FIELDS):
                raise ValueError("Missing required field")

            # Read sensor value and threshold
            value = float(record["value"])
            threshold = float(record["threshold"])

            # Check documented constraints
            if value < 0 or threshold < 0:
                raise ValueError("Negative reading or threshold")

            # Simulated threshold logic
            if value > threshold:
                state = "ALERT"
            else:
                state = "NORMAL"

            # Preserve original input status
            result = record.copy()
            result["source_status"] = record["status"]
            result["simulated_status"] = state

            valid_records.append(result)

        except (ValueError, TypeError) as error:
            rejected_records.append({
                "sample_id": record.get("sample_id", "UNKNOWN"),
                "reason": str(error)
            })

    return valid_records, rejected_records


def save_output(records):
    """Save simulated sensor results to CSV."""

    fieldnames = REQUIRED_FIELDS + [
        "source_status",
        "simulated_status"
    ]

    with open(OUTPUT_FILE, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )
        writer.writeheader()
        writer.writerows(records)


def save_validation(results):
    """Save validation test results."""

    fields = [
        "test_id",
        "test_case",
        "expected",
        "observed",
        "pass_fail",
        "evidence"
    ]

    with open(VALIDATION_FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)


def main():

    OUTPUT_DIR.mkdir(exist_ok=True)

    # Read supplied practice data
    with open(INPUT_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != REQUIRED_FIELDS:
            raise ValueError("Input CSV columns do not match.")

        records = list(reader)

    # T01: Normal input test
    normal_results, normal_errors = simulate_firmware(records)

    t01_pass = (
        len(normal_results) == 24
        and len(normal_errors) == 0
    )

    # T02: Empty input test
    empty_results, empty_errors = simulate_firmware([])

    t02_pass = (
        len(empty_results) == 0
        and len(empty_errors) == 0
    )

    # T03: Constraint violation test
    # Clearly labeled synthetic test record.
    synthetic_record = {
        "sample_id": "SYNTHETIC-001",
        "timestamp": "2026-01-01T00:00:00Z",
        "sensor": "voltage",
        "value": "-5",
        "threshold": "10",
        "status": "open"
    }

    invalid_results, invalid_errors = simulate_firmware(
        [synthetic_record]
    )

    t03_pass = (
        len(invalid_results) == 0
        and len(invalid_errors) == 1
    )

    # Save actual simulator output
    save_output(normal_results)

    # Record validation evidence
    validation_results = [
        {
            "test_id": "T01",
            "test_case": "Normal input",
            "expected": "24 valid records",
            "observed": f"{len(normal_results)} valid, "
                        f"{len(normal_errors)} rejected",
            "pass_fail": "PASS" if t01_pass else "FAIL",
            "evidence": "simulated-output.csv"
        },
        {
            "test_id": "T02",
            "test_case": "Empty input",
            "expected": "0 records processed",
            "observed": f"{len(empty_results)} processed",
            "pass_fail": "PASS" if t02_pass else "FAIL",
            "evidence": "Empty input test"
        },
        {
            "test_id": "T03",
            "test_case": "Negative value constraint",
            "expected": "Reject negative reading",
            "observed": f"{len(invalid_errors)} rejected",
            "pass_fail": "PASS" if t03_pass else "FAIL",
            "evidence": "Synthetic constraint test"
        }
    ]

    save_validation(validation_results)

    print("SWYNEX SENSOR FIRMWARE SIMULATOR")
    print("--------------------------------")
    print("Input records:", len(records))
    print("Valid records:", len(normal_results))
    print("Rejected records:", len(normal_errors))
    print()
    print("VALIDATION RESULTS")

    for test in validation_results:
        print(
            test["test_id"],
            test["test_case"],
            ":", test["pass_fail"]
        )

    print()
    print("Output saved:", OUTPUT_FILE)
    print("Validation saved:", VALIDATION_FILE)


if __name__ == "__main__":
    main()

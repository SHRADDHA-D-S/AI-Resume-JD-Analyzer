
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.mcp_server import compute_skill_overlap

DATASET_PATH = PROJECT_ROOT / "eval" / "dataset.json"
RESULT_PATH = PROJECT_ROOT / "eval" / "evaluation_results.json"


def run_evaluation():

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    passed = 0
    failed = 0
    results = []

    print("\nRESUME-JD AGENT EVALUATION")
    print("=" * 45)

    for case in dataset:

        actual = compute_skill_overlap(
            case["resume_skills"],
            case["jd_skills"]
        )

        checks = {
            "matched_skills": (
                actual["matched_skills"]
                == case["expected_matched"]
            ),
            "missing_skills": (
                actual["missing_skills"]
                == case["expected_missing"]
            ),
            "match_percentage": (
                actual["match_percentage"]
                == case["expected_percentage"]
            )
        }

        success = all(checks.values())

        if success:
            passed += 1
            status = "PASS"
        else:
            failed += 1
            status = "FAIL"

        print(
            f"Test {case['id']:02d}: {status} | "
            f"Expected: {case['expected_percentage']}% | "
            f"Actual: {actual['match_percentage']}%"
        )

        results.append({
            "test_id": case["id"],
            "status": status,
            "checks": checks,
            "expected_percentage": case["expected_percentage"],
            "actual_result": actual
        })

    total = len(dataset)
    accuracy = round((passed / total) * 100, 2) if total else 0

    summary = {
        "total_tests": total,
        "passed": passed,
        "failed": failed,
        "evaluation_accuracy": accuracy,
        "results": results
    }

    with open(RESULT_PATH, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("=" * 45)
    print(f"Total tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Evaluation accuracy: {accuracy}%")
    print(f"\nResults saved to: {RESULT_PATH}")


if __name__ == "__main__":
    run_evaluation()

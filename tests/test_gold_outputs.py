import pandas as pd

from src.validation.validate_gold_outputs import validate_file


def test_gold_output_has_required_columns(tmp_path):
    csv_path = tmp_path / "gold_test.csv"

    df = pd.DataFrame(
        {
            "candidate_name": ["Test Candidate"],
            "court_name": ["Test Court"],
        }
    )

    df.to_csv(csv_path, index=False)

    result = validate_file(
        name="gold_test",
        path=csv_path,
        required_columns=["candidate_name", "court_name"],
    )

    assert result["validation_status"] == "passed"
    assert result["missing_columns"] == ""


def test_gold_output_fails_when_required_column_missing(tmp_path):
    csv_path = tmp_path / "gold_test.csv"

    df = pd.DataFrame(
        {
            "candidate_name": ["Test Candidate"],
        }
    )

    df.to_csv(csv_path, index=False)

    result = validate_file(
        name="gold_test",
        path=csv_path,
        required_columns=["candidate_name", "court_name"],
    )

    assert result["validation_status"] == "failed"
    assert "court_name" in result["missing_columns"]
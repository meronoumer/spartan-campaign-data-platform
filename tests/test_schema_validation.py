import pytest
from pydantic import ValidationError

from src.schemas.candidate_dossier import CandidateDossier


def make_valid_candidate(**overrides):
    data = {
        "candidate_name": "Test Candidate",
        "party": "Republican",
        "court_name": "Test Court",
        "court_type": "District",
        "incumbent_status": "Challenger",
        "public_discipline_flag": "No",
        "scjc_checked": "Yes",
        "overall_confidence": "High",
        "filer_id": "00090319",
        "bar_number": "24067148",
        "long_pending_pct": 0.5,
    }

    data.update(overrides)
    return data


def test_long_pending_pct_accepts_valid_value():
    candidate = CandidateDossier(
        **make_valid_candidate(long_pending_pct=0.5)
    )

    assert candidate.long_pending_pct == 0.5


def test_long_pending_pct_rejects_value_above_one():
    with pytest.raises(ValidationError):
        CandidateDossier(
            **make_valid_candidate(long_pending_pct=1.1)
        )


def test_long_pending_pct_rejects_negative_value():
    with pytest.raises(ValidationError):
        CandidateDossier(
            **make_valid_candidate(long_pending_pct=-0.1)
        )
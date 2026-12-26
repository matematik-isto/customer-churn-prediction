# tests/data/test_validate_all_data.py

import pandas as pd
import pytest

import src.data.validate_data as validation


def test_validate_all_data_missing_dataset():
    data = {
        "phone": pd.DataFrame(
            {
                "customer_id": ["5575-GNVDE", "3668-QPYBK"], 
                "multiple_lines": ["no", "no"]
            }
        )
    }

    with pytest.raises(ValueError, match="Dataset 'personal' is missing"):
        validation.validate_all_data(data)


def test_validate_all_data_invalid_stage():
    with pytest.raises(ValueError, match="Invalid validation stage"):
        validation.validate_all_data({}, stage="invalid")


def test_validate_all_data_calls_all_validators(monkeypatch):
    calls = []

    def mock_validator(df, stage):
        calls.append(stage)

    monkeypatch.setattr(
        validation, "validate_phone", mock_validator
    )
    monkeypatch.setattr(
        validation, "validate_personal", mock_validator
    )
    monkeypatch.setattr(
        validation, "validate_internet", mock_validator
    )
    monkeypatch.setattr(
        validation, "validate_contract", mock_validator
    )

    data = {
        name: pd.DataFrame()
        for name in ["phone", "personal", "internet", "contract"]
    }

    validation.validate_all_data(data, stage="raw")

    assert calls == ["raw"] * 4
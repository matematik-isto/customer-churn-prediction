# tests/data/test_validate_general.py

import pandas as pd
import pytest

from src.data.validate_data import (
    validate_required_columns,
    validate_unique_column,
    validate_not_null,
    validate_allowed_values
)


# Tests for validate_required_column

def test_validate_required_columns_passes():
    df = pd.DataFrame({
        "CustomerID": ["001", "002"],
        "MultipleLines": ["Yes", "No"]
    })

    validate_required_columns(
        df, ["customer_id", "multiple_lines"]
    )


def test_validate_required_columns_raises_error():
    df = pd.DataFrame({
        "CustomerID": ["001", "002"]
    })

    with pytest.raises(ValueError, match="Missing required columns"):
        validate_required_columns(
            df, ["customer_id", "multiple_lines"]
        )


# Tests for validate_unique_column

def test_validate_unique_column_passes():
    df = pd.DataFrame({
        "CustomerID": ["001", "002", "003"]
    })

    validate_unique_column(df, "customer_id")


def test_validate_unique_column_raises_error():
    df = pd.DataFrame({
        "CustomerID": ["001", "002", "001"]
    })

    with pytest.raises(ValueError, match="Duplicate values"):
        validate_unique_column(df, "customer_id")


def test_validate_unique_column_missing_column():
    df = pd.DataFrame({"name": ["Ana", "Luis"]})

    with pytest.raises(ValueError, match="not found"):
        validate_unique_column(df, "customer_id")


# Tests for validate_not_null

def test_validate_not_null_passes():
    df = pd.DataFrame({
        "customer_id": ["001", "002"],
        "gender": ["male", "female"]
    })

    validate_not_null(df, ["customer_id", "gender"])


def test_validate_not_null_raises_error():
    df = pd.DataFrame({
        "customer_id": ["001", None, "003"]
    })

    with pytest.raises(ValueError, match="contains 1 null values"):
        validate_not_null(df, ["customer_id"])


# Tests for validate_allowed_values

def test_validate_allowed_values_passes():
    df = pd.DataFrame({
        "MultipleLines": ["Yes", "No", "Yes", None]
    })

    validate_allowed_values(
        df,
        {"multiple_lines": ["yes", "no"]},
        normalize_values=True
    )


def test_validate_allowed_values_blocking():
    df = pd.DataFrame({
        "MultipleLines": ["Yes", "Unknown"]
    })

    with pytest.raises(ValueError, match="Invalid values"):
        validate_allowed_values(
            df,
            {"multiple_lines": ["yes", "no"]},
            blocking=True,
            normalize_values=True
        )


def test_validate_allowed_values_non_blocking():
    df = pd.DataFrame({
        "MultipleLines": ["Yes", "Unknown"]
    })

    with pytest.warns(RuntimeWarning, match="Invalid values"):
        validate_allowed_values(
            df,
            {"multiple_lines": ["yes", "no"]},
            blocking=False,
            normalize_values=True
        )


def test_validate_allowed_values_missing_column():
    df = pd.DataFrame({
        "customer_id": ["001", "002"]
    })

    with pytest.raises(ValueError, match="not found"):
        validate_allowed_values(
            df,
            {"multiple_lines": ["yes", "no"]}
        )
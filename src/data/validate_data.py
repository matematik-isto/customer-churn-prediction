# src/data/validate_data.py

import pandas as pd
import warnings
from collections.abc import Sequence
from src.data import validation_rules as rules
from src.data.text_utils import normalize_text_strings

# --------------------------------------------------
# GENERAL VALIDATION FUNCTIONS
# --------------------------------------------------

def validate_required_columns(df: pd.DataFrame, required_columns: Sequence[str]) -> None:
    """Check that all required columns exist."""

    normalized_columns = {
        normalize_text_strings(column): column
        for column in df.columns
    }

    missing_columns = set(required_columns) - set(normalized_columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )


def validate_unique_column(df: pd.DataFrame, column: str) -> None:
    """Check that a column contains unique values."""
    column_name = next(
        (
            col for col in df.columns
            if normalize_text_strings(col) == column
        ),
            None
    )
    if column_name is None:
        raise ValueError(f"Column '{column}' not found in DataFrame.")
    
    if df[column_name].duplicated().any():
        duplicates = df.loc[
            df[column_name].duplicated(keep=False), column_name
        ].unique().tolist()

        raise ValueError(
            f"Duplicate values in {column_name}: {duplicates[:10]}"
        )


def validate_not_null(df: pd.DataFrame, columns: Sequence[str]) -> None:
    """Check that specified columns do not contain null values."""

    for column in columns:
        if df[column].isna().any():
            count = int(df[column].isna().sum())

            raise ValueError(
                f"Column '{column}' contains {count} null values."
            )


def validate_allowed_values(
    df: pd.DataFrame,
    allowed_values: dict[str, Sequence[str | int]],
    blocking: bool = True,
    normalize_values: bool = False
) -> None:
    """Check that columns contain only permitted values."""

    for column, values_set in allowed_values.items():
        column_name = next(
            (
                col for col in df.columns
                if normalize_text_strings(col) == column
            ),
            None
        )
        if column_name is None:
            raise ValueError(
                    f"Column '{column}' not found in DataFrame."
            )
        if normalize_values:
            treated_values = {
                normalize_text_strings(value)
                if isinstance(value, str) else value
                for value in values_set
            }

            treated_column = df[column_name].map(
                lambda value: (
                    normalize_text_strings(value)
                    if isinstance(value, str)
                    else value
                )
            )

        else:
            treated_values = set(values_set)
            treated_column = df[column_name]


        invalid_mask = (
            treated_column.notna()
            & ~treated_column.isin(treated_values)
        )

        if invalid_mask.any():
            invalid = df.loc[
                invalid_mask, column_name
            ].unique().tolist()

            message = f"Invalid values in '{column}': {invalid[:10]}"
            if blocking:
                raise ValueError(message)
            warnings.warn(message, RuntimeWarning, stacklevel=2)
                

# --------------------------------------------------
# FILE-SPECIFIC VALIDATIONS
# --------------------------------------------------

def validate_contract(df: pd.DataFrame, stage: str = 'raw') -> None:
    """Validate the contract dataset."""

    validate_required_columns(
        df, rules.CONTRACT_REQUIRED_COLUMNS
    )

    if stage == 'raw':
        validate_allowed_values(
            df,
            rules.CONTRACT_ALLOWED_VALUES,
            blocking=False,
            normalize_values=True
        )

    elif stage == 'cleaned':
        validate_unique_column(
            df, rules.CUSTOMER_ID_COLUMN
        )
        validate_not_null(
            df, rules.CONTRACT_NOT_NULL_COLUMNS
        )
        validate_allowed_values(
            df, 
            rules.CONTRACT_ALLOWED_VALUES
        )


def validate_personal(df: pd.DataFrame, stage: str = 'raw') -> None:
    """Validate the personal dataset."""

    validate_required_columns(
        df, rules.PERSONAL_REQUIRED_COLUMNS
    )
    if stage == 'raw':
        validate_allowed_values(
            df,
            rules.PERSONAL_ALLOWED_VALUES,
            blocking=False,
            normalize_values=True
        )

    elif stage == 'cleaned':
        validate_unique_column(
            df, rules.CUSTOMER_ID_COLUMN
        )
        validate_not_null(
            df, rules.PERSONAL_NOT_NULL_COLUMNS
        )
        validate_allowed_values(
            df, rules.PERSONAL_ALLOWED_VALUES
        )


def validate_internet(df: pd.DataFrame, stage: str = 'raw') -> None:
    """Validate the internet dataset."""

    validate_required_columns(
        df, rules.INTERNET_REQUIRED_COLUMNS
    )
    if stage == 'raw':
        validate_allowed_values(
            df,
            rules.INTERNET_ALLOWED_VALUES,
            blocking=False,
            normalize_values=True
        )

    elif stage == 'cleaned':
        validate_unique_column(
            df, rules.CUSTOMER_ID_COLUMN
        )
        validate_not_null(
            df, rules.INTERNET_NOT_NULL_COLUMNS
        )
        validate_allowed_values(
            df, rules.INTERNET_ALLOWED_VALUES
        )


def validate_phone(df: pd.DataFrame, stage: str = 'raw') -> None:
    """Validate the phone dataset."""

    validate_required_columns(
        df, rules.PHONE_REQUIRED_COLUMNS
    )

    if stage == 'raw':
        validate_allowed_values(
            df,
            rules.PHONE_ALLOWED_VALUES,
            blocking=False,
            normalize_values=True
        )

    elif stage == 'cleaned':
        validate_unique_column(
            df, rules.CUSTOMER_ID_COLUMN
        )
        validate_not_null(
            df, rules.PHONE_NOT_NULL_COLUMNS
        )
        validate_allowed_values(
            df, rules.PHONE_ALLOWED_VALUES
        )


# --------------------------------------------------
# DATASET VALIDATION COORDINATOR
# --------------------------------------------------

def validate_all_data(data: dict[str, pd.DataFrame], stage: str = 'raw') -> None:
    """Validate all datasets."""

    validators = {
        "phone": validate_phone,
        "personal": validate_personal,
        "internet": validate_internet,
        "contract": validate_contract,
    }

    if stage not in {'raw', 'cleaned'}:
        raise ValueError(f"Invalid validation stage: {stage}")

    for name, validator in validators.items():

        if name not in data:
            raise ValueError(
                f"Dataset '{name}' is missing."
            )

        validator(data[name], stage)

def validate_integrated_data(df: pd.DataFrame):
    """Validate data, after merge. """
    
    validate_required_columns(
        df, rules.FULL_DATA_REQUIRED_COLUMNS
    )
    validate_unique_column(
            df, rules.CUSTOMER_ID_COLUMN
        )
    validate_not_null(
            df, rules.FULL_DATA_NOT_NULL_COLUMNS
        )
    validate_allowed_values(
            df, rules.FULL_DATA_ALLOWED_VALUES
        )
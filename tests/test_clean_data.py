# tests/test_clean_data.py

import pandas as pd
import pytest

from src.data import clean_data


@pytest.fixture
def mock_validation_rules(monkeypatch):
    """Set controlled allowed-value columns for cleaning tests."""
    monkeypatch.setattr(
        clean_data.rules,
        "CONTRACT_ALLOWED_VALUES",
        ["contract_type"]
    )
    monkeypatch.setattr(
        clean_data.rules,
        "PERSONAL_ALLOWED_VALUES",
        ["gender"]
    )
    monkeypatch.setattr(
        clean_data.rules,
        "INTERNET_ALLOWED_VALUES",
        ["internet_service"]
    )
    monkeypatch.setattr(
        clean_data.rules,
        "PHONE_ALLOWED_VALUES",
        ["multiple_lines"]
    )


# --------------------------------------------------
# normalize_text_strings
# --------------------------------------------------

@pytest.mark.parametrize(
    "input_text, expected",
    [
        ("MultipleLines", "multiple_lines"),
        ("InternetService", "internet_service"),
        ("Total Charges", "total_charges"),
        ("Month-to-month", "month_to_month"),
        ("Customer ID", "customer_id"),
    ]
)
def test_normalize_text_strings(input_text, expected):
    # Act
    result = clean_data.normalize_text_strings(input_text)

    # Assert
    assert result == expected


# --------------------------------------------------
# clean_contract
# --------------------------------------------------

def test_clean_contract(mock_validation_rules):
    # Arrange
    df = pd.DataFrame({
        "Customer ID": [" 001 ", "002 ", "002 "],
        "Begin Date": [
            "2023-01-01",
            "2023-02-01",
            "2023-02-01"
        ],
        "End Date": [
            "2024-01-01",
            "No",
            "No"
        ],
        "Contract Type": [
            "Month-to-month",
            "One year",
            "One year"
        ],
        "Total Charges": ["", "100", "100"]
    })

    # Act
    result = clean_data.clean_contract(df)

    # Assert
    assert list(result.columns) == [
        "customer_id",
        "begin_date",
        "end_date",
        "contract_type",
        "total_charges"
    ]

    assert len(result) == 2

    assert result["customer_id"].tolist() == [
        "001",
        "002"
    ]

    assert result["contract_type"].tolist() == [
        "month_to_month",
        "one_year"
    ]

    assert pd.api.types.is_datetime64_any_dtype(
        result["begin_date"]
    )

    assert pd.api.types.is_datetime64_any_dtype(
        result["end_date"]
    )

    assert pd.isna(result["end_date"].iloc[1])

    assert result["total_charges"].tolist() == [
        0,
        100
    ]


# --------------------------------------------------
# clean_personal
# --------------------------------------------------

def test_clean_personal(mock_validation_rules):
    # Arrange
    df = pd.DataFrame({
        "Customer ID": [" 001 ", "002 ", "002 "],
        "Gender": ["Female", "Male", "Male"]
    })

    # Act
    result = clean_data.clean_personal(df)

    # Assert
    expected = pd.DataFrame({
        "customer_id": ["001", "002"],
        "gender": ["female", "male"]
    })

    pd.testing.assert_frame_equal(result, expected)


# --------------------------------------------------
# clean_internet
# --------------------------------------------------

def test_clean_internet(mock_validation_rules):
    # Arrange
    df = pd.DataFrame({
        "Customer ID": [" 001 ", "002 ", "002 "],
        "Internet Service": [
            "Fiber optic",
            "DSL",
            "DSL"
        ]
    })

    # Act
    result = clean_data.clean_internet(df)

    # Assert
    expected = pd.DataFrame({
        "customer_id": ["001", "002"],
        "internet_service": [
            "fiber_optic",
            "dsl"
        ]
    })

    pd.testing.assert_frame_equal(result, expected)


# --------------------------------------------------
# clean_phone
# --------------------------------------------------

def test_clean_phone(mock_validation_rules):
    # Arrange
    df = pd.DataFrame({
        "Customer ID": [" 001 ", "002 ", "002 "],
        "Multiple Lines": ["Yes", "No", "No"]
    })

    # Act
    result = clean_data.clean_phone(df)

    # Assert
    expected = pd.DataFrame({
        "customer_id": ["001", "002"],
        "multiple_lines": ["yes", "no"]
    })

    pd.testing.assert_frame_equal(result, expected)


# --------------------------------------------------
# clean_all_data
# --------------------------------------------------

def test_clean_all_data(mock_validation_rules):
    # Arrange
    data = {
        "contract": pd.DataFrame({
            "Customer ID": [" 001 "],
            "Begin Date": ["2023-01-01"],
            "End Date": ["No"],
            "Contract Type": ["Month-to-month"],
            "Total Charges": ["100"]
        }),

        "personal": pd.DataFrame({
            "Customer ID": [" 001 "],
            "Gender": ["Female"]
        }),

        "internet": pd.DataFrame({
            "Customer ID": [" 001 "],
            "Internet Service": ["Fiber optic"]
        }),

        "phone": pd.DataFrame({
            "Customer ID": [" 001 "],
            "Multiple Lines": ["Yes"]
        })
    }

    # Act
    result = clean_data.clean_all_data(data)

    # Assert
    assert set(result.keys()) == {
        "contract",
        "personal",
        "internet",
        "phone"
    }

    assert result["contract"].loc[0, "customer_id"] == "001"
    assert result["personal"].loc[0, "gender"] == "female"
    assert result["internet"].loc[0, "internet_service"] == "fiber_optic"
    assert result["phone"].loc[0, "multiple_lines"] == "yes"


# --------------------------------------------------
# Input immutability
# --------------------------------------------------

@pytest.mark.parametrize(
    "clean_function, column, value",
    [
        (clean_data.clean_personal, "Gender", "Female"),
        (clean_data.clean_internet, "Internet Service", "Fiber optic"),
        (clean_data.clean_phone, "Multiple Lines", "Yes")
    ]
)
def test_clean_functions_do_not_modify_original_dataframe(
    mock_validation_rules,
    clean_function,
    column,
    value
):
    # Arrange
    df = pd.DataFrame({
        "Customer ID": [" 001 "],
        column: [value]
    })

    original = df.copy(deep=True)

    # Act
    clean_function(df)

    # Assert
    pd.testing.assert_frame_equal(df, original)

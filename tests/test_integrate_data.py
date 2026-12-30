# tests/test_integrate_data.py

import pandas as pd
import pytest
from src.data.integrate_data import integrate_data

@pytest.fixture
def sample_data():
    contract = pd.DataFrame({
        "customer_id": ["001", "002", "003"],
        "type": ["one_year", "month_to_month", "two_year"],
    })
    personal = pd.DataFrame({
        "customer_id": ["001", "002"],
        "gender": ["male", "female"],
    })
    internet = pd.DataFrame({
        "customer_id": ["001", "003"],
        "internet_service": ["fiber_optic", "dsl"],
    })
    phone = pd.DataFrame({
        "customer_id": ["001", "002", "003"],
        "phone_service": ["yes", "yes", "no"],
    })
    return {
        "contract": contract,
        "personal": personal,
        "internet": internet,
        "phone": phone,
    }

def test_integrate_data_returns_expected_dataframe(sample_data) -> None:
    result = integrate_data(sample_data)
    assert isinstance(result, pd.DataFrame)
    assert len(result) == 3
    expected_columns = {
        "customer_id",
        "type",
        "gender",
        "phone_service",
        "internet_service",
    }
    assert expected_columns.issubset(result.columns)

def test_integrate_data_preserves_all_customers(sample_data) -> None:
    result = integrate_data(sample_data)
    expected_ids = set(sample_data["contract"]["customer_id"])
    actual_ids = set(result["customer_id"])
    assert actual_ids == expected_ids


def test_integrate_data_preserves_missing_records(sample_data) -> None:
    result = integrate_data(sample_data)
    customer_002 = result.loc[result["customer_id"] == "002"].iloc[0]
    assert pd.isna(customer_002["internet_service"])
    customer_003 = result.loc[result["customer_id"] == "003"].iloc[0]
    assert pd.isna(customer_003["gender"])


def test_integrate_data_returns_unique_customers(sample_data) -> None:
    result = integrate_data(sample_data)
    assert result["customer_id"].is_unique

def test_integrate_data_raises_error_on_duplicates(sample_data) -> None:
    sample_data["contract"] = pd.concat(
        [
            sample_data["contract"],
            sample_data["contract"].iloc[[0]],
        ],
        ignore_index=True,
    )
    with pytest.raises(pd.errors.MergeError):
        integrate_data(sample_data)

def test_integrate_data_does_not_modify_input(sample_data) -> None:
    original_data = {
        name: df.copy(deep=True)
        for name, df in sample_data.items()
    }
    integrate_data(sample_data)
    for name in sample_data:
        pd.testing.assert_frame_equal(
            sample_data[name],
            original_data[name],
        )
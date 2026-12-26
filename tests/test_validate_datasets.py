# tests/data/test_validate_datasets.py

import pandas as pd
import pytest

from src.data.validate_data import (
    validate_contract,
    validate_personal,
    validate_internet,
    validate_phone
)

# Contract

def test_validate_contract_raw_passes():
    df = pd.DataFrame(
        {
            "customerID": ["001"],
            "BeginDate": ["2000-01-01"],
            "EndDate": ["2000-12-31"],
            "Type": ["Month-to-month"],
            "PaperlessBilling": ["Yes"],
            "PaymentMethod": ["Electronic check"],
            "MonthlyCharges": [100.0],
            "TotalCharges": [100.0]
        }
    )
    validate_contract(df, stage='raw')

def test_validate_contract_raw_warns_invalid_values():
    df = pd.DataFrame(
        {
            "customerID": ["001"],
            "BeginDate": ["2000-01-01"],
            "EndDate": ["2000-12-31"],
            "Type": ["Daily"],
            "PaperlessBilling": ["NA"],
            "PaymentMethod": ["Electronic check"],
            "MonthlyCharges": [-100.0],
            "TotalCharges": [100.0]
        }
    )
    with pytest.warns(RuntimeWarning) as record:
        validate_contract(df, stage='raw')

    assert len(record) == 2

    messages = [str(w.message) for w in record]

    assert "Invalid values in 'type': ['Daily']" in messages
    assert "Invalid values in 'paperless_billing': ['NA']" in messages

def test_validate_contract_cleaned_passes():
    df = pd.DataFrame(
        {
            "customer_id": ["001"],
            "begin_date": ["2000-01-01"],
            "end_date": ["2000-12-31"],
            "type": ["month_to_month"],
            "paperless_billing": ["yes"],
            "payment_method": ["electronic_check"],
            "monthly_charges": [100.0],
            "total_charges": [100.0]
        }
    )
    validate_contract(df, stage='cleaned')

def test_validate_contract_cleaned_rejects_duplicates():
    df = pd.DataFrame(
        {
            "customer_id": ["001", "001"],
            "begin_date": ["2000-01-01", "2020-0-01"],
            "end_date": ["2000-12-31", "2020-01-02"],
            "type": ["month_to_month", "month_to_month"],
            "paperless_billing": ["yes", "no"],
            "payment_method": ["electronic_check","mailed_check"],
            "monthly_charges": [100.0, 35.1],
            "total_charges": [100.0, None]
        }
    )
    with pytest.raises(ValueError, match= "Duplicate values in customer_id: \\['001'\\]"):
        validate_contract(df, stage='cleaned')

# Personal

def test_validate_personal_raw_passes():
    df = pd.DataFrame(
        {
            "CustomerId": ["a001"],
            "gender": ["Male"],
            "SeniorCitizen": [1],
            "Partner": ["no "],
            "dependents": ["Yes"],
        }
    )
    validate_personal(df, stage='raw')

def test_validate_personal_raw_warns_invalid_values():
    df = pd.DataFrame(
        {
            "customer_id": ["a001"],
            "gender": ["two-souls"],
            "senior_citizen": [1],
            "partner": ["no"],
            "dependents": ["Yes"],
        }
    )
    with pytest.warns(RuntimeWarning, match="Invalid values in 'gender': \\['two-souls'\\]" ):
        validate_personal(df, stage='raw')

def test_validate_personal_cleaned_passes():
    df = pd.DataFrame(
        {
            "customer_id": ["a001"],
            "gender": ["male"],
            "senior_citizen": [1],
            "partner": ["no"],
            "dependents": ["yes"],
        }
    )
    validate_personal(df, stage='cleaned')

def test_validate_personal_cleaned_rejects_duplicates():
    df = pd.DataFrame(
        {
            "customer_id": ["001", "001"],
            "gender": ["male", "female"],
            "senior_citizen": [1, 0],
            "partner": ["no", "no"],
            "dependents": ["yes", "no"],
        }
    )
    with pytest.raises(ValueError, match= "Duplicate values in customer_id: \\['001'\\]"):
        validate_personal(df, stage='cleaned')


# Internet

def test_validate_internet_raw_passes():
    df = pd.DataFrame(
        {
            "CustomerId": ["a001"],
            "InternetService": ["DSL"],
            "OnlineSecurity": ["No"],
            "OnlineBackup": ["No "],
            "DeviceProtection": ["Yes"],
            "TechSupport": ["Yes"],
            "StreamingTV": ["Yes"],
            "StreamingMovies": ["Yes"]
        }
    )
    validate_internet(df, stage='raw')

def test_validate_internet_raw_warns_invalid_values():
    df = pd.DataFrame(
        {
            "CustomerId": ["a001"],
            "InternetService": ["Future Net"],
            "OnlineSecurity": ["No"],
            "OnlineBackup": ["No "],
            "DeviceProtection": ["Yes"],
            "TechSupport": ["Yes"],
            "StreamingTV": ["Yes"],
            "StreamingMovies": ["Yes"]
        }
    )
    with pytest.warns(RuntimeWarning, match="Invalid values in 'internet_service': \\['Future Net'\\]" ):
        validate_internet(df, stage='raw')

def test_validate_internet_cleaned_passes():
    df = pd.DataFrame(
        {
            "customer_id": ["a001"],
            "internet_service": ["fiber_optic"],
            "online_security": ["no"],
            "online_backup": ["no"],
            "device_protection": ["yes"],
            "tech_support": ["yes"],
            "streaming_tv": ["yes"],
            "streaming_movies": ["yes"]
        }
    )
    validate_internet(df, stage='cleaned')

def test_validate_intenet_cleaned_rejects_duplicates():
    df = pd.DataFrame(
        {
            "customer_id": ["001", "001"],
            "internet_service": ["fiber optic", "dsl"],
            "online_security": ["no", "yes"],
            "online_backup": ["no", "no"],
            "device_protection": ["yes", "no"],
            "tech_support": ["yes", "no"],
            "streaming_tv": ["yes", "no"],
            "streaming_movies": ["yes", "no"]
        }
    )
    with pytest.raises(ValueError, match= "Duplicate values in customer_id: \\['001'\\]"):
        validate_internet(df, stage='cleaned')

# Phone

def test_validate_phone_raw_passes():
    df = pd.DataFrame(
        {
            "CustomerId": ["a001"],
            "MultipleLines": ["Yes"],
        }
    )
    validate_phone(df, stage='raw')

def test_validate_phone_raw_warns_invalid_values():
    df = pd.DataFrame(
        {
            "CustomerId": ["a001"],
            "MultipleLines": ["Five"]
        }
    )
    with pytest.warns(RuntimeWarning, match="Invalid values in 'multiple_lines': \\['Five'\\]" ):
        validate_phone(df, stage='raw')

def test_validate_phone_cleaned_passes():
    df = pd.DataFrame(
        {
            "customer_id": ["a001"],
            "multiple_lines": ["yes"]
        }
    )
    validate_phone(df, stage='cleaned')

def test_validate_phone_cleaned_rejects_duplicates():
    df = pd.DataFrame(
        {
            "customer_id": ["001", "001"],
            "multiple_lines": ["yes", "no"]
        }
    )
    with pytest.raises(ValueError, match= "Duplicate values in customer_id: \\['001'\\]"):
        validate_phone(df, stage='cleaned')

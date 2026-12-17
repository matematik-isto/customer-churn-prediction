# src/data/clean_data.py

import pandas as pd
from src.data import validation_rules as rules
from src.data.text_utils import normalize_text_strings

def clean_contract(df:pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    colnames = [normalize_text_strings(col) for col in df.columns]
    df.columns = colnames
 
    df['begin_date'] = pd.to_datetime(df['begin_date'], errors="coerce")
    df["end_date"] = df["end_date"].replace({
        "no": pd.NA,
        "No": pd.NA,
        "nO": pd.NA,
        "NO": pd.NA})
    df['end_date'] = pd.to_datetime(df['end_date'], errors="coerce")

    # Normalize categorical values
    for column in rules.CONTRACT_TEXT_COLUMNS:
        df[column] = df[column].apply(normalize_text_strings)

    # Convert numeric columns
    # Total charges is blank when it is a new contract, likely. Replace by zero

    max_date = df['end_date'].max()
    df.loc[ (df['total_charges'].str.strip()=='') & (df["end_date"]==max_date) ,'total_charges'] = '0' 

    for column in rules.CONTRACT_NUMERIC_COLUMNS:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )


    # Clean customer_id whitespaces
    df["customer_id"] = df["customer_id"].str.strip()

    df=df.drop_duplicates()
    return df


def clean_personal(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    colnames = [normalize_text_strings(col) for col in df.columns]
    df.columns = colnames

    # Normalize categorical values
    for column in rules.PERSONAL_TEXT_COLUMNS:
        df[column] = df[column].apply(normalize_text_strings)

    # Convert numeric columns
    for column in rules.PERSONAL_NUMERIC_COLUMNS:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Clean customer_id whitespaces
    df["customer_id"] = df["customer_id"].str.strip()

    df=df.drop_duplicates()
    return df


def clean_internet(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    colnames = [normalize_text_strings(col) for col in df.columns]
    df.columns = colnames

    # Normalize categorical values
    for column in rules.INTERNET_TEXT_COLUMNS:
        df[column] = df[column].apply(normalize_text_strings)

    # Convert numeric columns
    for column in rules.INTERNET_NUMERIC_COLUMNS:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Clean customer_id whitespaces
    df["customer_id"] = df["customer_id"].str.strip()

    df=df.drop_duplicates()
    return df


def clean_phone(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    colnames = [normalize_text_strings(column) for column in df.columns]
    df.columns = colnames

    # Normalize categorical values
    for column in rules.PHONE_TEXT_COLUMNS:
        df[column] = df[column].apply(normalize_text_strings)
        
    # Convert numeric columns
    for column in rules.PHONE_NUMERIC_COLUMNS:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Clean customer_id whitespaces
    df["customer_id"] = df["customer_id"].str.strip()

    df=df.drop_duplicates()
    return df


def clean_all_data(data: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
    result = {}
    result["contract"] = clean_contract(data["contract"])
    result["personal"] = clean_personal(data["personal"])
    result["internet"] = clean_internet(data["internet"])
    result["phone"] = clean_phone(data["phone"])
    return result
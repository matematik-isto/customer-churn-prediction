# src/data/clean_data.py

import pandas as pd
import re
from datetime import datetime
from src.data import validation_rules as rules


def normalize_text_strings(text: str) -> str:
    """Normalize a string. Primarily used to rename column names. Returns lower case words divided by underscores.
    Args:
        text: String to normalize.

    Returns:
        Normalized string.
    """
    reserved_words = ("date", "name", "type", "value", "charge", "lines")

    # 1. Insert an underscore between lowercase and uppercase letters.
    text = re.sub(r"([a-z])([A-Z])", r"\1_\2", text)

    # 2. Convert to lowercase.
    text = text.lower()

    # 3. Prefix reserved substrings unless they start at position zero.
    pattern = r"(?<!^)(?:" + "|".join(map(re.escape, reserved_words)) + r")"
    text = re.sub(pattern, r"_\g<0>", text)

    # 4. Replace consecutive non-alphanumeric with an underscore.
    text = re.sub(r"[^a-z0-9]+", "_", text)

    # 5. Remove non-alphanumeric characters from the beginning and end.
    text = re.sub(r"^[^a-z0-9]+|[^a-z0-9]+$", "", text)

    return text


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
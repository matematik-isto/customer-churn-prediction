# src/data/integrate_data.py

import pandas as pd
from src.data import validation_rules as rules

def integrate_data(data: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """Integrate the four cleaned data sources into one DataFrame. 
    This function only works with the specific contract, personal,
    internet and phone dataframes in a dictionary"""

    contract = data["contract"]
    personal = data["personal"]
    internet = data["internet"]
    phone = data["phone"]

    df = (
        contract
        .merge(
            personal,
            on="customer_id",
            how="left",
            validate="one_to_one",
        )
        .merge(
            internet,
            on="customer_id",
            how="left",
            validate="one_to_one",
        )
        .merge(
            phone,
            on="customer_id",
            how="left",
            validate="one_to_one",
        )
    )
    
    return df


def handle_nulls_generated_by_join(df: pd.DataFrame) -> pd.DataFrame:

    internet_cols = rules.INTERNET_REQUIRED_COLUMNS
    df[internet_cols] = df[internet_cols].fillna("no_internet_service")

    phone_cols = rules.PHONE_REQUIRED_COLUMNS
    df[phone_cols] = df[phone_cols].fillna("no_phone_service")

    return df
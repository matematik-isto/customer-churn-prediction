# src/data/integrate_data.py

import pandas as pd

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
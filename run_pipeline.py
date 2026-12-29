# run_pipeline.py

from pathlib import Path

from src.data.load_data import load_data
from src.data.save_data import save_clean_raw_data, save_data
from src.data.validate_data import validate_all_data, validate_integrated_data
from src.data.clean_data import clean_all_data
from src.data.integrate_data import integrate_data, handle_nulls_generated_by_join

PROJECT_ROOT = Path(__file__).resolve().parent
RAW_DATA_FOLDER =  PROJECT_ROOT / "data" / "raw"
INTERIM_DATA_FOLDER = PROJECT_ROOT / "data" / "interim"
PROCESSED_DATA_FOLDER = PROJECT_ROOT / "data" / "processed"

def run_pipeline():
    """Execute the data ingestion and cleaning pipeline."""

    raw_data = load_data(RAW_DATA_FOLDER)

    validate_all_data(raw_data, stage='raw')

    cleaned_data = clean_all_data(raw_data)

    validate_all_data(cleaned_data, stage='cleaned')

    save_clean_raw_data(cleaned_data, INTERIM_DATA_FOLDER)

    df = integrate_data(cleaned_data)

    df = handle_nulls_generated_by_join(df)

    validate_integrated_data(df)

    save_data(df, PROCESSED_DATA_FOLDER)

    return df


if __name__ == "__main__":
    run_pipeline()

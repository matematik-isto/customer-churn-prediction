# run_pipeline.py

from pathlib import Path

from src.data.load_data import load_data
from src.data.validate_data import validate_all_data
from src.data.clean_data import clean_all_data
from src.data.save_data import save_clean_raw_data


PROJECT_ROOT = Path(__file__).resolve().parent


def run_pipeline():
    """Execute the data ingestion and cleaning pipeline."""

    raw_data = load_data(PROJECT_ROOT / "data" / "raw")

    validate_all_data(raw_data, stage='raw')

    cleaned_data = clean_all_data(raw_data)

    validate_all_data(cleaned_data, stage='cleaned')

    save_clean_raw_data(
        cleaned_data,
        PROJECT_ROOT / "data" / "interim"
    )


if __name__ == "__main__":
    run_pipeline()

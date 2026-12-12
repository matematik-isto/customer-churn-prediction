# src/data/save_data.py

from pathlib import Path
import pandas as pd


def save_clean_raw_data(
    data: dict[str, pd.DataFrame],
    output_dir: str | Path
) -> None:
    """Save cleaned DataFrames as CSV files.

    Args:
        data: Dictionary containing cleaned DataFrames.
        output_dir: Directory where CSV files will be saved.

    Raises:
        ValueError: If the dictionary is empty or contains invalid DataFrames.
        OSError: If a file cannot be written.
    """
    if not data:
        raise ValueError("No data available to save.")

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    for name, df in data.items():
        if not isinstance(df, pd.DataFrame):
            raise ValueError(
                f"Expected a DataFrame for '{name}'."
            )

        if df.empty:
            raise ValueError(
                f"Cannot save empty DataFrame: '{name}'."
            )

        file_path = output_path / f"{name}_clean.csv"

        df.to_csv(file_path, index=False)

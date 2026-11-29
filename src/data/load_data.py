# src/data/load_data.py

from pathlib import Path
import pandas as pd  # type: ignore[import-untyped]

def load_csv(path: str | Path) -> pd.DataFrame:
    """
    Load a CSV file into a pandas DataFrame.

    The function checks that the file exists, is not empty, and
    can be successfully parsed before returning its contents.

    Args:
        path: Path to the CSV file.

    Returns:
        A DataFrame containing the CSV records.

    Raises:
        FileNotFoundError: If the specified file does not exist.
        ValueError: If the file is empty, cannot be parsed, has
            an encoding error, or contains no records.
    """
    file_path = Path(path)
    if not file_path.is_file():
        raise FileNotFoundError(f'File not found: {file_path}')

    if file_path.stat().st_size == 0:
        raise ValueError(f"File is empty: {path}")

    try:
        df = pd.read_csv(file_path)
    except ( # Treat all next 3 errors as value error
        pd.errors.EmptyDataError,
        pd.errors.ParserError,
        UnicodeDecodeError
    ) as e:
        raise ValueError(f"Could not read {path}: {e}") from e

    if df.empty:
        raise ValueError(f"CSV contains no records: {path}")
    return df


def load_data(data_dir: str | Path) -> dict[str, pd.DataFrame]:
    """
    Load all source CSV files required by the churn prediction project.

    The function reads the internet, phone, personal, and contract
    datasets from the specified directory and organizes them into
    a dictionary using their corresponding dataset names as keys.

    Args:
        data_dir: Directory containing the source CSV files.

    Returns:
        A dictionary mapping dataset names to their corresponding
        pandas DataFrames.

    Raises:
        FileNotFoundError: If any required CSV file does not exist.
        ValueError: If any required CSV file is empty or cannot
            be successfully read.
    """
    data_dir = Path(data_dir)

    files = {
        "internet": "internet.csv",
        "phone": "phone.csv",
        "personal": "personal.csv",
        "contract": "contract.csv",
    }

    data = {}

    for name, filename in files.items():
        file_path = data_dir / filename
        data[name] = load_csv(file_path)
    return data
# tests/test_load_data.py

# run from root folder with the command: pytest tests/test_load_csv.py -v
import pandas as pd  # type: ignore[import-untyped]
import pytest
from pathlib import Path
from src.data.load_data import load_csv


def test_load_csv_returns_dataframe(tmp_path: Path):
    """
    Verify that load_csv returns a DataFrame with the expected contents.

    Creates a CSV file with multiple records and checks that the
    resulting DataFrame matches the expected data.
    """
    # Arrange
    file_path = tmp_path / "test.csv"
    file_path.write_text(
        "id,name\n1,Ana\n2,Pedro\n",
        encoding="utf-8"
    )

    expected = pd.DataFrame({
        "id": [1, 2],
        "name": ["Ana", "Pedro"]
    })

    # Act
    result = load_csv(file_path)

    # Assert
    pd.testing.assert_frame_equal(result, expected)


def test_load_csv_accepts_string_path(tmp_path: Path):
    """
    Verify that load_csv accepts a file path provided as a string.

    Checks that passing a string instead of a Path object
    successfully returns a DataFrame.
    """
    # Arrange
    file_path = tmp_path / "test.csv"
    file_path.write_text("id\n1\n", encoding="utf-8")

    # Act
    result = load_csv(str(file_path))

    # Assert
    assert isinstance(result, pd.DataFrame)


def test_load_csv_raises_file_not_found(tmp_path: Path):
    """
    Verify that load_csv raises FileNotFoundError for a missing file.

    Attempts to load a file that does not exist and checks that
    the expected exception is raised.
    """
    # Arrange
    file_path = tmp_path / "missing.csv"

    # Act & Assert
    with pytest.raises(FileNotFoundError, match="File not found"):
        load_csv(file_path)


def test_load_csv_raises_error_for_directory(tmp_path: Path):
    """
    Verify that load_csv raises FileNotFoundError when given a directory.

    Attempts to load a directory instead of a CSV file and checks
    that the expected exception is raised.
    """
    # Arrange
    directory = tmp_path / "folder"
    directory.mkdir()

    # Act & Assert
    with pytest.raises(FileNotFoundError):
        load_csv(directory)


def test_load_csv_raises_error_for_zero_byte_file(tmp_path: Path):
    """
    Verify that load_csv raises ValueError for a zero-byte file.

    Creates an empty file and checks that the expected exception
    is raised before attempting to parse its contents.
    """
    # Arrange
    file_path = tmp_path / "empty.csv"
    file_path.touch()

    # Act & Assert
    with pytest.raises(ValueError, match="File is empty"):
        load_csv(file_path)


def test_load_csv_raises_error_for_header_only_file(tmp_path: Path):
    """
    Verify that load_csv raises ValueError when a CSV has no records.

    Creates a CSV file containing only column headers and checks
    that the expected exception is raised.
    """
    # Arrange
    file_path = tmp_path / "no_records.csv"
    file_path.write_text("id,name\n", encoding="utf-8")

    # Act & Assert
    with pytest.raises(ValueError, match="CSV contains no records"):
        load_csv(file_path)


def test_load_csv_raises_error_for_malformed_csv(tmp_path: Path):
    """
    Verify that load_csv raises ValueError for a malformed CSV file.

    Creates a CSV file with inconsistent numbers of fields and
    checks that the parsing error is converted into ValueError.
    """
    # Arrange
    file_path = tmp_path / "malformed.csv"
    file_path.write_text(
        "id,name\n1,Ana\n2,Pedro,Extra\n",
        encoding="utf-8"
    )

    # Act & Assert
    with pytest.raises(ValueError, match="Could not read"):
        load_csv(file_path)


def test_load_csv_raises_error_for_invalid_encoding(tmp_path: Path):
    """
    Verify that load_csv raises ValueError for an invalid file encoding.

    Creates a file containing invalid UTF-8 bytes and checks that
    the decoding error is converted into ValueError.
    """
    # Arrange
    file_path = tmp_path / "invalid.csv"
    file_path.write_bytes(b"\xff")

    # Act & Assert
    with pytest.raises(ValueError, match="Could not read"):
        load_csv(file_path)

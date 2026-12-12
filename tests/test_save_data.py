# tests/test_save_data.py

import pandas as pd
import pytest

from src.data.save_data import save_clean_raw_data


def test_save_clean_raw_data_creates_csv_files(tmp_path):
    # Arrange
    data = {
        "phone": pd.DataFrame({
            "customer_id": ["001", "002"],
            "multiple_lines": ["yes", "no"]
        }),
        "internet": pd.DataFrame({
            "customer_id": ["001", "002"],
            "internet_service": ["fiber", "dsl"]
        })
    }

    output_dir = tmp_path / "interim"

    # Act
    save_clean_raw_data(data, output_dir)

    # Assert
    assert (output_dir / "phone.csv").is_file()
    assert (output_dir / "internet.csv").is_file()

    saved_df = pd.read_csv(output_dir / "phone.csv")

    pd.testing.assert_frame_equal(
        saved_df,
        data["phone"]
    )


def test_save_clean_raw_data_raises_error_for_empty_data(tmp_path):
    with pytest.raises(ValueError):
        save_clean_raw_data({}, tmp_path)


def test_save_clean_raw_data_raises_error_for_empty_dataframe(tmp_path):
    data = {"phone": pd.DataFrame()}

    with pytest.raises(ValueError):
        save_clean_raw_data(data, tmp_path)


def test_save_clean_raw_data_creates_output_directory(tmp_path):
    data = {
        "phone": pd.DataFrame({"customer_id": ["001"]})
    }
    output_dir = tmp_path / "new_directory"
    save_clean_raw_data(data, output_dir)
    assert output_dir.is_dir()

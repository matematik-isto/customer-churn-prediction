# tests/test_load_data.py

# run from root folder with the command: pytest tests/test_load_data.py -v
from pathlib import Path
import pandas as pd  # type: ignore[import-untyped]

from src.data.load_data import load_data

"""def test_load_data():
    data_folder = 'data/raw'

    result = load_data(data_folder)

#,,,,,,,
    assert len(result) >= 4
    if 'customer_id' in result["internet"].columns:
        assert result["internet"]["customer_id"].is_unique  """




def test_load_data_returns_expected_dictionary(tmp_path, monkeypatch):

    # Arrange
    expected_files = {
        "internet": "internet.csv",
        "phone": "phone.csv",
        "personal": "personal.csv",
        "contract": "contract.csv",
    }

    def mock_load_csv(file_path):
        return pd.DataFrame({"source": [Path(file_path).stem]})

    monkeypatch.setattr(
        "src.data.load_data.load_csv",
        mock_load_csv
    )

    # Act
    result = load_data(tmp_path)

    # Assert
    assert isinstance(result, dict)
    assert set(result.keys()) == set(expected_files.keys())

    for name, filename in expected_files.items():
        assert isinstance(result[name], pd.DataFrame)
        assert result[name]["source"].iloc[0] == Path(filename).stem

def test_load_data_calls_load_csv_four_times(tmp_path, monkeypatch):

    # Arrange
    calls = []

    def mock_load_csv(file_path):
        calls.append(Path(file_path))
        return pd.DataFrame()

    monkeypatch.setattr(
        "src.data.load_data.load_csv",
        mock_load_csv
    )

    # Act
    load_data(tmp_path)

    # Assert
    expected_paths = [
        tmp_path / "internet.csv",
        tmp_path / "phone.csv",
        tmp_path / "personal.csv",
        tmp_path / "contract.csv",
    ]

    assert calls == expected_paths
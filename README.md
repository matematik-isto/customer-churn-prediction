# Customer Churn Prediction

A machine learning project focused on predicting customer churn using customer information, services, and contract data.

## Project Overview

Customer churn refers to customers discontinuing their relationship with a company. The goal of this project is to develop a machine learning model capable of identifying customers who are more likely to churn.

This project follows a modular and reproducible data science workflow, from data ingestion and validation to preprocessing and model development.

## Project Status

**Current version:** `v0.4.0`

**Status:** Data integration implemented.

### Version 0.4.0 - Features

- Data integration of the cleaned files.
- Unit tests for data integration.
- Updated validation rules.
- Saved integrated data.

### Version 0.3.0 - Features

- Data validation of the raw files.
- Unit tests for data validation.

### Version 0.2.0 - Features

- Raw data cleaning. 
- Unit tests for data cleaning.
- Save clean data.

### Version 0.1.0 – Features

- Project structure and initial configuration.
- Data ingestion from multiple CSV sources.
- Unit tests for data ingestion.

## Project Structure

```text
customer-churn-prediction/
│
├── docs/
│   └── data_dictionary.md
│
├── data/
│   ├── raw/
|   |   ├── contract.csv
|   |   ├── internet.csv
|   |   ├── personal.csv
│   |   └── phone.csv
│   ├── interim/
|   |   ├── contract_clean.csv
|   |   ├── internet_clean.csv
|   |   ├── personal_clean.csv
│   |   └── phone_clean.csv
│   └── procesed/
|       └── integrated_data.csv
│
├── src/
│   └── data/
│       ├── load_data.py
|       ├── validation_rules.py
|       ├── clean_data.py
|       ├── save_data.py
|       ├── text_utils.py
|       ├── integrate_data.py
|       └── validate_data.py
|
├── tests/
│   ├── test_load_csv.py
│   ├── test_load_data.py
│   ├── test_clean_data.py
│   ├── test_save_data.py
│   ├── test_validate_all_data.py
│   ├── test_validate_datasets.py
│   ├── test_validate_general.py
│   └── test_integrate_data.py
│
├── .gitignore
├── requirements.txt
├── LICENSE
├── README.md
└── run_pipeline.py
```

## Data Sources

The project uses four CSV files containing different aspects of customer information:

- **Personal:** Customer demographic information.
- **Contract:** Customer contract details.
- **Phone:** Phone service information.
- **Internet:** Internet service information.

The datasets are integrated during the preprocessing stage.

> Note: Raw datasets ARE included in this repository. They are a variation based on the IBM Telco classic project.

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd customer-churn-prediction
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running Tests

Run the unit tests using pytest:

```bash
pytest
```

## Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- Pytest
- Git

## Future Development

Planned improvements for upcoming versions:
- Validate data types and ranges for numerical and date columns.
- Exploratory Data Analysis (EDA).
- Feature engineering.
- Model training and evaluation.
- Hyperparameter optimization.
- Experiment tracking with MLflow.
- Model interpretation and feature importance.

## Author

**Ramón Correa**

Data Analyst/ Data Scientist

[GitHub](https://github.com/matematik-isto)

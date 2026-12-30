# validation_rules.py

from collections.abc import Sequence

# General rules
CUSTOMER_ID_COLUMN = "customer_id"

# Contract data rules
CONTRACT_REQUIRED_COLUMNS: Sequence[str] = [
    "customer_id",
    "begin_date",
    "end_date",
    "type",
    "paperless_billing",
    "payment_method",
    "monthly_charges",
    "total_charges"
]

CONTRACT_NOT_NULL_COLUMNS: Sequence[str] = [
    "customer_id",
    "begin_date",
    "type",
    "monthly_charges"
]

CONTRACT_ALLOWED_VALUES: dict[str, Sequence[str | int]] = {
    "type": [
        "month_to_month",
        "one_year",
        "two_year"
    ],
    "paperless_billing": [
        "yes",
        "no"
    ],
    "payment_method": [
        "electronic_check",
        "mailed_check",
        "bank_transfer_automatic",
        "credit_card_automatic"
    ]
}

CONTRACT_TEXT_COLUMNS: Sequence[str] = [
    "type",
    "paperless_billing",
    "payment_method"
]

CONTRACT_NUMERIC_COLUMNS: Sequence[str] = [
    "monthly_charges",
    "total_charges"
]

CONTRACT_DATE_COLUMNS: Sequence[str] = [
    "begin_date",
    "end_date"
]

# Personal data rules
PERSONAL_REQUIRED_COLUMNS: Sequence[str] = [
    "customer_id",
    "gender",
    "senior_citizen",
    "partner",
    "dependents"
]

PERSONAL_NOT_NULL_COLUMNS: Sequence[str] = [
    "customer_id",
    "gender",
    "senior_citizen",
    "partner",
    "dependents"
]

PERSONAL_ALLOWED_VALUES: dict[str, Sequence[str | int]] = {
    "gender": ["male", "female"],
    "senior_citizen": [0, 1],
    "partner": ["yes", "no"],
    "dependents": ["yes", "no"]
}

PERSONAL_TEXT_COLUMNS: Sequence[str] = [
    "gender",
    "partner",
    "dependents"
]

PERSONAL_NUMERIC_COLUMNS: Sequence[str] = [
    "senior_citizen"
]

PERSONAL_DATE_COLUMNS: Sequence[str] = [
]


# Internet data rules
INTERNET_REQUIRED_COLUMNS: Sequence[str] = [
    "customer_id",
    "internet_service",
    "online_security",
    "online_backup",
    "device_protection",
    "tech_support",
    "streaming_tv",
    "streaming_movies"
]

INTERNET_NOT_NULL_COLUMNS: Sequence[str] = [
    "customer_id",
    "internet_service",
    "online_security",
    "online_backup",
    "device_protection",
    "tech_support",
    "streaming_tv",
    "streaming_movies"
]

INTERNET_ALLOWED_VALUES: dict[str, Sequence[str | int]] = {
    "internet_service": ["dsl", "fiber_optic"],
    "online_security": ["yes", "no"],
    "online_backup": ["yes", "no"],
    "device_protection": ["yes", "no"],
    "tech_support": ["yes", "no"],
    "streaming_tv": ["yes", "no"],
    "streaming_movies": ["yes", "no"]

}

INTERNET_TEXT_COLUMNS: Sequence[str] = [
    "customer_id",
    "internet_service",
    "online_security",
    "online_backup",
    "device_protection",
    "tech_support",
    "streaming_tv",
    "streaming_movies"
]

INTERNET_NUMERIC_COLUMNS: Sequence[str] = [
]

INTERNET_DATE_COLUMNS: Sequence[str] = [
]


# Phone data rules
PHONE_REQUIRED_COLUMNS: Sequence[str] = [
    "customer_id",
    "multiple_lines"
]

PHONE_NOT_NULL_COLUMNS: Sequence[str] = [
    "customer_id",
    "multiple_lines"
]
PHONE_ALLOWED_VALUES: dict[str, Sequence[str | int]] = {
    "multiple_lines": ["yes", "no"]
}

PHONE_TEXT_COLUMNS: Sequence[str] = [
    "multiple_lines"
]

PHONE_NUMERIC_COLUMNS: Sequence[str] = [
]

PHONE_DATE_COLUMNS: Sequence[str] = [
]


# Validation rules for integrated data into one dataframe
FULL_DATA_REQUIRED_COLUMNS: Sequence[str] = [
    "customer_id",
    "begin_date",
    "end_date",
    "type",
    "paperless_billing",
    "payment_method",
    "monthly_charges",
    "total_charges",
    "gender",
    "senior_citizen",
    "partner",
    "dependents",
    "internet_service",
    "online_security",
    "online_backup",
    "device_protection",
    "tech_support",
    "streaming_tv",
    "streaming_movies",
    "multiple_lines"
]

FULL_DATA_NOT_NULL_COLUMNS: Sequence[str] = [
    "customer_id",
    "begin_date",
    "type",
    "monthly_charges",
    "gender",
    "senior_citizen",
    "partner",
    "dependents",
    "internet_service",
    "online_security",
    "online_backup",
    "device_protection",
    "tech_support",
    "streaming_tv",
    "streaming_movies",
    "multiple_lines",
]

FULL_DATA_ALLOWED_VALUES: dict[str, Sequence[str | int]] = {
    "type": [
        "month_to_month",
        "one_year",
        "two_year"
    ],
    "paperless_billing": [
        "yes",
        "no"
    ],
    "payment_method": [
        "electronic_check",
        "mailed_check",
        "bank_transfer_automatic",
        "credit_card_automatic"
    ],
    "gender": [
        "male", 
        "female",
    ],
    "senior_citizen": [
        0,
        1
    ],
    "partner": [
        "yes",
        "no",
    ],
    "dependents": [
        "yes",
        "no",
    ],
    "internet_service": [
        "dsl", 
        "fiber_optic",
        "no_internet_service",
    ],
    "online_security": [
        "yes", 
        "no",
        "no_internet_service",
    ],
    "online_backup": [
        "yes", 
        "no",
        "no_internet_service",
    ],
    "device_protection": [
        "yes", 
        "no",
        "no_internet_service",
    ],
    "tech_support": [
        "yes", 
        "no",
        "no_internet_service",
    ],
    "streaming_tv": [
        "yes", 
        "no",
        "no_internet_service",
    ],
    "streaming_movies": [
        "yes", 
        "no",
        "no_internet_service",
    ],
    "multiple_lines": [
        "yes",
        "no",
        "no_phone_service",
    ]
}

FULL_DATA_TEXT_COLUMNS: Sequence[str] = [
    "customer_id",
    "type",
    "paperless_billing",
    "payment_method",
    "gender",
    "partner",
    "dependents",
    "internet_service",
    "online_security",
    "online_backup",
    "device_protection",
    "tech_support",
    "streaming_tv",
    "streaming_movies",
    "multiple_lines"
]

FULL_DATA_NUMERIC_COLUMNS: Sequence[str] = [
    "monthly_charges",
    "total_charges",
    "senior_citizen",
]

FULL_DATA_DATE_COLUMNS: Sequence[str] = [
    "begin_date",
    "end_date",
]


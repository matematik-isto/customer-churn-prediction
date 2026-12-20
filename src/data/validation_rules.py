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

CONTRACT_ALLOWED_VALUES: dict[str, Sequence[str | int]] = {
    "type": [
        "month-to-month",
        "one year",
        "two year"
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

CONTRACT_NOT_NULL_COLUMNS: Sequence[str] = [
    "customer_id",
    "begin_date",
    "type",
    "monthly_charges",
    "total_charges"
]

# Personal data rules
PERSONAL_REQUIRED_COLUMNS: Sequence[str] = [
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

PERSONAL_NOT_NULL_COLUMNS: Sequence[str] = [
    "customer_id",
    "gender",
    "senior_citizen",
    "partner",
    "dependents"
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

INTERNET_NOT_NULL_COLUMNS: Sequence[str] = [
    "customer_id"
    "internet_service",
    "online_security",
    "online_backup",
    "device_protection",
    "tech_support",
    "streaming_tv",
    "streaming_movies"

]


# Phone data rules
PHONE_REQUIRED_COLUMNS: Sequence[str] = [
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

PHONE_NOT_NULL_COLUMNS: Sequence[str] = [
    "customer_id",
    "multiple_lines"
]

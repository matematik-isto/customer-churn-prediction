# validation_rules.py

# General rules
CUSTOMER_ID_COLUMN = "customer_id"

# Contract data rules
CONTRACT_REQUIRED_COLUMNS = [
    "customer_id",
    "begin_date",
    "end_date",
    "type",
    "paperless_billing",
    "payment_method",
    "monthly_charges",
    "total_charges"
]

CONTRACT_ALLOWED_VALUES = {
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


CONTRACT_TEXT_COLUMNS = [
    "type",
    "paperless_billing",
    "payment_method"
]

CONTRACT_NUMERIC_COLUMNS = [
    "monthly_charges",
    "total_charges"
]

CONTRACT_DATE_COLUMNS = [
    "begin_date",
    "end_date"
]


# Personal data rules
PERSONAL_REQUIRED_COLUMNS = [
    "customer_id",
    "gender",
    "senior_citizen",
    "partner",
    "dependents"
]

PERSONAL_ALLOWED_VALUES = {
    "gender": ["male", "female"],
    "senior_citizen": [0, 1],
    "partner": ["yes", "no"],
    "dependents": ["yes", "no"]
}

PERSONAL_TEXT_COLUMNS = [
    "gender",
    "partner",
    "dependents"
]

PERSONAL_NUMERIC_COLUMNS = [
    "senior_citizen"
]

PERSONAL_DATE_COLUMNS: list = []


# Internet data rules
INTERNET_REQUIRED_COLUMNS = [
    "customer_id",
    "internet_service",
    "online_security",
    "online_backup",
    "device_protection",
    "tech_support",
    "streaming_tv",
    "streaming_movies"
]

INTERNET_ALLOWED_VALUES = {
    "internet_service": ["dsl", "fiber_optic"],
    "online_security": ["yes", "no"],
    "online_backup": ["yes", "no"],
    "device_protection": ["yes", "no"],
    "tech_support": ["yes", "no"],
    "streaming_tv": ["yes", "no"],
    "streaming_movies": ["yes", "no"]

}

INTERNET_TEXT_COLUMNS = [
    "internet_service",
    "online_security",
    "online_backup",
    "device_protection",
    "tech_support",
    "streaming_tv",
    "streaming_movies"
]

INTERNET_NUMERIC_COLUMNS: list = []

INTERNET_DATE_COLUMNS: list = []

# Phone data rules
PHONE_REQUIRED_COLUMNS = [
    "customer_id",
    "multiple_lines"
]

PHONE_ALLOWED_VALUES = {
    "multiple_lines": ["yes", "no"]
}

PHONE_TEXT_COLUMNS = [
    "multiple_lines"
]

PHONE_NUMERIC_COLUMNS: list = []

PHONE_DATE_COLUMNS: list = []
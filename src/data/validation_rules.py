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
    "monhtly_charges",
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


# Phone data rules
PHONE_REQUIRED_COLUMNS = [
    "customer_id",
    "multiple_lines"
]

PHONE_ALLOWED_VALUES = {
    "multiple_lines": ["yes", "no"]
}

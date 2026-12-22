# Data Dictionary – Customer Churn Prediction

**Project:** Customer Churn Prediction  
**Dictionary Version:** 1.0.1  
**Last updated:** 2026-12-21

## 1. Purpose

This document defines the structure, meaning, expected data types, accepted values, missing value policies, and cleaning rules for the four source datasets used in the customer churn prediction project.

It serves as the reference for data ingestion, validation, cleaning, and integration.

## 2. General Data Conventions

| Attribute | Standard |
|---|---|
| File format | CSV |
| Encoding | UTF-8 |
| File column names | non case sensitive |
| Customer identifier | customer_id |
| Missing values | Preserved or handled according to column-specific rules |
| Categorical values | Standardized to lowercase where applicable |
| Date format | YYYY-MM-DD |
| Duplicate customer IDs | Not allowed within individual source files |
| Unknown categorical values | Must be reported as validation errors. |

## 3. Source Datasets

### 3.1 contract.csv

Contains customer contract information.

| Column | Expected type | Description | Accepted values / Constraints | Missing values | Cleaning rules |
|---|---|---|---|---|---|
| customer_id | String | Unique customer identifier | Non-empty, unique | Not allowed | Remove surrounding whitespace |
| begin_date | Date | Customer subscription start date | Valid date | Not allowed | Convert to datetime |
| end_date | Date | Customer subscription end date | Valid date or no | Allowed | Convert valid dates; preserve empty values |
| type | String | Type of customer contract | Defined contract categories | Not allowed | Standardize categories |
| paperless_billing | String | Paperless billing option | yes, no | Allowed | Standardize categories, Convert to string: 1 to 'yes', 0 to 'no' |
| payment_method | String | Payment method option | Defined categories | Allowed | Standardize categories |
| monthly_charges | Float | Monthly customer charges | Non-negative | Not allowed | Convert to numeric |
| total_charges | Float | Total customer charges | Non-negative | Allowed | Convert to numeric |

**Special rules:**
- A 'no' value at `end_date` represents an active contract.
- An empty value at `end_date` represents an active contract.
- Other invalid non-empty date values must be reported and must not be silently converted to missing values.
- `begin_date` must not be later than `end_date` when an end date exists.
- An empty value at `total_charges` when `begin_date` has the maximum value represents a noew contract with no registered charges. Replace with zero.

### 3.2 personal.csv

Contains customer demographic information.

| Column | Expected type | Description | Accepted values / Constraints | Missing values | Cleaning rules |
|---|---|---|---|---|---|
| customer_id | String | Unique customer identifier | Non-empty, unique | Not allowed | Remove surrounding whitespace |
| gender | String | Customer gender | male, female | Not allowed | Strip whitespace and convert to lowercase |
| senior_citizen | Integer | Indicates whether the customer is a senior citizen | 0, 1 | Not allowed | Convert to integer: 'yes' to 1, 'no' to 0 |
| partner | String | Indicates whether the customer has a partner | yes, no | Not allowed | Standardize capitalization, Convert to string: 1 to 'yes', 0 to 'no' |
| dependents | String | Indicates whether the customer has dependents | yes, no | Not allowed | Standardize capitalization, Convert to string: 1 to 'yes', 0 to 'no' |

**Special rules:**

- None

### 3.3 internet.csv

Contains information about customer internet services.

| Column | Expected type | Description | Accepted values / Constraints | Missing values | Cleaning rules |
|---|---|---|---|---|---|
| customer_id | String | Unique customer identifier | Non-empty, unique | Not allowed | Remove surrounding whitespace |
| internet_service | String | Internet service type | dsl, fiber_optic | Depends on source | Standardize categories |
| online_security | String | Online security service | yes, no | Not allowed | Standardize categories, Convert to string: 1 to 'yes', 0 to 'no' |
| online_backup | String | Online backup service | yes, no | Not allowed | Standardize categories, Convert to string: 1 to 'yes', 0 to 'no' |
| device_protection | String | Device protection service | yes, no | Not allowed | Standardize categories, Convert to string: 1 to 'yes', 0 to 'no' |
| tech_support | String | Technical support service | yes, no | Not allowed | Standardize categories, Convert to string: 1 to 'yes', 0 to 'no' |
| streaming_tv | String | Streaming TV service | yes, no | Not allowed | Standardize categories, Convert to string: 1 to 'yes', 0 to 'no' |
| streaming_movies | String | Streaming movies service | yes, no | Not allowed | Standardize categories, Convert to string: 1 to 'yes', 0 to 'no' |

**Special rules:**
- Category normalization must not change the meaning of the original values.

### 3.4 phone.csv

Contains information about customer phone services.

| Column | Expected type | Description | Accepted values / Constraints | Missing values | Cleaning rules |
|---|---|---|---|---|---|
| customer_id | String | Unique customer identifier | Non-empty, unique | Not allowed | Remove surrounding whitespace |
| multiple_lines | String | Indicates whether the customer has multiple phone lines | yes, no | Not allowed | Standardize categories, Convert to string: 1 to 'yes', 0 to 'no' |

**Special rules:**
- None.

## 4. Customer Identifier Rules

The `customer_id` column is the primary identifier used to integrate the four datasets.

Rules:
- Must be present in every source dataset.
- Must not contain null or empty values.
- Must be unique within each source dataset.
- Must use a consistent format across all datasets.
- Must not be converted to a numeric type because it is an identifier, not a measurement.

## 5. Data Cleaning Principles

The following principles apply to all source datasets:

1. Original raw files must never be modified.
2. Normalization must follow documented rules.
3. Unknown categorical values must not be automatically replaced with valid categories.
4. Missing values must be handled according to column-specific policies.
5. Invalid dates and numeric values must be reported.
6. Every cleaning transformation must be reproducible.
7. Cleaning must preserve the original business meaning of the data.

## 6. Data Integration Rules

- `customer_id` is the key used to combine the four datasets.
- Each source must contain unique customer identifiers before integration.
- The integration process must check unmatched customer IDs.
- The expected relationship between sources is one-to-one by customer.
- The customer population and number of records must be checked after integration.
- The absence of a match for the 'telephone' and 'internet' files indicates that the customer does not have telephone and/or internet service. The missing values ​​resulting from this situation must be replaced with 'No telephone service' and 'No internet service', respectively. The fields that are affected are multiple_lines, internet_service, online_security. online_backup and device_protection 

## 7. Change History

| Version | Date | Description |
|---|---|---|
| 1.0.0 | 2026-12-04 | Initial data dictionary |
| 1.0.1 | 2026-12-16 | Set 'Missing values' for total_charges in contract.csv to 'Allowed'

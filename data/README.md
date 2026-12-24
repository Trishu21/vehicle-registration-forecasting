# Datasets

For our project, we are using two datasets to study
monthly vehicle registrations in Malaysia.

We chose the vehicle registration dataset because it
contains registration numbers for different vehicle
and fuel types. We also included CPI to see whether
changes in prices have any relationship with vehicle
registrations.

## Data Sources

| Dataset | Source | Latest Data Month | Rows |
|---|---|---|---:|
| Vehicle Registrations by Type and Fuel | JPJ | Nov 2026 | 10,945 |
| Consumer Price Index (CPI) | DOSM | Nov 2026 | 7,882 |

Download links:

- https://storage.data.gov.my/transportation/registrations_type_fuel.csv
- https://storage.dosm.gov.my/cpi/cpi_2d.csv

Reference dashboard:
https://data.gov.my/dashboard/vehicle-registrations

## Data Preparation and Verification

I used Google Colab to load and check both datasets
before combining them using the date column.

I also removed the overall vehicle and fuel categories
to avoid double counting the registration numbers.

Below are the results after combining both datasets.

| Description | Result |
|---|---:|
| Total rows | 7,010 |
| Total columns | 6 |
| Missing values | 0 |
| Duplicate keys | 0 |
| Number of months | 323 |
| Monthly totals matched | 323/323 |

The combined dataset covers January 2000 to November 2026.

The columns in the combined dataset are:

- date
- type
- fuel
- registrations
- cpi_overall
- cpi_transport

## What We Plan to Do

We will use regression to predict monthly vehicle
registration numbers. We also plan to use clustering
to find patterns among different vehicle and fuel types.

The target variable for our prediction is registrations.

## Downloading the Data

Once the download script is updated, run:

    python src/download.py

The raw datasets are not uploaded to GitHub.

## Notes

Some vehicle and fuel categories have missing months,
which we will check before training our models.

The dataset catalogue IDs, licences and CPI division
details still need to be confirmed.

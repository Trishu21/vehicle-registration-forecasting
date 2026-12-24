# Forecasting Monthly Vehicle Registrations in Malaysia

AAT6123 / ARA6123 Assignment (T2630)

## About the Project

Our project focuses on monthly vehicle registration
trends in Malaysia. We want to find out whether past
registration numbers and changes in consumer prices
can help us predict future vehicle registrations.

We also want to study the registration patterns of
different vehicle and fuel types.

## SDG

SDG 11 - Sustainable Cities and Communities
Target 11.6

By studying vehicle and fuel registration trends,
we hope to provide useful information for sustainable
transport planning.

## Members

- Sharvyenesh (242UA244CG)
  - Data engineering and unsupervised learning

- Trishulank Kalaiarasan (252UA253G4)
  - Supervised learning and evaluation

## Datasets

We are using two datasets:

- Vehicle Registrations by Type and Fuel (JPJ)
- Consumer Price Index (DOSM)

Both datasets were checked and combined using Google
Colab. The combined dataset contains 7,010 rows and
covers January 2000 to November 2026.

More details can be found in [data/README.md](data/README.md).

## Machine Learning

- Supervised learning: Regression to predict monthly
  vehicle registration numbers.
- Unsupervised learning: Clustering to study patterns
  among vehicle and fuel types.

## How to Run

Create a virtual environment:

    python -m venv .venv

Activate it on Windows:

    .venv\Scripts\activate

Install the required libraries:

    pip install -r requirements.txt

Download the datasets:

    python src/download.py

## Project Status

The initial dataset verification and integration
have been completed. Model development will begin
after the proposal is approved.

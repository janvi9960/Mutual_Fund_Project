# Bluestock Mutual Fund Analytics

## Project Overview

Bluestock Mutual Fund Analytics is a data analytics capstone project focused on mutual fund performance, investor behaviour, market trends, risk analysis, and fund recommendations.

The project uses Python-based ETL pipelines, SQLite, SQL analysis, exploratory data analysis, performance analytics, and Power BI dashboards to transform raw mutual fund datasets into actionable insights.

## Project Objectives

1. Build a reliable mutual fund data ingestion and ETL pipeline.
2. Clean and validate mutual fund datasets.
3. Perform exploratory data analysis.
4. Analyse fund performance and investment risk.
5. Analyse investor behaviour and SIP trends.
6. Build a fund recommendation engine.
7. Analyse sector concentration using HHI.
8. Create an interactive Power BI dashboard.

## Data Sources

The project contains 10 core datasets:

| Dataset | Description |
|---|---|
| `01_fund_master.csv` | Mutual fund scheme master information |
| `02_nav_history.csv` | Historical NAV observations |
| `03_aum_by_fund_house.csv` | AUM by fund house |
| `04_monthly_sip_inflows.csv` | Monthly SIP inflows |
| `05_category_inflows.csv` | Category-level inflows |
| `06_industry_folio_count.csv` | Industry and folio-count information |
| `07_scheme_performance.csv` | Fund return, risk and expense metrics |
| `08_investor_transactions.csv` | Investor transaction information |
| `09_portfolio_holdings.csv` | Portfolio and sector holdings |
| `10_benchmark_indices.csv` | Benchmark index data |

Live NAV information can also be retrieved through the MFAPI integration.

## Project Architecture

```text
Raw CSV Data
     |
     v
Data Ingestion
     |
     v
Data Validation
     |
     v
Data Cleaning
     |
     v
Processed CSV Files
     |
     v
SQLite Database
     |
     +-------------------+
     |                   |
     v                   v
EDA & Analytics     Recommendation Engine
     |
     v
Charts & Analysis
     |
     v
Power BI Dashboard
     |
     v
Final Report & Presentation

# Sales Analytics Project using Python, SQL and SQLite

## Project Overview

This project is an end-to-end sales data analytics project built using Python, Pandas, SQLite, SQL, and Matplotlib.

The project reads a retail sales dataset, cleans the data, stores it into an SQLite database, performs SQL-based analysis, generates CSV reports, and creates visual charts for business insights.

## Dataset

The dataset contains retail sales records with columns such as:

- Order ID
- Order Date
- Ship Date
- Customer Name
- Segment
- Region
- Category
- Sub-Category
- Product Name
- Sales
- Quantity
- Discount
- Profit

Total records used: **9,994 rows**

## Technologies Used

- Python
- Pandas
- SQLite
- SQL
- Matplotlib
- CSV

## Concepts Covered

- Data loading using Pandas
- Data cleaning
- Handling duplicate records
- Handling missing values
- Date conversion
- Numeric data conversion
- Feature creation using Year and Month columns
- SQLite database connection
- SQL queries for analysis
- Group By and aggregate functions
- CSV report generation
- Data visualization using bar charts and line charts

## Analysis Performed

The project performs the following analysis:

- Category-wise revenue
- Region-wise revenue
- Segment-wise revenue
- Top 10 products by revenue
- Category-wise profit
- Region-wise profit
- Monthly sales trend
- Top 10 states by revenue
- Top 10 sub-categories by revenue

## Project Workflow

```text
CSV Dataset
    ↓
Data Cleaning using Pandas
    ↓
Store Cleaned Data in SQLite Database
    ↓
Run SQL Queries for Analysis
    ↓
Generate CSV Reports
    ↓
Create Charts using Matplotlib

# Financial-Transactions-Analytics-Dashboard
Developed a Power BI dashboard analyzing 50,000+ financial transactions, creating KPIs for failures, payment types, cross-border flows, and processing time. Applied SQL joins and window functions to identify trends and anomalies, and built drill-down visualizations for region-wise and bank-wise insights.

# Financial Transactions Analytics Dashboard

## Project Overview
This project simulates an end-to-end Business Intelligence solution analyzing over **50,000 financial transactions**. We utilize advanced **SQL** techniques for anomaly detection and **Power BI** for dynamic visualization. The goal is to monitor payment trends, failure rates, and risk exposure across different banks and regions.

## Tech Stack
-Database: SQL (for analysis logic and trend detection)
-Visualization:Microsoft Power BI
-Data Generation: Python (Pandas)

## Key Features
-Fraud/Anomaly Detection: Uses SQL Window Functions to flag high-risk transactions.
-Operational KPIs: Tracks Failure Rate %, Average Processing Time, and Cross-Border Volume.
-Interactive Drill-Downs: Visuals allow filtering by region, bank, and payment type for deep dive analysis.

## Easy Setup & Run Instructions

Follow these simple steps to recreate the entire project locally:

### Step 1: Get the Data (Using Python)
1.  PrerequisitesEnsure you have Python installed and the Pandas library (`pip install pandas`).
2.  Generate File: Save the Python code (from my earlier response) as `generate_data.py`.
3.  Run Script: Open your terminal/command prompt, navigate to the folder, and run:
    ```bash
    python generate_data.py
    ```
4.  Result: This creates a file named `financial_transactions.csv` with 50,000 rows.

### Step 2: SQL Analysis (The Logic)
1.  The project's analytical power comes from complex SQL queries.
2.  Review the `analysis.sql` file (from my earlier response) to understand how Window Functions calculate moving averages to detect anomalies and how Joins enrich the data.
3.  *Note: You do not need to run this SQL in a database yet, as we are loading the CSV directly into Power BI.*

### Step 3: Build the Power BI Dashboard
1.  Open Power BI Desktop. (It's a free application from Microsoft).
2.  Import Data: Click Get Data" -> "Text/CSV" -> and select the `financial_transactions.csv` file you created in Step 1.
3.  Create Measures (DAX): Implement the following key measures (as provided in the earlier response) to calculate KPIs:
    -`Failed Rate %`
    -`Avg Processing Time`
    - `Cross Border Volume`
4.  Build Visuals: Drag the data fields onto the canvas to create the dashboard layout:
    - Use Card visuals for the KPIs.
    -Use a Matrix visual to show bank-wise performance (using the drill-down feature).
    - Use a Map visual to display regional cross-border volumes.


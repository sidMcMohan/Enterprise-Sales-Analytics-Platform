# Enterprise Sales Analytics Platform

## Overview
This project serves as a conceptual implementation of an scalable sales analytics system on Azure. It demonstrates:
- **Data Engineering**: Ingesting raw CSV data and transforming it into a Star Schema (Fact/Dimension) using Pandas.
- **Backend APIs**: Serving aggregated analytics via FastAPI.
- **Data Warehousing**: Storing processed data in a SQL database (SQLite for demo, Azure SQL in prod).

## Architecture (Azure Conceptual)
In a real-world Azure Enterprise scenario, this system would map as follows:

1.  **Ingestion**: Raw files arrive in **Azure Blob Storage**.
2.  **Processing**: **Azure Databricks** or **Azure Functions** (triggered by Blob events) run the Pandas/PySpark ETL logic.
3.  **Storage**: Processed data is loaded into **Azure SQL Database** or **Azure Synapse Analytics**.
4.  **Backend**: **FastAPI** hosted on **Azure App Service** or **Azure Functions** (Serverless).
5.  **Visualization**: **Power BI** connects directly to Azure SQL.

## Project Structure
```
/backend
    /routers/analytics.py  # API endpoints for KPIs
    main.py               # FastAPI entry point
    database.py           # Database connection logic
/data
    sales_data.csv        # Raw input data
    etl.py                # ETL script (extract, transform, load)
    generate_data.py      # Script to generate realistic mock data
sales.db                  # Generated SQLite data warehouse
```

## How to Run

### 1. Setup
Install dependencies:
```bash
pip install -r requirements.txt
```

### 2. Generate Data & Run ETL
Generate 1000 rows of mock sales data and process it into the database:
```bash
py data/generate_data.py
py data/etl.py
```
*Note: This creates `sales.db` in the project root.*

### 3. Start Backend
Run the FastAPI server:
```bash
py backend/main.py
```
Access the API Documentation at: http://localhost:8000/docs

## API Endpoints
- **GET /analytics/summary**: Total Revenue and Order Count.
- **GET /analytics/trends?frequency=daily**: Revenue trend over time.
- **GET /analytics/top-products**: Top 5 performing products.

## Power BI Integration Guide
To connect Power BI to this system:

1.  Open Power BI Desktop.
2.  Select **Get Data** -> **More** -> **ODBC**.
3.  Select "SQLite3 Datasource" (requires ODBC driver) OR for a quick test, use the Python script data connector:
    ```python
    import sqlite3
    import pandas as pd
    conn = sqlite3.connect("C:/path/to/project/sales.db")
    df = pd.read_sql_query("SELECT * FROM fact_sales", conn)
    ```
4.  Import `fact_sales`, `dim_product`, and `dim_date`.
5.  Set up relationships in the **Model View** (Star Schema):
    - `fact_sales.product_id` -> `dim_product.product_id`
    - `fact_sales.date_id` -> `dim_date.date_id`
6.  Create visuals:
    - Card: Total Revenue
    - Line Chart: Revenue by Date
    - Bar Chart: Revenue by Product

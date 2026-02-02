import pandas as pd
import sqlite3
import os

# Paths
DATA_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_FILE = os.path.join(DATA_DIR, "sales_data.csv")
DB_FILE = os.path.join(DATA_DIR, "..", "sales.db")

def run_etl():
    print("Starting ETL Process...")
    
    # 1. Load Data
    if not os.path.exists(INPUT_FILE):
        print(f"Error: {INPUT_FILE} not found. Run generate_data.py first.")
        return

    df = pd.read_csv(INPUT_FILE)
    print(f"Loaded {len(df)} rows from {INPUT_FILE}")

    # 2. Transform Data (Star Schema)
    
    # --- Dimension: Date ---
    # Ensure date is datetime
    df['date'] = pd.to_datetime(df['date'])
    
    dim_date = df[['date']].drop_duplicates().sort_values('date').reset_index(drop=True)
    dim_date['date_id'] = dim_date['date'].dt.strftime('%Y%m%d').astype(int)
    dim_date['year'] = dim_date['date'].dt.year
    dim_date['month'] = dim_date['date'].dt.month
    dim_date['day'] = dim_date['date'].dt.day
    dim_date['quarter'] = dim_date['date'].dt.quarter
    dim_date['date_str'] = dim_date['date'].dt.strftime('%Y-%m-%d') # Store as string for easy SQLite querying
    
    # --- Dimension: Product ---
    dim_product = df[['product_name', 'category', 'unit_price']].drop_duplicates().reset_index(drop=True)
    dim_product['product_id'] = dim_product.index + 1
    
    # --- Fact: Sales ---
    # Join with dimensions to get IDs
    # For date, we can validly join on 'date'
    # For product, we join on name/category/price to assume uniqueness for this simple dataset
    
    fact_sales = df.merge(dim_product, on=['product_name', 'category', 'unit_price'], how='left')
    fact_sales['date_id'] = fact_sales['date'].dt.strftime('%Y%m%d').astype(int)
    
    # Select columns for Fact Table
    fact_sales = fact_sales[['order_id', 'product_id', 'date_id', 'quantity', 'total_revenue', 'region']]
    
    # 3. Load to Database (SQLite)
    print(f"Saving to SQLite database: {DB_FILE}")
    conn = sqlite3.connect(DB_FILE)
    
    # Save tables
    dim_date.to_sql('dim_date', conn, if_exists='replace', index=False)
    dim_product.to_sql('dim_product', conn, if_exists='replace', index=False)
    fact_sales.to_sql('fact_sales', conn, if_exists='replace', index=False)
    
    # Indexing for performance
    cursor = conn.cursor()
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_fact_date ON fact_sales(date_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_fact_product ON fact_sales(product_id)")
    conn.commit()
    
    conn.close()
    print("ETL Completed Successfully!")

if __name__ == "__main__":
    run_etl()

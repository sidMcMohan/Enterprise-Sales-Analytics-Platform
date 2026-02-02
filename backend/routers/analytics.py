from fastapi import APIRouter, HTTPException, Query
from backend.database import get_db_connection
from typing import List, Dict, Optional

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)

@router.get("/summary")
def get_summary():
    """Returns total revenue and total orders."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database connection failed")
    
    try:
        cursor = conn.cursor()
        query = "SELECT SUM(total_revenue) as total_revenue, COUNT(order_id) as total_orders FROM fact_sales"
        row = cursor.execute(query).fetchone()
        
        return {
            "total_revenue": row["total_revenue"] if row["total_revenue"] else 0,
            "total_orders": row["total_orders"] if row["total_orders"] else 0
        }
    finally:
        conn.close()

@router.get("/trends")
def get_trends(frequency: str = Query("daily", enum=["daily", "monthly"])):
    """
    Returns revenue trends over time.
    Supports frequency: 'daily' or 'monthly'.
    """
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database connection failed")
    
    try:
        cursor = conn.cursor()
        
        if frequency == "daily":
            # Join with dim_date to get the date string
            query = """
                SELECT d.date_str as date, SUM(f.total_revenue) as revenue
                FROM fact_sales f
                JOIN dim_date d ON f.date_id = d.date_id
                GROUP BY d.date_str
                ORDER BY d.date_str
            """
        elif frequency == "monthly":
             query = """
                SELECT printf('%04d-%02d', d.year, d.month) as date, SUM(f.total_revenue) as revenue
                FROM fact_sales f
                JOIN dim_date d ON f.date_id = d.date_id
                GROUP BY d.year, d.month
                ORDER BY d.year, d.month
            """
            
        rows = cursor.execute(query).fetchall()
        return [{"date": row["date"], "revenue": row["revenue"]} for row in rows]
    finally:
        conn.close()

@router.get("/top-products")
def get_top_products(limit: int = 5):
    """Returns top N products by revenue."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database connection failed")
    
    try:
        cursor = conn.cursor()
        query = """
            SELECT p.product_name, SUM(f.total_revenue) as revenue
            FROM fact_sales f
            JOIN dim_product p ON f.product_id = p.product_id
            GROUP BY p.product_name
            ORDER BY revenue DESC
            LIMIT ?
        """
        rows = cursor.execute(query, (limit,)).fetchall()
        return [{"product": row["product_name"], "revenue": row["revenue"]} for row in rows]
    finally:
        conn.close()

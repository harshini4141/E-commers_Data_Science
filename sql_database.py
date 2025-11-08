"""
SQL Database Setup for E-commerce Customer Segmentation
Creates SQLite database and performs various analytical queries
"""

import sqlite3
import pandas as pd
import os

def create_database(db_name='sql/ecommerce.db'):
    """Create SQLite database from CSV files"""
    
    # Create sql directory if it doesn't exist
    os.makedirs('sql', exist_ok=True)
    
    # Load CSV data
    transactions_df = pd.read_csv('data/transactions.csv')
    customers_df = pd.read_csv('data/customers.csv')
    
    # Convert date columns to proper format
    transactions_df['transaction_date'] = pd.to_datetime(transactions_df['transaction_date'])
    customers_df['registration_date'] = pd.to_datetime(customers_df['registration_date'])
    
    # Create database connection
    conn = sqlite3.connect(db_name)
    
    # Create tables
    transactions_df.to_sql('transactions', conn, if_exists='replace', index=False)
    customers_df.to_sql('customers', conn, if_exists='replace', index=False)
    
    conn.close()
    
    print(f"✓ Database created: {db_name}")
    print(f"  - Table 'transactions': {len(transactions_df)} records")
    print(f"  - Table 'customers': {len(customers_df)} records")


def execute_analytical_queries(db_name='sql/ecommerce.db'):
    """Execute various SQL queries for analysis"""
    
    conn = sqlite3.connect(db_name)
    
    queries = {
        "Total Revenue": """
            SELECT 
                SUM(total_amount) as total_revenue,
                COUNT(DISTINCT transaction_id) as total_transactions,
                COUNT(DISTINCT customer_id) as total_customers
            FROM transactions
        """,
        
        "Revenue by Category": """
            SELECT 
                product_category,
                COUNT(*) as transaction_count,
                SUM(total_amount) as total_revenue,
                AVG(total_amount) as avg_transaction_value,
                SUM(quantity) as total_quantity_sold
            FROM transactions
            GROUP BY product_category
            ORDER BY total_revenue DESC
        """,
        
        "Customer Purchase Frequency": """
            SELECT 
                customer_id,
                COUNT(*) as purchase_count,
                SUM(total_amount) as total_spent,
                AVG(total_amount) as avg_order_value,
                MIN(transaction_date) as first_purchase,
                MAX(transaction_date) as last_purchase
            FROM transactions
            GROUP BY customer_id
            ORDER BY total_spent DESC
            LIMIT 20
        """,
        
        "Monthly Revenue Trend": """
            SELECT 
                strftime('%Y-%m', transaction_date) as month,
                COUNT(DISTINCT customer_id) as unique_customers,
                COUNT(*) as transactions,
                SUM(total_amount) as revenue,
                AVG(total_amount) as avg_order_value
            FROM transactions
            GROUP BY month
            ORDER BY month
        """,
        
        "Customer Demographics with Purchase Stats": """
            SELECT 
                c.customer_id,
                c.age,
                c.gender,
                c.country,
                COUNT(t.transaction_id) as purchase_count,
                COALESCE(SUM(t.total_amount), 0) as total_spent
            FROM customers c
            LEFT JOIN transactions t ON c.customer_id = t.customer_id
            GROUP BY c.customer_id, c.age, c.gender, c.country
            LIMIT 20
        """,
        
        "Payment Method Analysis": """
            SELECT 
                payment_method,
                COUNT(*) as transaction_count,
                SUM(total_amount) as total_revenue,
                AVG(total_amount) as avg_transaction
            FROM transactions
            GROUP BY payment_method
            ORDER BY total_revenue DESC
        """,
        
        "RFM Analysis (SQL)": """
            SELECT 
                customer_id,
                julianday('2024-11-07') - julianday(MAX(transaction_date)) as recency_days,
                COUNT(*) as frequency,
                SUM(total_amount) as monetary
            FROM transactions
            GROUP BY customer_id
            ORDER BY monetary DESC
            LIMIT 20
        """
    }
    
    results = {}
    
    print("\n" + "="*60)
    print("EXECUTING ANALYTICAL SQL QUERIES")
    print("="*60 + "\n")
    
    for query_name, query in queries.items():
        print(f"\n--- {query_name} ---")
        df = pd.read_sql_query(query, conn)
        print(df.to_string())
        results[query_name] = df
        print()
    
    conn.close()
    
    return results


def create_rfm_table(db_name='sql/ecommerce.db'):
    """Create RFM (Recency, Frequency, Monetary) table for segmentation"""
    
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    # Create RFM table
    rfm_query = """
    CREATE TABLE IF NOT EXISTS customer_rfm AS
    SELECT 
        customer_id,
        julianday('2024-11-07') - julianday(MAX(transaction_date)) as recency,
        COUNT(*) as frequency,
        SUM(total_amount) as monetary,
        AVG(total_amount) as avg_order_value
    FROM transactions
    GROUP BY customer_id
    """
    
    cursor.execute(rfm_query)
    conn.commit()
    
    # Verify
    rfm_df = pd.read_sql_query("SELECT * FROM customer_rfm LIMIT 10", conn)
    print("\n✓ RFM table created successfully!")
    print("\nSample RFM Data:")
    print(rfm_df)
    
    conn.close()


if __name__ == "__main__":
    print("Setting up SQL Database for Customer Segmentation Analysis\n")
    
    # Create database
    create_database()
    
    # Create RFM table
    create_rfm_table()
    
    # Execute analytical queries
    results = execute_analytical_queries()
    
    print("\n" + "="*60)
    print("SQL ANALYSIS COMPLETE")
    print("="*60)

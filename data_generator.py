"""
E-commerce Customer Transaction Data Generator
Generates realistic synthetic data for customer segmentation analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

def generate_ecommerce_data(n_customers=2000, n_transactions=15000):
    """
    Generate synthetic e-commerce transaction data
    
    Parameters:
    -----------
    n_customers: int - Number of unique customers
    n_transactions: int - Total number of transactions
    
    Returns:
    --------
    transactions_df: DataFrame with transaction data
    customers_df: DataFrame with customer demographic data
    """
    
    # Generate customer demographics
    customer_ids = [f'CUST_{i:05d}' for i in range(1, n_customers + 1)]
    
    customers_data = {
        'customer_id': customer_ids,
        'age': np.random.randint(18, 70, n_customers),
        'gender': np.random.choice(['M', 'F', 'Other'], n_customers, p=[0.48, 0.48, 0.04]),
        'country': np.random.choice(['USA', 'UK', 'Canada', 'Australia', 'Germany', 'France'], 
                                   n_customers, p=[0.4, 0.2, 0.15, 0.1, 0.08, 0.07]),
        'registration_date': [datetime(2022, 1, 1) + timedelta(days=random.randint(0, 730)) 
                             for _ in range(n_customers)]
    }
    
    customers_df = pd.DataFrame(customers_data)
    
    # Generate transactions
    # Create customer segments for realistic patterns
    segment_customers = {
        'high_value': customer_ids[:400],      # 20% - frequent, high spending
        'medium_value': customer_ids[400:1200], # 40% - moderate frequency and spending
        'low_value': customer_ids[1200:1800],   # 30% - occasional, low spending
        'churned': customer_ids[1800:]          # 10% - very rare transactions
    }
    
    transactions = []
    current_date = datetime(2024, 11, 7)  # Current date
    
    # Product categories and price ranges
    categories = ['Electronics', 'Clothing', 'Home & Garden', 'Books', 'Sports', 
                 'Beauty', 'Toys', 'Food & Beverage']
    
    for _ in range(n_transactions):
        # Select segment with weighted probability
        segment = random.choices(
            list(segment_customers.keys()),
            weights=[0.35, 0.40, 0.20, 0.05]  # High value generates more transactions
        )[0]
        
        customer_id = random.choice(segment_customers[segment])
        
        # Segment-specific behavior
        if segment == 'high_value':
            days_ago = random.randint(0, 90)  # Recent purchases
            amount = np.random.gamma(shape=5, scale=50)  # Higher amounts
            quantity = random.randint(1, 8)
        elif segment == 'medium_value':
            days_ago = random.randint(0, 180)
            amount = np.random.gamma(shape=3, scale=30)
            quantity = random.randint(1, 5)
        elif segment == 'low_value':
            days_ago = random.randint(0, 365)
            amount = np.random.gamma(shape=2, scale=20)
            quantity = random.randint(1, 3)
        else:  # churned
            days_ago = random.randint(180, 730)  # Old purchases
            amount = np.random.gamma(shape=2, scale=15)
            quantity = random.randint(1, 2)
        
        transaction_date = current_date - timedelta(days=days_ago)
        
        # Ensure transaction is after registration
        customer_reg_date = customers_df[customers_df['customer_id'] == customer_id]['registration_date'].values[0]
        if transaction_date < pd.Timestamp(customer_reg_date):
            transaction_date = pd.Timestamp(customer_reg_date) + timedelta(days=random.randint(1, 30))
        
        transactions.append({
            'transaction_id': f'TXN_{len(transactions) + 1:06d}',
            'customer_id': customer_id,
            'transaction_date': transaction_date,
            'product_category': random.choice(categories),
            'quantity': quantity,
            'unit_price': round(amount / quantity, 2),
            'total_amount': round(amount, 2),
                'payment_method': np.random.choice(['Credit Card', 'Debit Card', 'PayPal', 'Gift Card'], 
                                              p=[0.5, 0.25, 0.20, 0.05]),
                'discount_applied': np.random.choice([True, False], p=[0.3, 0.7])
        })
    
    transactions_df = pd.DataFrame(transactions)
    transactions_df = transactions_df.sort_values('transaction_date').reset_index(drop=True)
    
    return transactions_df, customers_df


def save_data(transactions_df, customers_df, output_dir='data'):
    """Save generated data to CSV files"""
    import os
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    transactions_df.to_csv(f'{output_dir}/transactions.csv', index=False)
    customers_df.to_csv(f'{output_dir}/customers.csv', index=False)
    
    print(f"✓ Data generated successfully!")
    print(f"  - Transactions: {len(transactions_df)} records")
    print(f"  - Customers: {len(customers_df)} records")
    print(f"  - Date range: {transactions_df['transaction_date'].min()} to {transactions_df['transaction_date'].max()}")
    print(f"\nFiles saved to '{output_dir}/' directory")


if __name__ == "__main__":
    # Generate data
    print("Generating e-commerce data...\n")
    transactions_df, customers_df = generate_ecommerce_data(n_customers=2000, n_transactions=15000)
    
    # Display sample data
    print("\n=== SAMPLE TRANSACTIONS ===")
    print(transactions_df.head(10))
    print(f"\nTransaction Stats:")
    print(transactions_df['total_amount'].describe())
    
    print("\n=== SAMPLE CUSTOMERS ===")
    print(customers_df.head(10))
    
    # Save to files
    save_data(transactions_df, customers_df)

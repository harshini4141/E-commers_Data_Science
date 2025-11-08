"""
Data Preprocessing and Feature Engineering for Customer Segmentation
Includes RFM analysis and feature scaling
"""

import pandas as pd
import numpy as np
from datetime import datetime
from sklearn.preprocessing import StandardScaler, RobustScaler
import warnings
warnings.filterwarnings('ignore')

class CustomerFeatureEngineer:
    """
    Feature engineering class for customer segmentation
    """
    
    def __init__(self, transactions_df, customers_df, current_date='2024-11-07'):
        self.transactions = transactions_df.copy()
        self.customers = customers_df.copy()
        self.current_date = pd.to_datetime(current_date)
        
        # Convert date columns
        self.transactions['transaction_date'] = pd.to_datetime(self.transactions['transaction_date'])
        self.customers['registration_date'] = pd.to_datetime(self.customers['registration_date'])
    
    def calculate_rfm(self):
        """
        Calculate RFM (Recency, Frequency, Monetary) metrics
        
        Returns:
        --------
        rfm_df: DataFrame with RFM metrics for each customer
        """
        
        # Calculate RFM metrics
        rfm = self.transactions.groupby('customer_id').agg({
            'transaction_date': lambda x: (self.current_date - x.max()).days,  # Recency
            'transaction_id': 'count',  # Frequency
            'total_amount': 'sum'  # Monetary
        }).reset_index()
        
        rfm.columns = ['customer_id', 'recency', 'frequency', 'monetary']
        
        # Additional metrics
        avg_order_value = self.transactions.groupby('customer_id')['total_amount'].mean().reset_index()
        avg_order_value.columns = ['customer_id', 'avg_order_value']
        
        rfm = rfm.merge(avg_order_value, on='customer_id', how='left')
        
        return rfm
    
    def calculate_customer_features(self):
        """
        Calculate comprehensive customer features for segmentation
        
        Returns:
        --------
        features_df: DataFrame with engineered features
        """
        
        # RFM metrics
        rfm = self.calculate_rfm()
        
        # Transaction behavior features
        transaction_features = self.transactions.groupby('customer_id').agg({
            'quantity': ['sum', 'mean', 'std'],
            'total_amount': ['sum', 'mean', 'std', 'min', 'max'],
            'transaction_id': 'count',
            'discount_applied': 'sum'
        }).reset_index()
        
        transaction_features.columns = ['_'.join(col).strip('_') for col in transaction_features.columns.values]
        transaction_features.rename(columns={'customer_id': 'customer_id'}, inplace=True)
        
        # Time-based features
        time_features = self.transactions.groupby('customer_id').agg({
            'transaction_date': ['min', 'max']
        }).reset_index()

        time_features.columns = ['customer_id', 'first_purchase', 'last_purchase']
        time_features['customer_lifetime_days'] = (
            time_features['last_purchase'] - time_features['first_purchase']
        ).dt.days

        # Compute days since registration using pandas Series (preserve datetime dtype)
        reg_dates = self.customers.set_index('customer_id').loc[time_features['customer_id'], 'registration_date']
        time_features['days_since_registration'] = (self.current_date - reg_dates).dt.days
        
        # Category diversity
        category_diversity = self.transactions.groupby('customer_id')['product_category'].nunique().reset_index()
        category_diversity.columns = ['customer_id', 'category_diversity']
        
        # Favorite category
        fav_category = self.transactions.groupby(['customer_id', 'product_category']).size().reset_index(name='count')
        fav_category = fav_category.sort_values('count', ascending=False).groupby('customer_id').first().reset_index()
        fav_category = fav_category[['customer_id', 'product_category']]
        fav_category.columns = ['customer_id', 'favorite_category']
        
        # Payment method preference
        payment_pref = self.transactions.groupby(['customer_id', 'payment_method']).size().reset_index(name='count')
        payment_pref = payment_pref.sort_values('count', ascending=False).groupby('customer_id').first().reset_index()
        payment_pref = payment_pref[['customer_id', 'payment_method']]
        payment_pref.columns = ['customer_id', 'preferred_payment']
        
        # Merge all features
        features = rfm.merge(transaction_features, on='customer_id', how='left')
        features = features.merge(time_features[['customer_id', 'customer_lifetime_days', 'days_since_registration']], 
                                 on='customer_id', how='left')
        features = features.merge(category_diversity, on='customer_id', how='left')
        features = features.merge(fav_category, on='customer_id', how='left')
        features = features.merge(payment_pref, on='customer_id', how='left')
        
        # Merge with customer demographics
        features = features.merge(self.customers[['customer_id', 'age', 'gender', 'country']], 
                                 on='customer_id', how='left')
        
        # Fill NaN values
        features['total_amount_std'].fillna(0, inplace=True)
        features['quantity_std'].fillna(0, inplace=True)
        features['customer_lifetime_days'].fillna(0, inplace=True)
        
        # Calculate purchase rate
        features['purchase_rate'] = features['frequency'] / (features['days_since_registration'] + 1)
        
        return features
    
    def prepare_features_for_clustering(self, features_df):
        """
        Prepare and scale features for clustering algorithms
        
        Parameters:
        -----------
        features_df: DataFrame with customer features
        
        Returns:
        --------
        X_scaled: Scaled feature matrix
        feature_names: List of feature names used
        scaler: Fitted scaler object
        """
        
        # Select numerical features for clustering
        numerical_features = [
            'recency', 'frequency', 'monetary', 'avg_order_value',
            'quantity_sum', 'quantity_mean',
            'total_amount_mean', 'total_amount_std',
            'customer_lifetime_days', 'category_diversity',
            'discount_applied_sum', 'purchase_rate', 'age'
        ]
        
        # Ensure all features exist
        available_features = [f for f in numerical_features if f in features_df.columns]
        
        X = features_df[available_features].copy()
        
        # Handle any remaining NaN values
        X.fillna(0, inplace=True)
        
        # Scale features using RobustScaler (handles outliers better)
        scaler = RobustScaler()
        X_scaled = scaler.fit_transform(X)
        
        return X_scaled, available_features, scaler


def create_feature_summary(features_df):
    """Create a statistical summary of features"""
    
    print("\n" + "="*70)
    print("FEATURE ENGINEERING SUMMARY")
    print("="*70 + "\n")
    
    print(f"Total Customers: {len(features_df)}")
    print(f"Total Features: {len(features_df.columns)}")
    
    print("\n--- RFM Statistics ---")
    print(features_df[['recency', 'frequency', 'monetary']].describe())
    
    print("\n--- Customer Behavior Statistics ---")
    behavior_cols = ['avg_order_value', 'category_diversity', 'purchase_rate']
    print(features_df[behavior_cols].describe())
    
    print("\n--- Missing Values ---")
    missing = features_df.isnull().sum()
    if missing.sum() > 0:
        print(missing[missing > 0])
    else:
        print("No missing values!")
    
    return features_df


if __name__ == "__main__":
    print("Running Feature Engineering Pipeline\n")
    
    # Load data
    transactions = pd.read_csv('data/transactions.csv')
    customers = pd.read_csv('data/customers.csv')
    
    # Initialize feature engineer
    engineer = CustomerFeatureEngineer(transactions, customers)
    
    # Calculate features
    print("Calculating customer features...")
    features = engineer.calculate_customer_features()
    
    # Display summary
    features = create_feature_summary(features)
    
    # Prepare for clustering
    print("\n--- Preparing Features for Clustering ---")
    X_scaled, feature_names, scaler = engineer.prepare_features_for_clustering(features)
    print(f"Scaled feature matrix shape: {X_scaled.shape}")
    print(f"Features used: {', '.join(feature_names)}")
    
    # Save processed features
    features.to_csv('data/customer_features.csv', index=False)
    print("\n✓ Features saved to 'data/customer_features.csv'")
    
    # Save scaled features
    np.save('data/features_scaled.npy', X_scaled)
    print("✓ Scaled features saved to 'data/features_scaled.npy'")

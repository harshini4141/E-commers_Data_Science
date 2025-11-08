"""
Clustering Analysis for Customer Segmentation
Implements K-Means and DBSCAN with evaluation metrics
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans, DBSCAN
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score
from sklearn.decomposition import PCA
import warnings
warnings.filterwarnings('ignore')

class CustomerSegmentation:
    """
    Customer segmentation using clustering algorithms
    """
    
    def __init__(self, X_scaled, feature_names, features_df):
        self.X_scaled = X_scaled
        self.feature_names = feature_names
        self.features_df = features_df.copy()
        self.kmeans_model = None
        self.dbscan_model = None
        self.pca_model = None
        
    def find_optimal_k(self, k_range=range(2, 11)):
        """
        Find optimal number of clusters using elbow method and silhouette score
        
        Parameters:
        -----------
        k_range: range of k values to test
        
        Returns:
        --------
        results_df: DataFrame with evaluation metrics
        """
        
        inertias = []
        silhouette_scores = []
        davies_bouldin_scores = []
        calinski_harabasz_scores = []
        
        print("Finding optimal K for K-Means clustering...")
        
        for k in k_range:
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
            labels = kmeans.fit_predict(self.X_scaled)
            
            inertias.append(kmeans.inertia_)
            silhouette_scores.append(silhouette_score(self.X_scaled, labels))
            davies_bouldin_scores.append(davies_bouldin_score(self.X_scaled, labels))
            calinski_harabasz_scores.append(calinski_harabasz_score(self.X_scaled, labels))
            
            print(f"  K={k}: Silhouette={silhouette_scores[-1]:.3f}, "
                  f"Davies-Bouldin={davies_bouldin_scores[-1]:.3f}")
        
        results_df = pd.DataFrame({
            'k': list(k_range),
            'inertia': inertias,
            'silhouette_score': silhouette_scores,
            'davies_bouldin_score': davies_bouldin_scores,
            'calinski_harabasz_score': calinski_harabasz_scores
        })
        
        # Recommend optimal k (highest silhouette score)
        optimal_k = results_df.loc[results_df['silhouette_score'].idxmax(), 'k']
        print(f"\n✓ Recommended K: {int(optimal_k)} (highest silhouette score)")
        
        return results_df
    
    def fit_kmeans(self, n_clusters=4):
        """
        Fit K-Means clustering model
        
        Parameters:
        -----------
        n_clusters: number of clusters
        
        Returns:
        --------
        labels: cluster labels
        """
        
        print(f"\nFitting K-Means with {n_clusters} clusters...")
        
        self.kmeans_model = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        labels = self.kmeans_model.fit_predict(self.X_scaled)
        
        # Evaluation metrics
        silhouette = silhouette_score(self.X_scaled, labels)
        davies_bouldin = davies_bouldin_score(self.X_scaled, labels)
        calinski_harabasz = calinski_harabasz_score(self.X_scaled, labels)
        
        print(f"  Silhouette Score: {silhouette:.3f}")
        print(f"  Davies-Bouldin Index: {davies_bouldin:.3f} (lower is better)")
        print(f"  Calinski-Harabasz Index: {calinski_harabasz:.3f} (higher is better)")
        
        # Add labels to features
        self.features_df['kmeans_cluster'] = labels
        
        print(f"\n  Cluster distribution:")
        print(self.features_df['kmeans_cluster'].value_counts().sort_index())
        
        return labels
    
    def fit_dbscan(self, eps=0.5, min_samples=5):
        """
        Fit DBSCAN clustering model
        
        Parameters:
        -----------
        eps: maximum distance between two samples
        min_samples: minimum number of samples in a neighborhood
        
        Returns:
        --------
        labels: cluster labels (-1 for noise points)
        """
        
        print(f"\nFitting DBSCAN (eps={eps}, min_samples={min_samples})...")
        
        self.dbscan_model = DBSCAN(eps=eps, min_samples=min_samples)
        labels = self.dbscan_model.fit_predict(self.X_scaled)
        
        n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
        n_noise = list(labels).count(-1)
        
        print(f"  Number of clusters: {n_clusters}")
        print(f"  Number of noise points: {n_noise} ({n_noise/len(labels)*100:.1f}%)")
        
        if n_clusters > 1:
            # Calculate metrics only for non-noise points
            mask = labels != -1
            if mask.sum() > 0:
                silhouette = silhouette_score(self.X_scaled[mask], labels[mask])
                print(f"  Silhouette Score (excluding noise): {silhouette:.3f}")
        
        # Add labels to features
        self.features_df['dbscan_cluster'] = labels
        
        print(f"\n  Cluster distribution:")
        print(self.features_df['dbscan_cluster'].value_counts().sort_index())
        
        return labels
    
    def create_cluster_profiles(self, cluster_column='kmeans_cluster'):
        """
        Create detailed profiles for each cluster
        
        Parameters:
        -----------
        cluster_column: column name with cluster labels
        
        Returns:
        --------
        profiles_df: DataFrame with cluster profiles
        """
        
        print(f"\nCreating cluster profiles for '{cluster_column}'...")
        
        # Key metrics for profiling
        profile_features = ['recency', 'frequency', 'monetary', 'avg_order_value',
                          'category_diversity', 'customer_lifetime_days', 'age']
        
        profiles = []
        
        for cluster in sorted(self.features_df[cluster_column].unique()):
            cluster_data = self.features_df[self.features_df[cluster_column] == cluster]
            
            profile = {
                'cluster': cluster,
                'size': len(cluster_data),
                'percentage': len(cluster_data) / len(self.features_df) * 100
            }
            
            # Calculate mean values for each feature
            for feature in profile_features:
                if feature in cluster_data.columns:
                    profile[f'{feature}_mean'] = cluster_data[feature].mean()
                    profile[f'{feature}_std'] = cluster_data[feature].std()
            
            # Add categorical summaries
            if 'favorite_category' in cluster_data.columns:
                profile['top_category'] = cluster_data['favorite_category'].mode()[0] if len(cluster_data) > 0 else 'N/A'
            
            if 'preferred_payment' in cluster_data.columns:
                profile['top_payment'] = cluster_data['preferred_payment'].mode()[0] if len(cluster_data) > 0 else 'N/A'
            
            profiles.append(profile)
        
        profiles_df = pd.DataFrame(profiles)
        
        # Display profiles
        print("\n" + "="*100)
        print("CLUSTER PROFILES")
        print("="*100)
        print(profiles_df.to_string())
        
        return profiles_df
    
    def assign_cluster_names(self, profiles_df, cluster_column='kmeans_cluster'):
        """
        Assign meaningful names to clusters based on their characteristics
        
        Parameters:
        -----------
        profiles_df: DataFrame with cluster profiles
        cluster_column: column with cluster labels
        
        Returns:
        --------
        cluster_names: Dictionary mapping cluster IDs to names
        """
        
        cluster_names = {}
        
        for _, row in profiles_df.iterrows():
            cluster_id = int(row['cluster'])
            
            # Skip noise points in DBSCAN
            if cluster_id == -1:
                cluster_names[cluster_id] = "Noise/Outliers"
                continue
            
            recency = row.get('recency_mean', 0)
            frequency = row.get('frequency_mean', 0)
            monetary = row.get('monetary_mean', 0)
            
            # Assign names based on RFM values
            if monetary > profiles_df['monetary_mean'].mean() and frequency > profiles_df['frequency_mean'].mean():
                cluster_names[cluster_id] = "High-Value Loyal Customers"
            elif recency < profiles_df['recency_mean'].mean() and frequency > profiles_df['frequency_mean'].mean():
                cluster_names[cluster_id] = "Active Frequent Buyers"
            elif monetary < profiles_df['monetary_mean'].mean() and frequency < profiles_df['frequency_mean'].mean():
                cluster_names[cluster_id] = "Low-Value Occasional Buyers"
            elif recency > profiles_df['recency_mean'].mean():
                cluster_names[cluster_id] = "At-Risk/Churned Customers"
            else:
                cluster_names[cluster_id] = f"Cluster {cluster_id}"
        
        # Add names to features dataframe
        self.features_df[f'{cluster_column}_name'] = self.features_df[cluster_column].map(cluster_names)
        
        print("\n--- Cluster Names ---")
        for cluster_id, name in cluster_names.items():
            count = (self.features_df[cluster_column] == cluster_id).sum()
            print(f"  Cluster {cluster_id}: {name} ({count} customers)")
        
        return cluster_names


def save_clustering_results(segmentation, output_dir='results'):
    """Save clustering results and profiles"""
    import os
    
    os.makedirs(output_dir, exist_ok=True)
    
    # Save features with cluster labels
    segmentation.features_df.to_csv(f'{output_dir}/customer_segments.csv', index=False)
    print(f"\n✓ Customer segments saved to '{output_dir}/customer_segments.csv'")


if __name__ == "__main__":
    print("Running Clustering Analysis\n")
    
    # Load processed data
    features_df = pd.read_csv('data/customer_features.csv')
    X_scaled = np.load('data/features_scaled.npy')
    
    # Feature names (should match preprocessing)
    feature_names = [
        'recency', 'frequency', 'monetary', 'avg_order_value',
        'quantity_sum', 'quantity_mean',
        'total_amount_mean', 'total_amount_std',
        'customer_lifetime_days', 'category_diversity',
        'discount_applied_sum', 'purchase_rate', 'age'
    ]
    
    # Initialize segmentation
    segmentation = CustomerSegmentation(X_scaled, feature_names, features_df)
    
    # Find optimal K
    print("\n" + "="*70)
    print("K-MEANS CLUSTERING")
    print("="*70)
    optimal_k_results = segmentation.find_optimal_k(k_range=range(2, 8))
    
    # Fit K-Means with optimal K (let's use 4 for interpretability)
    kmeans_labels = segmentation.fit_kmeans(n_clusters=4)
    
    # Create K-Means profiles
    kmeans_profiles = segmentation.create_cluster_profiles('kmeans_cluster')
    kmeans_names = segmentation.assign_cluster_names(kmeans_profiles, 'kmeans_cluster')
    
    # DBSCAN clustering
    print("\n" + "="*70)
    print("DBSCAN CLUSTERING")
    print("="*70)
    dbscan_labels = segmentation.fit_dbscan(eps=2.0, min_samples=10)
    
    # Create DBSCAN profiles (if clusters found)
    if len(set(dbscan_labels)) > 2:  # More than just noise
        dbscan_profiles = segmentation.create_cluster_profiles('dbscan_cluster')
        dbscan_names = segmentation.assign_cluster_names(dbscan_profiles, 'dbscan_cluster')
    
    # Save results
    save_clustering_results(segmentation)
    
    print("\n" + "="*70)
    print("CLUSTERING ANALYSIS COMPLETE")
    print("="*70)

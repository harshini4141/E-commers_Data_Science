"""
Customer Segmentation for E-commerce - Complete Pipeline
Main execution script that runs the entire analysis workflow
"""

import os
import sys
import pandas as pd
import numpy as np
from datetime import datetime

# Add src to path
sys.path.append('.')

print("="*80)
print(" CUSTOMER SEGMENTATION FOR E-COMMERCE ".center(80, "="))
print("="*80)
print()

def run_pipeline():
    """Execute the complete customer segmentation pipeline"""
    
    # Step 1: Data Generation
    print("\n" + "="*80)
    print("STEP 1: DATA GENERATION")
    print("="*80)
    
    # Use local module file names present in the workspace
    from data_generator import generate_ecommerce_data, save_data
    
    transactions_df, customers_df = generate_ecommerce_data(n_customers=2000, n_transactions=15000)
    save_data(transactions_df, customers_df, output_dir='data')
    
    # Step 2: SQL Database Setup
    print("\n" + "="*80)
    print("STEP 2: SQL DATABASE SETUP")
    print("="*80)
    
    from sql_database import create_database, create_rfm_table, execute_analytical_queries
    
    create_database()
    create_rfm_table()
    results = execute_analytical_queries()
    
    # Step 3: Feature Engineering
    print("\n" + "="*80)
    print("STEP 3: FEATURE ENGINEERING")
    print("="*80)
    
    # Import preprocessing from the project root (preprocessing.py)
    from preprocessing import CustomerFeatureEngineer, create_feature_summary
    
    engineer = CustomerFeatureEngineer(transactions_df, customers_df)
    features_df = engineer.calculate_customer_features()
    features_df = create_feature_summary(features_df)
    
    X_scaled, feature_names, scaler = engineer.prepare_features_for_clustering(features_df)
    
    # Save processed data
    features_df.to_csv('data/customer_features.csv', index=False)
    np.save('data/features_scaled.npy', X_scaled)
    print("\n✓ Features saved successfully")
    
    # Step 4: Clustering Analysis
    print("\n" + "="*80)
    print("STEP 4: CLUSTERING ANALYSIS")
    print("="*80)
    
    from clustering_module import CustomerSegmentation, save_clustering_results
    
    segmentation = CustomerSegmentation(X_scaled, feature_names, features_df)
    
    # K-Means
    print("\n--- K-Means Clustering ---")
    optimal_k_results = segmentation.find_optimal_k(k_range=range(2, 8))
    kmeans_labels = segmentation.fit_kmeans(n_clusters=4)
    kmeans_profiles = segmentation.create_cluster_profiles('kmeans_cluster')
    kmeans_names = segmentation.assign_cluster_names(kmeans_profiles, 'kmeans_cluster')
    
    # DBSCAN
    print("\n--- DBSCAN Clustering ---")
    dbscan_labels = segmentation.fit_dbscan(eps=2.0, min_samples=10)
    
    if len(set(dbscan_labels)) > 2:
        dbscan_profiles = segmentation.create_cluster_profiles('dbscan_cluster')
        dbscan_names = segmentation.assign_cluster_names(dbscan_profiles, 'dbscan_cluster')
    
    save_clustering_results(segmentation)
    
    # Step 5: Visualization
    print("\n" + "="*80)
    print("STEP 5: CREATING VISUALIZATIONS")
    print("="*80)
    
    from visualization_module import create_all_visualizations
    
    viz = create_all_visualizations(X_scaled, segmentation.features_df, 
                                    feature_names, optimal_k_results)
    
    # Step 6: Generate Summary Report
    print("\n" + "="*80)
    print("STEP 6: GENERATING SUMMARY REPORT")
    print("="*80)
    
    generate_summary_report(segmentation, kmeans_profiles, optimal_k_results)
    
    print("\n" + "="*80)
    print(" PIPELINE EXECUTION COMPLETE ".center(80, "="))
    print("="*80)
    print("\nAll results saved to:")
    print("  - data/ : Raw and processed data")
    print("  - sql/ : SQLite database")
    print("  - results/ : Clustering results and visualizations")
    print("  - results/figures/ : All plots and charts")
    print("\nNext steps:")
    print("  1. Review visualizations in results/figures/")
    print("  2. Analyze cluster profiles in results/customer_segments.csv")
    print("  3. Check the summary report in results/summary_report.txt")


def generate_summary_report(segmentation, profiles_df, optimal_k_results):
    """Generate a text summary report of the analysis"""
    
    report = []
    report.append("="*80)
    report.append(" CUSTOMER SEGMENTATION ANALYSIS - SUMMARY REPORT ".center(80, "="))
    report.append("="*80)
    report.append(f"\nGenerated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("\n" + "="*80)
    
    # Dataset Overview
    report.append("\n1. DATASET OVERVIEW")
    report.append("-" * 80)
    report.append(f"Total Customers Analyzed: {len(segmentation.features_df)}")
    report.append(f"Features Used for Clustering: {len(segmentation.feature_names)}")
    
    # Optimal K Analysis
    report.append("\n2. OPTIMAL CLUSTER NUMBER (K-MEANS)")
    report.append("-" * 80)
    best_k = optimal_k_results.loc[optimal_k_results['silhouette_score'].idxmax()]
    report.append(f"Optimal K: {int(best_k['k'])}")
    report.append(f"Silhouette Score: {best_k['silhouette_score']:.3f}")
    report.append(f"Davies-Bouldin Index: {best_k['davies_bouldin_score']:.3f}")
    
    # Cluster Profiles
    report.append("\n3. CUSTOMER SEGMENT PROFILES (K-MEANS)")
    report.append("-" * 80)
    
    for _, row in profiles_df.iterrows():
        cluster_id = int(row['cluster'])
        cluster_name = segmentation.features_df[segmentation.features_df['kmeans_cluster'] == cluster_id]['kmeans_cluster_name'].iloc[0]
        
        report.append(f"\nCluster {cluster_id}: {cluster_name}")
        report.append(f"  Size: {int(row['size'])} customers ({row['percentage']:.1f}%)")
        report.append(f"  Recency: {row['recency_mean']:.1f} days (avg)")
        report.append(f"  Frequency: {row['frequency_mean']:.1f} purchases (avg)")
        report.append(f"  Monetary: ${row['monetary_mean']:.2f} (avg)")
        report.append(f"  Avg Order Value: ${row['avg_order_value_mean']:.2f}")
        report.append(f"  Category Diversity: {row['category_diversity_mean']:.1f}")
        if 'top_category' in row:
            report.append(f"  Top Category: {row['top_category']}")
    
    # Business Recommendations
    report.append("\n4. BUSINESS RECOMMENDATIONS")
    report.append("-" * 80)
    
    for _, row in profiles_df.iterrows():
        cluster_id = int(row['cluster'])
        cluster_name = segmentation.features_df[segmentation.features_df['kmeans_cluster'] == cluster_id]['kmeans_cluster_name'].iloc[0]
        
        report.append(f"\n{cluster_name}:")
        
        if "High-Value" in cluster_name or "Loyal" in cluster_name:
            report.append("  • Focus on retention with VIP programs and exclusive offers")
            report.append("  • Encourage referrals with rewards")
            report.append("  • Provide premium customer service")
        elif "Active" in cluster_name or "Frequent" in cluster_name:
            report.append("  • Implement loyalty programs to increase retention")
            report.append("  • Cross-sell and upsell opportunities")
            report.append("  • Send personalized product recommendations")
        elif "Low-Value" in cluster_name or "Occasional" in cluster_name:
            report.append("  • Target with promotional campaigns and discounts")
            report.append("  • Send re-engagement emails")
            report.append("  • Identify barriers to more frequent purchases")
        elif "Churned" in cluster_name or "At-Risk" in cluster_name:
            report.append("  • Win-back campaigns with special offers")
            report.append("  • Survey to understand reasons for churn")
            report.append("  • Re-engagement marketing initiatives")
    
    report.append("\n" + "="*80)
    report.append("END OF REPORT")
    report.append("="*80)
    
    # Save report
    report_text = "\n".join(report)
    
    with open('results/summary_report.txt', 'w') as f:
        f.write(report_text)
    
    print(report_text)
    print("\n✓ Summary report saved to 'results/summary_report.txt'")


if __name__ == "__main__":
    # Create necessary directories
    os.makedirs('data', exist_ok=True)
    os.makedirs('sql', exist_ok=True)
    os.makedirs('results/figures', exist_ok=True)
    os.makedirs('src', exist_ok=True)
    
    # Run the complete pipeline
    run_pipeline()

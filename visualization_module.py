"""
Visualization Module for Customer Segmentation
Includes PCA, cluster visualizations, and business insights
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.decomposition import PCA
from mpl_toolkits.mplot3d import Axes3D
import warnings
warnings.filterwarnings('ignore')

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

class SegmentationVisualizer:
    """
    Visualization class for customer segmentation analysis
    """
    
    def __init__(self, X_scaled, features_df, feature_names):
        self.X_scaled = X_scaled
        self.features_df = features_df.copy()
        self.feature_names = feature_names
        self.pca = None
        self.X_pca = None
        
    def perform_pca(self, n_components=3):
        """
        Perform PCA for dimensionality reduction
        
        Parameters:
        -----------
        n_components: number of principal components
        
        Returns:
        --------
        X_pca: transformed data
        pca: fitted PCA object
        """
        
        print(f"\nPerforming PCA with {n_components} components...")
        
        self.pca = PCA(n_components=n_components, random_state=42)
        self.X_pca = self.pca.fit_transform(self.X_scaled)
        
        # Explained variance
        print(f"\nExplained variance ratio:")
        for i, var in enumerate(self.pca.explained_variance_ratio_):
            print(f"  PC{i+1}: {var:.3f} ({var*100:.1f}%)")
        
        cumulative_var = np.cumsum(self.pca.explained_variance_ratio_)
        print(f"\nCumulative explained variance: {cumulative_var[-1]:.3f} ({cumulative_var[-1]*100:.1f}%)")
        
        # Component loadings
        loadings = pd.DataFrame(
            self.pca.components_.T,
            columns=[f'PC{i+1}' for i in range(n_components)],
            index=self.feature_names
        )
        
        print("\nTop feature contributions to each PC:")
        for i in range(n_components):
            pc_name = f'PC{i+1}'
            top_features = loadings[pc_name].abs().sort_values(ascending=False).head(5)
            print(f"\n{pc_name}:")
            for feature, loading in top_features.items():
                print(f"  {feature}: {loadings.loc[feature, pc_name]:.3f}")
        
        # Add PCA components to features dataframe
        for i in range(n_components):
            self.features_df[f'PC{i+1}'] = self.X_pca[:, i]
        
        return self.X_pca, self.pca
    
    def plot_pca_variance(self, save_path='results/figures/pca_variance.png'):
        """Plot explained variance by principal components"""
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        # Variance explained
        axes[0].bar(range(1, len(self.pca.explained_variance_ratio_) + 1),
                   self.pca.explained_variance_ratio_)
        axes[0].set_xlabel('Principal Component')
        axes[0].set_ylabel('Explained Variance Ratio')
        axes[0].set_title('Variance Explained by Each Principal Component')
        axes[0].grid(True, alpha=0.3)
        
        # Cumulative variance
        cumulative_var = np.cumsum(self.pca.explained_variance_ratio_)
        axes[1].plot(range(1, len(cumulative_var) + 1), cumulative_var, 
                    marker='o', linewidth=2, markersize=8)
        axes[1].set_xlabel('Number of Components')
        axes[1].set_ylabel('Cumulative Explained Variance')
        axes[1].set_title('Cumulative Explained Variance')
        axes[1].grid(True, alpha=0.3)
        axes[1].axhline(y=0.8, color='r', linestyle='--', label='80% threshold')
        axes[1].legend()
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ PCA variance plot saved to '{save_path}'")
        plt.close()
    
    def plot_2d_clusters(self, cluster_column='kmeans_cluster', 
                        save_path='results/figures/clusters_2d.png'):
        """Plot clusters in 2D PCA space"""
        
        fig, ax = plt.subplots(figsize=(12, 8))
        
        clusters = self.features_df[cluster_column].unique()
        colors = plt.cm.tab10(np.linspace(0, 1, len(clusters)))
        
        for i, cluster in enumerate(sorted(clusters)):
            mask = self.features_df[cluster_column] == cluster
            cluster_name = self.features_df[self.features_df[cluster_column] == cluster][f'{cluster_column}_name'].iloc[0] if f'{cluster_column}_name' in self.features_df.columns else f'Cluster {cluster}'
            
            ax.scatter(self.X_pca[mask, 0], self.X_pca[mask, 1],
                      c=[colors[i]], label=cluster_name, alpha=0.6, s=50, edgecolors='black', linewidth=0.5)
        
        ax.set_xlabel(f'PC1 ({self.pca.explained_variance_ratio_[0]*100:.1f}% variance)', fontsize=12)
        ax.set_ylabel(f'PC2 ({self.pca.explained_variance_ratio_[1]*100:.1f}% variance)', fontsize=12)
        ax.set_title('Customer Segments in 2D PCA Space', fontsize=14, fontweight='bold')
        ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left', frameon=True)
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ 2D cluster plot saved to '{save_path}'")
        plt.close()
    
    def plot_3d_clusters(self, cluster_column='kmeans_cluster',
                        save_path='results/figures/clusters_3d.png'):
        """Plot clusters in 3D PCA space"""
        
        fig = plt.figure(figsize=(14, 10))
        ax = fig.add_subplot(111, projection='3d')
        
        clusters = self.features_df[cluster_column].unique()
        colors = plt.cm.tab10(np.linspace(0, 1, len(clusters)))
        
        for i, cluster in enumerate(sorted(clusters)):
            mask = self.features_df[cluster_column] == cluster
            cluster_name = self.features_df[self.features_df[cluster_column] == cluster][f'{cluster_column}_name'].iloc[0] if f'{cluster_column}_name' in self.features_df.columns else f'Cluster {cluster}'
            
            ax.scatter(self.X_pca[mask, 0], self.X_pca[mask, 1], self.X_pca[mask, 2],
                      c=[colors[i]], label=cluster_name, alpha=0.6, s=50, edgecolors='black', linewidth=0.5)
        
        ax.set_xlabel(f'PC1 ({self.pca.explained_variance_ratio_[0]*100:.1f}%)', fontsize=11)
        ax.set_ylabel(f'PC2 ({self.pca.explained_variance_ratio_[1]*100:.1f}%)', fontsize=11)
        ax.set_zlabel(f'PC3 ({self.pca.explained_variance_ratio_[2]*100:.1f}%)', fontsize=11)
        ax.set_title('Customer Segments in 3D PCA Space', fontsize=14, fontweight='bold', pad=20)
        ax.legend(bbox_to_anchor=(1.15, 1), loc='upper left', frameon=True)
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ 3D cluster plot saved to '{save_path}'")
        plt.close()
    
    def plot_cluster_distributions(self, cluster_column='kmeans_cluster',
                                   save_path='results/figures/cluster_distributions.png'):
        """Plot distribution of key metrics across clusters"""
        
        metrics = ['recency', 'frequency', 'monetary', 'avg_order_value']
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        axes = axes.ravel()
        
        for i, metric in enumerate(metrics):
            if metric in self.features_df.columns:
                data_to_plot = []
                labels_to_plot = []
                
                for cluster in sorted(self.features_df[cluster_column].unique()):
                    cluster_data = self.features_df[self.features_df[cluster_column] == cluster][metric]
                    if len(cluster_data) > 0:
                        data_to_plot.append(cluster_data)
                        cluster_name = self.features_df[self.features_df[cluster_column] == cluster][f'{cluster_column}_name'].iloc[0] if f'{cluster_column}_name' in self.features_df.columns else f'C{cluster}'
                        labels_to_plot.append(cluster_name)
                
                bp = axes[i].boxplot(data_to_plot, labels=labels_to_plot, patch_artist=True)
                
                # Color boxes
                colors = plt.cm.tab10(np.linspace(0, 1, len(data_to_plot)))
                for patch, color in zip(bp['boxes'], colors):
                    patch.set_facecolor(color)
                    patch.set_alpha(0.6)
                
                axes[i].set_ylabel(metric.replace('_', ' ').title(), fontsize=11)
                axes[i].set_title(f'{metric.replace("_", " ").title()} by Cluster', fontsize=12, fontweight='bold')
                axes[i].grid(True, alpha=0.3, axis='y')
                axes[i].tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Cluster distribution plot saved to '{save_path}'")
        plt.close()
    
    def plot_rfm_heatmap(self, cluster_column='kmeans_cluster',
                        save_path='results/figures/rfm_heatmap.png'):
        """Plot RFM heatmap for clusters"""
        
        rfm_means = self.features_df.groupby(cluster_column)[['recency', 'frequency', 'monetary']].mean()
        
        # Normalize for better visualization
        from sklearn.preprocessing import MinMaxScaler
        scaler = MinMaxScaler()
        rfm_normalized = pd.DataFrame(
            scaler.fit_transform(rfm_means),
            index=rfm_means.index,
            columns=rfm_means.columns
        )
        
        # Add cluster names as index if available
        if f'{cluster_column}_name' in self.features_df.columns:
            cluster_names = self.features_df.groupby(cluster_column)[f'{cluster_column}_name'].first()
            rfm_normalized.index = cluster_names
        
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.heatmap(rfm_normalized.T, annot=True, fmt='.2f', cmap='RdYlGn', 
                   cbar_kws={'label': 'Normalized Value'}, ax=ax, linewidths=1, linecolor='white')
        ax.set_title('RFM Profile Heatmap by Cluster (Normalized)', fontsize=14, fontweight='bold', pad=15)
        ax.set_xlabel('Cluster', fontsize=12)
        ax.set_ylabel('RFM Metric', fontsize=12)
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ RFM heatmap saved to '{save_path}'")
        plt.close()
    
    def plot_elbow_silhouette(self, optimal_k_results,
                             save_path='results/figures/elbow_silhouette.png'):
        """Plot elbow method and silhouette scores"""
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        # Elbow plot
        axes[0].plot(optimal_k_results['k'], optimal_k_results['inertia'], 
                    marker='o', linewidth=2, markersize=8)
        axes[0].set_xlabel('Number of Clusters (K)', fontsize=11)
        axes[0].set_ylabel('Inertia (Within-cluster sum of squares)', fontsize=11)
        axes[0].set_title('Elbow Method for Optimal K', fontsize=12, fontweight='bold')
        axes[0].grid(True, alpha=0.3)
        
        # Silhouette score
        axes[1].plot(optimal_k_results['k'], optimal_k_results['silhouette_score'],
                    marker='o', linewidth=2, markersize=8, color='green')
        axes[1].set_xlabel('Number of Clusters (K)', fontsize=11)
        axes[1].set_ylabel('Silhouette Score', fontsize=11)
        axes[1].set_title('Silhouette Score by K', fontsize=12, fontweight='bold')
        axes[1].grid(True, alpha=0.3)
        
        # Highlight best K
        best_k = optimal_k_results.loc[optimal_k_results['silhouette_score'].idxmax(), 'k']
        best_score = optimal_k_results['silhouette_score'].max()
        axes[1].scatter([best_k], [best_score], c='red', s=200, marker='*', 
                       zorder=5, label=f'Best K={int(best_k)}')
        axes[1].legend()
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Elbow and silhouette plot saved to '{save_path}'")
        plt.close()


def create_all_visualizations(X_scaled, features_df, feature_names, optimal_k_results=None):
    """Generate all visualizations"""
    import os
    
    os.makedirs('results/figures', exist_ok=True)
    
    print("\n" + "="*70)
    print("CREATING VISUALIZATIONS")
    print("="*70)
    
    # Initialize visualizer
    viz = SegmentationVisualizer(X_scaled, features_df, feature_names)
    
    # Perform PCA
    viz.perform_pca(n_components=3)
    
    # Create plots
    viz.plot_pca_variance()
    
    if optimal_k_results is not None:
        viz.plot_elbow_silhouette(optimal_k_results)
    
    # K-Means visualizations
    if 'kmeans_cluster' in features_df.columns:
        print("\n--- K-Means Visualizations ---")
        viz.plot_2d_clusters('kmeans_cluster', 'results/figures/kmeans_2d.png')
        viz.plot_3d_clusters('kmeans_cluster', 'results/figures/kmeans_3d.png')
        viz.plot_cluster_distributions('kmeans_cluster', 'results/figures/kmeans_distributions.png')
        viz.plot_rfm_heatmap('kmeans_cluster', 'results/figures/kmeans_rfm_heatmap.png')
    
    # DBSCAN visualizations
    if 'dbscan_cluster' in features_df.columns:
        n_clusters = len(features_df['dbscan_cluster'].unique())
        if n_clusters > 2:  # More than just noise
            print("\n--- DBSCAN Visualizations ---")
            viz.plot_2d_clusters('dbscan_cluster', 'results/figures/dbscan_2d.png')
            viz.plot_3d_clusters('dbscan_cluster', 'results/figures/dbscan_3d.png')
    
    print("\n✓ All visualizations created successfully!")
    
    return viz


if __name__ == "__main__":
    print("Running Visualization Pipeline\n")
    
    # Load data
    features_df = pd.read_csv('results/customer_segments.csv')
    X_scaled = np.load('data/features_scaled.npy')
    
    feature_names = [
        'recency', 'frequency', 'monetary', 'avg_order_value',
        'quantity_sum', 'quantity_mean',
        'total_amount_mean', 'total_amount_std',
        'customer_lifetime_days', 'category_diversity',
        'discount_applied_sum', 'purchase_rate', 'age'
    ]
    
    # Create visualizations
    viz = create_all_visualizations(X_scaled, features_df, feature_names)
    
    print("\n" + "="*70)
    print("VISUALIZATION COMPLETE")
    print("="*70)

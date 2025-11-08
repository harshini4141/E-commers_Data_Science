CUSTOMER SEGMENTATION FOR E-COMMERCE
====================================

Author: [Your Name]
Date: 2025-11-07

Abstract
--------
This project performs customer segmentation for an e-commerce retailer using synthetic transaction data. We generate realistic transactional and customer demographic data, build feature engineering pipelines (including RFM), scale features, reduce dimensionality using PCA, and produce clusters using K-Means and DBSCAN. The deliverables include engineered datasets, a SQLite analytical database, clustering results, visualizations, and a summary report with business recommendations.

1. Introduction
---------------
E-commerce businesses benefit from understanding customer behavior and grouping customers into segments to target campaigns, improve retention, and optimize marketing spend. This project demonstrates a complete pipeline from data generation through feature engineering, clustering, visualization, and reporting.

2. Objectives
-------------
- Generate a realistic synthetic e-commerce transaction dataset.
- Engineer customer-level features suitable for segmentation (RFM and behavior metrics).
- Apply dimensionality reduction (PCA) and clustering (K-Means, DBSCAN).
- Produce cluster profiles and business recommendations.
- Provide reproducible code, visualizations, and a summary report suitable for submission.

3. Dataset
----------
The repository includes a synthetic data generator (`data_generator.py`) that produced the working dataset for this run:
- Transactions: 15,000 records
- Customers: 2,000 records
- Transaction date range: 2022-11-08 to 2024-11-07

Files produced during the run (see `data/`):
- `transactions.csv` — transaction-level records.
- `customers.csv` — customer demographic records.
- `customer_features.csv` — engineered customer-level features used for clustering.
- `features_scaled.npy` — scaled numerical matrix used by clustering and PCA.

4. Methodology
--------------
4.1 Data generation
- `data_generator.py` constructs customer demographics and transactional records across product categories. Customer segments (high, medium, low, churned) are simulated to reflect varied purchase behaviors.

4.2 Preprocessing & Feature engineering
- `preprocessing.py` implements a `CustomerFeatureEngineer` class which:
  - Computes RFM metrics: recency (days since last purchase), frequency (purchase count), monetary (total spend).
  - Computes average order value, quantity statistics, customer lifetime, category diversity, favorite category, and preferred payment method.
  - Computes `purchase_rate` as frequency divided by days-since-registration.
  - Scales numerical features with `RobustScaler` to produce `features_scaled.npy`.

4.3 Clustering & Evaluation
- `clustering_module.py` implements `CustomerSegmentation`, runs K-Means for K in a range (2-7), and computes inertia, silhouette, Davies-Bouldin, and Calinski-Harabasz indices.
- Recommends the k with highest silhouette score.
- Fits K-Means and DBSCAN and produces cluster labels in `features_df`.
- Provides cluster profiling and automatic naming heuristics (e.g., High-Value Loyal Customers).

4.4 Dimensionality reduction and visualization
- `visualization_module.py` performs PCA and plots explained variance, 2D/3D cluster visualizations, cluster distributions, and an RFM heatmap.

5. Implementation details (code structure)
-----------------------------------------
Root files of interest:
- `main_script.py` — Orchestrates the full pipeline: data generation → SQL DB → preprocessing → clustering → visualization → summary report.
- `data_generator.py` — Synthetic data generator.
- `preprocessing.py` — Feature engineering and scaling routines.
- `clustering_module.py` — K-Means and DBSCAN logic, profiling, naming, and saving results.
- `visualization_module.py` — PCA and plotting utilities.
- `sql_database.py` — Creates SQLite DB at `sql/ecommerce.db` and executes analytical queries.
- `results/` — Contains `customer_segments.csv`, `summary_report.txt`, and `figures/`.

Key classes and functions:
- CustomerFeatureEngineer (preprocessing.py): calculate_rfm(), calculate_customer_features(), prepare_features_for_clustering().
- CustomerSegmentation (clustering_module.py): find_optimal_k(), fit_kmeans(), fit_dbscan(), create_cluster_profiles(), assign_cluster_names().

6. Results and observations
---------------------------
(These results are from a sample run executed on 2025-11-07.)

- Transactions: 15,000; Customers generated: 2,000. After preprocessing, 1,993 customers were analyzed (customers with transactions).
- K-Means optimal k recommended (by silhouette): k = 2 (highest silhouette score). For interpretability, K-Means was fit with k = 4. Cluster distribution: 249, 386, 597, 761 customers.
- DBSCAN found 1 cluster plus 2 noise points (most customers grouped into a main cluster under DBSCAN parameters used).

Cluster summaries (K-Means):
- Cluster 0: Low-Value Occasional Buyers — smaller recency/frequency/monetary averages.
- Cluster 1: High-Value Loyal Customers — high frequency, high monetary, low recency.
- Cluster 2: Low-Value Occasional Buyers — moderate values.
- Cluster 3: Active Frequent Buyers — medium-high frequency and monetary.

Visual artifacts saved in `results/figures/`:
- `pca_variance.png`, `elbow_silhouette.png`, `kmeans_2d.png`, `kmeans_3d.png`, `kmeans_distributions.png`, `kmeans_rfm_heatmap.png`.

Summary report: `results/summary_report.txt` — contains dataset overview, optimal K analysis, cluster profiles, and business recommendations.

7. How to run
-------------
Prerequisites
- Python 3.10+ (this was run with Python 3.13). Install dependencies from `requirements_file.txt`.

Commands (PowerShell examples):

Install deps:

```powershell
& 'C:/path/to/python.exe' -m pip install -r 'requirements_file.txt'
```

Run full pipeline:

```powershell
& 'C:/path/to/python.exe' main_script.py
```

Run steps individually:
- Generate data: `python data_generator.py`
- Create DB & queries: `python sql_database.py`
- Feature engineering: `python preprocessing.py`
- Clustering: `python clustering_module.py`
- Visualizations: `python visualization_module.py`

8. Packaging for submission
---------------------------
Required submission contents:
- A comprehensive PDF report (convert this `REPORT.md` to PDF).
- A folder with source code and associated files.

Suggested zipping approach (PowerShell):

```powershell
# Create a ZIP containing REPORT.pdf and the project folder
Compress-Archive -Path .\* -DestinationPath submission_project.zip
```

9. Limitations and next steps
----------------------------
- The dataset is synthetic and designed to illustrate methods.
- `purchase_rate` and `days_since_registration` may show missing values if customer IDs mismatch; ensure consistent types (string) across files.
- Further improvements: hyperparameter tuning for DBSCAN, more robust missing-value handling, automated unit tests, and ML model validation with cross-validation where applicable.

10. Appendix — files and responsibilities
----------------------------------------
- `data_generator.py` — create synthetic transactions and customers.
- `preprocessing.py` — create features and scaled arrays.
- `clustering_module.py` — clustering algorithms and profiling.
- `visualization_module.py` — PCA and visualization.
- `sql_database.py` — SQLite creation and analytical queries.
- `main_script.py` — orchestrator.
- `requirements_file.txt` — Python dependencies.
- `results/` — outputs and visualizations.


--- End of report

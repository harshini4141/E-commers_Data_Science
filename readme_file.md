# Customer Segmentation for E-commerce

A comprehensive data science project implementing customer segmentation using clustering techniques, PCA, and SQL analysis.

## 📋 Project Overview

**Focus Areas:** EDA, Clustering, PCA, Visualization, SQL

**Objective:** Segment customers using clustering techniques like K-Means and DBSCAN. Build profiles for each cluster using PCA and visualize key insights.

### Key Features
- ✅ Synthetic e-commerce data generation
- ✅ SQL database creation and analytical queries
- ✅ Comprehensive Exploratory Data Analysis (EDA)
- ✅ RFM (Recency, Frequency, Monetary) analysis
- ✅ Feature engineering and preprocessing
- ✅ K-Means clustering with optimal K selection
- ✅ DBSCAN density-based clustering
- ✅ PCA for dimensionality reduction
- ✅ Interactive visualizations and cluster profiling
- ✅ Business insights and recommendations

---

## 📁 Project Structure

```
customer-segmentation/
│
├── data/
│   ├── generate_data.py          # Synthetic data generator
│   ├── transactions.csv           # Transaction data
│   ├── customers.csv              # Customer demographics
│   ├── customer_features.csv      # Engineered features
│   └── features_scaled.npy        # Scaled features for clustering
│
├── sql/
│   ├── create_database.py         # SQLite database setup
│   ├── ecommerce.db               # SQLite database
│   └── queries.sql                # Sample SQL queries
│
├── src/
│   ├── preprocessing.py           # Feature engineering module
│   ├── clustering.py              # K-Means & DBSCAN implementation
│   └── visualization.py           # Visualization module with PCA
│
├── notebooks/
│   ├── 01_EDA.ipynb              # Exploratory Data Analysis
│   ├── 02_Clustering.ipynb       # Clustering analysis
│   └── 03_PCA_Visualization.ipynb
│
├── results/
│   ├── customer_segments.csv      # Final segmented customers
│   ├── summary_report.txt         # Analysis summary
│   └── figures/                   # All visualizations
│       ├── pca_variance.png
│       ├── elbow_silhouette.png
│       ├── kmeans_2d.png
│       ├── kmeans_3d.png
│       ├── kmeans_distributions.png
│       ├── kmeans_rfm_heatmap.png
│       └── ...
│
├── main.py                        # Main pipeline execution
├── requirements.txt               # Python dependencies
└── README.md                      # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository** (or download the project files)
```bash
cd customer-segmentation
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Quick Start

**Run the complete pipeline:**
```bash
python main.py
```

This will execute all steps in sequence:
1. Generate synthetic e-commerce data
2. Create SQL database and run analytical queries
3. Perform feature engineering and preprocessing
4. Execute K-Means and DBSCAN clustering
5. Generate all visualizations with PCA
6. Create summary report with business insights

---

## 📊 Project Workflow

### 1. Data Generation
- Creates realistic synthetic e-commerce transaction data
- Generates 2,000 customers and 15,000 transactions
- Includes customer demographics and purchase behavior patterns

### 2. SQL Database & Analysis
- Sets up SQLite database with transactions and customers tables
- Executes analytical queries for:
  - Revenue analysis by category
  - Customer purchase frequency
  - Monthly trends
  - RFM calculation

### 3. Exploratory Data Analysis (EDA)
- Data quality checks
- Univariate and multivariate analysis
- Temporal pattern analysis
- Customer behavior profiling
- Correlation analysis

### 4. Feature Engineering
- **RFM Metrics:** Recency, Frequency, Monetary value
- **Behavioral Features:** Purchase rate, category diversity, average order value
- **Temporal Features:** Customer lifetime, days since registration
- **Demographic Features:** Age, gender, country
- Feature scaling using RobustScaler

### 5. Clustering Analysis

#### K-Means Clustering
- Optimal K selection using:
  - Elbow method (inertia)
  - Silhouette score
  - Davies-Bouldin index
  - Calinski-Harabasz score
- Cluster profiling and naming

#### DBSCAN Clustering
- Density-based clustering for outlier detection
- Noise point identification
- Cluster profiling

### 6. PCA (Principal Component Analysis)
- Dimensionality reduction to 3 components
- Explained variance analysis
- Feature contribution analysis
- 2D and 3D visualizations

### 7. Visualization & Insights
- PCA variance plots
- 2D/3D cluster visualizations
- RFM heatmaps
- Distribution plots by cluster
- Business recommendations

---

## 📈 Key Results

### Typical Customer Segments Identified

1. **High-Value Loyal Customers**
   - High frequency and monetary value
   - Low recency (recent purchases)
   - Target: Retention, VIP programs

2. **Active Frequent Buyers**
   - High frequency, moderate spending
   - Active engagement
   - Target: Upselling, loyalty programs

3. **Low-Value Occasional Buyers**
   - Low frequency and spending
   - Potential for growth
   - Target: Promotional campaigns

4. **At-Risk/Churned Customers**
   - High recency (inactive)
   - Previously active
   - Target: Win-back campaigns

---

## 🔧 Individual Module Usage

### Generate Data Only
```python
from data.generate_data import generate_ecommerce_data, save_data

transactions, customers = generate_ecommerce_data(n_customers=2000, n_transactions=15000)
save_data(transactions, customers)
```

### SQL Analysis Only
```python
from sql.create_database import create_database, execute_analytical_queries

create_database()
results = execute_analytical_queries()
```

### Feature Engineering Only
```python
from src.preprocessing import CustomerFeatureEngineer

engineer = CustomerFeatureEngineer(transactions, customers)
features = engineer.calculate_customer_features()
X_scaled, feature_names, scaler = engineer.prepare_features_for_clustering(features)
```

### Clustering Only
```python
from src.clustering import CustomerSegmentation

segmentation = CustomerSegmentation(X_scaled, feature_names, features)
optimal_k = segmentation.find_optimal_k()
labels = segmentation.fit_kmeans(n_clusters=4)
profiles = segmentation.create_cluster_profiles()
```

### Visualization Only
```python
from src.visualization import create_all_visualizations

viz = create_all_visualizations(X_scaled, features, feature_names)
```

---

## 📊 Output Files

### Data Files
- `data/transactions.csv` - Raw transaction data
- `data/customers.csv` - Customer demographics
- `data/customer_features.csv` - Engineered features
- `data/features_scaled.npy` - Scaled feature matrix

### SQL Database
- `sql/ecommerce.db` - SQLite database with all tables

### Results
- `results/customer_segments.csv` - Customers with cluster assignments
- `results/summary_report.txt` - Analysis summary and recommendations

### Visualizations
- PCA variance and cumulative variance plots
- Elbow method and silhouette score plots
- 2D and 3D cluster visualizations
- RFM heatmaps
- Distribution plots by cluster

---

## 🛠️ Technologies Used

- **Python 3.8+**
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Scikit-learn** - Machine learning (K-Means, DBSCAN, PCA, scaling)
- **Matplotlib** - Static visualizations
- **Seaborn** - Statistical visualizations
- **SQLite3** - SQL database
- **Jupyter** - Interactive notebooks

---

## 📝 Key Metrics & Evaluation

### Clustering Evaluation Metrics
- **Silhouette Score** - Measures cluster cohesion and separation (-1 to 1, higher is better)
- **Davies-Bouldin Index** - Measures cluster separation (lower is better)
- **Calinski-Harabasz Score** - Ratio of between-cluster to within-cluster variance (higher is better)
- **Inertia** - Within-cluster sum of squares (lower is better)

### PCA Metrics
- **Explained Variance Ratio** - Variance captured by each component
- **Cumulative Variance** - Total variance explained
- **Feature Loadings** - Contribution of original features to PCs

---

## 🎯 Business Applications

1. **Personalized Marketing**
   - Targeted email campaigns by segment
   - Customized product recommendations

2. **Customer Retention**
   - Identify at-risk customers
   - Design win-back strategies

3. **Resource Allocation**
   - Focus efforts on high-value segments
   - Optimize marketing budget

4. **Product Strategy**
   - Understand category preferences by segment
   - Inventory optimization

---

## 📚 Further Enhancements

Potential improvements for the project:

- [ ] Add more clustering algorithms (Hierarchical, Gaussian Mixture Models)
- [ ] Implement time-series forecasting for customer behavior
- [ ] Add A/B testing simulation framework
- [ ] Create interactive dashboard with Plotly/Dash
- [ ] Implement automated hyperparameter tuning
- [ ] Add cohort analysis
- [ ] Integrate with real e-commerce APIs

---

## 👨‍💻 Author

**Your Name**  
Data Science Major Project  
[Your University/Institution]

---

## 📄 License

This project is created for educational purposes as part of a data science major project.

---

## 🙏 Acknowledgments

- Scikit-learn documentation
- Seaborn visualization gallery
- E-commerce analytics best practices

---

## 📞 Contact

For questions or feedback about this project:
- Email: [your.email@example.com]
- LinkedIn: [Your LinkedIn Profile]
- GitHub: [Your GitHub Profile]

---

**Last Updated:** November 2024

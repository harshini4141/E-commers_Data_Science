# Quick Setup Guide

## Customer Segmentation for E-commerce Project

This guide will help you set up and run the complete project in minutes.

---

## 📦 Step-by-Step Setup

### Step 1: Install Python
Ensure you have Python 3.8 or higher installed.

Check your Python version:
```bash
python --version
# or
python3 --version
```

### Step 2: Create Project Structure

Create the following directory structure:

```
customer-segmentation/
├── data/
├── sql/
├── src/
├── notebooks/
└── results/
    └── figures/
```

### Step 3: Save All Project Files

Save all the provided Python files in their respective directories:

**data/**
- `generate_data.py`

**sql/**
- `create_database.py`

**src/**
- `preprocessing.py`
- `clustering.py`
- `visualization.py`

**notebooks/**
- `01_EDA.ipynb`

**Root directory:**
- `main.py`
- `requirements.txt`
- `README.md`

### Step 4: Install Dependencies

Open terminal/command prompt in the project root directory:

```bash
# Install required packages
pip install -r requirements.txt

# Or install individually:
pip install pandas numpy scikit-learn matplotlib seaborn jupyter
```

### Step 5: Run the Complete Pipeline

```bash
python main.py
```

This will:
1. Generate synthetic data (2-3 seconds)
2. Create SQL database (1-2 seconds)
3. Perform feature engineering (2-3 seconds)
4. Run clustering analysis (5-10 seconds)
5. Generate all visualizations (10-15 seconds)
6. Create summary report (1 second)

**Total execution time: ~30-40 seconds**

---

## 🎯 What You'll Get

After running `main.py`, you'll have:

### Data Files
- `data/transactions.csv` - 15,000 transactions
- `data/customers.csv` - 2,000 customers
- `data/customer_features.csv` - Engineered features
- `data/features_scaled.npy` - Scaled features

### SQL Database
- `sql/ecommerce.db` - Complete database with tables

### Analysis Results
- `results/customer_segments.csv` - Customers with cluster labels
- `results/summary_report.txt` - Complete analysis report

### Visualizations (in `results/figures/`)
- `pca_variance.png` - PCA explained variance
- `elbow_silhouette.png` - Optimal K selection
- `kmeans_2d.png` - 2D cluster visualization
- `kmeans_3d.png` - 3D cluster visualization
- `kmeans_distributions.png` - Metric distributions
- `kmeans_rfm_heatmap.png` - RFM analysis heatmap
- And more...

---

## 🚀 Alternative: Step-by-Step Execution

If you want to run each step individually:

### 1. Generate Data
```bash
python data/generate_data.py
```

### 2. Create SQL Database
```bash
python sql/create_database.py
```

### 3. Feature Engineering
```bash
python src/preprocessing.py
```

### 4. Clustering Analysis
```bash
python src/clustering.py
```

### 5. Create Visualizations
```bash
python src/visualization.py
```

---

## 📓 Using Jupyter Notebooks

For interactive analysis:

```bash
# Start Jupyter
jupyter notebook

# Navigate to notebooks/ folder
# Open 01_EDA.ipynb
```

**Note:** Make sure to run `main.py` first to generate the data files.

---

## 🔧 Troubleshooting

### Issue: ModuleNotFoundError
**Solution:** Install missing package
```bash
pip install [package-name]
```

### Issue: FileNotFoundError
**Solution:** Ensure you're running from the project root directory
```bash
cd customer-segmentation
python main.py
```

### Issue: Import errors with src modules
**Solution:** The scripts handle this automatically, but if needed:
```python
import sys
sys.path.append('.')
```

### Issue: Visualization windows not showing
**Solution:** For Jupyter notebooks, add:
```python
%matplotlib inline
```

For scripts, add at the end:
```python
plt.show()
```

---

## ✅ Verification Checklist

After running the pipeline, verify:

- [ ] Data files created in `data/` directory
- [ ] SQL database created at `sql/ecommerce.db`
- [ ] Features CSV created at `data/customer_features.csv`
- [ ] Segments CSV created at `results/customer_segments.csv`
- [ ] All visualizations in `results/figures/` (6+ images)
- [ ] Summary report at `results/summary_report.txt`

---

## 📊 Quick Analysis Guide

### View Cluster Summary
```bash
# Windows
type results\summary_report.txt

# Mac/Linux
cat results/summary_report.txt
```

### Check Segment Distribution
```python
import pandas as pd

segments = pd.read_csv('results/customer_segments.csv')
print(segments['kmeans_cluster_name'].value_counts())
```

### View Top Customers by Segment
```python
segments.groupby('kmeans_cluster_name')[['frequency', 'monetary']].mean()
```

---

## 🎓 For Project Submission

### Required Files to Submit:
1. All Python scripts (`.py` files)
2. Jupyter notebook (`.ipynb` files)
3. `README.md` and documentation
4. `requirements.txt`
5. Sample outputs:
   - `results/customer_segments.csv`
   - `results/summary_report.txt`
   - Key visualizations from `results/figures/`

### Optional (if required):
- SQL database file (`ecommerce.db`)
- Complete datasets (CSV files)
- All generated visualizations

---

## 💡 Tips for Presentation

1. **Start with business problem** - Why customer segmentation matters
2. **Show the data** - Sample transactions and customer profiles
3. **Explain methodology** - RFM, PCA, K-Means, DBSCAN
4. **Present visualizations** - 2D/3D clusters, heatmaps
5. **Discuss insights** - Segment characteristics
6. **Business recommendations** - Actionable strategies per segment

---

## 🆘 Need Help?

If you encounter any issues:

1. Check that all files are in correct directories
2. Ensure Python 3.8+ is installed
3. Verify all dependencies are installed
4. Make sure you're in the project root directory
5. Check the console output for specific error messages

---

## 🎉 Success!

Once everything runs successfully, you'll have a complete, professional data science project with:
- ✅ Real-world data pipeline
- ✅ SQL database and queries
- ✅ Machine learning models
- ✅ Beautiful visualizations
- ✅ Business insights
- ✅ Professional documentation

**Ready for your major project submission!**

---

**Last Updated:** November 2024

Customer Segmentation for E-commerce
====================================

Brief
-----
This repository contains a complete pipeline for synthetic e-commerce customer segmentation: data generation, feature engineering, clustering (K-Means and DBSCAN), visualization, and a summary report.

Quick start
-----------
1. Install dependencies:

```powershell
& 'C:/Users/nirma/AppData/Local/Programs/Python/Python313/python.exe' -m pip install -r 'e:\data_science_major_project\requirements_file.txt'
```

2. Run the pipeline:

```powershell
& 'C:/Users/nirma/AppData/Local/Programs/Python/Python313/python.exe' 'e:\data_science_major_project\main_script.py'
```

3. Results
- Raw and processed data: `data/`
- SQLite DB: `sql/ecommerce.db`
- Clustering results and report: `results/`
- Visualizations: `results/figures/`

Project structure
-----------------
- `data_generator.py` — Synthetic data generation.
- `preprocessing.py` — Feature engineering and scaling.
- `clustering_module.py` — Clustering and profiling logic.
- `visualization_module.py` — PCA and plotting.
- `sql_database.py` — Create SQLite DB and run analytical SQL.
- `main_script.py` — Orchestrates the whole pipeline.
- `requirements_file.txt` — Dependencies to install.
- `REPORT.md` — Detailed project report (convert to PDF for submission).

Notes and Troubleshooting
-------------------------
- If modules fail to import, ensure you are using the Python installation where the dependencies were installed.
- If you want a faster run for testing, reduce dataset size by editing `main_script.py` or directly calling `data_generator.generate_ecommerce_data(n_customers=200, n_transactions=1500)`.

License
-------
You can adapt and reuse this code for educational purposes. Please include attribution if redistributed.

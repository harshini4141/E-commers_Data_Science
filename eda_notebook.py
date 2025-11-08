{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Customer Segmentation for E-commerce\n",
    "## Part 1: Exploratory Data Analysis (EDA)\n",
    "\n",
    "**Project Focus:** EDA, Clustering, PCA, Visualization, SQL  \n",
    "**Objective:** Analyze customer behavior patterns and prepare data for segmentation"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Import libraries\n",
    "import pandas as pd\n",
    "import numpy as np\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "from datetime import datetime\n",
    "import warnings\n",
    "warnings.filterwarnings('ignore')\n",
    "\n",
    "# Set plotting style\n",
    "sns.set_style('whitegrid')\n",
    "plt.rcParams['figure.figsize'] = (12, 6)\n",
    "%matplotlib inline"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 1. Data Loading"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Load datasets\n",
    "transactions = pd.read_csv('../data/transactions.csv')\n",
    "customers = pd.read_csv('../data/customers.csv')\n",
    "\n",
    "print(\"Dataset Shapes:\")\n",
    "print(f\"Transactions: {transactions.shape}\")\n",
    "print(f\"Customers: {customers.shape}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 2. Data Overview"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Display first few rows\n",
    "print(\"=== TRANSACTIONS DATA ===\")\n",
    "display(transactions.head())\n",
    "\n",
    "print(\"\\n=== CUSTOMERS DATA ===\")\n",
    "display(customers.head())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Data info\n",
    "print(\"=== TRANSACTIONS INFO ===\")\n",
    "transactions.info()\n",
    "\n",
    "print(\"\\n=== CUSTOMERS INFO ===\")\n",
    "customers.info()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Statistical summary\n",
    "print(\"=== TRANSACTIONS STATISTICS ===\")\n",
    "display(transactions.describe())\n",
    "\n",
    "print(\"\\n=== CUSTOMERS STATISTICS ===\")\n",
    "display(customers.describe())"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 3. Data Quality Checks"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Check for missing values\n",
    "print(\"Missing Values in Transactions:\")\n",
    "print(transactions.isnull().sum())\n",
    "\n",
    "print(\"\\nMissing Values in Customers:\")\n",
    "print(customers.isnull().sum())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Check for duplicates\n",
    "print(f\"Duplicate transactions: {transactions.duplicated().sum()}\")\n",
    "print(f\"Duplicate customers: {customers.duplicated().sum()}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 4. Univariate Analysis"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Distribution of transaction amounts\n",
    "fig, axes = plt.subplots(1, 2, figsize=(15, 5))\n",
    "\n",
    "axes[0].hist(transactions['total_amount'], bins=50, edgecolor='black', alpha=0.7)\n",
    "axes[0].set_xlabel('Transaction Amount ($)')\n",
    "axes[0].set_ylabel('Frequency')\n",
    "axes[0].set_title('Distribution of Transaction Amounts')\n",
    "axes[0].axvline(transactions['total_amount'].mean(), color='red', \n",
    "                linestyle='--', label=f'Mean: ${transactions[\"total_amount\"].mean():.2f}')\n",
    "axes[0].legend()\n",
    "\n",
    "axes[1].boxplot(transactions['total_amount'])\n",
    "axes[1].set_ylabel('Transaction Amount ($)')\n",
    "axes[1].set_title('Boxplot of Transaction Amounts')\n",
    "axes[1].grid(True, alpha=0.3)\n",
    "\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Product category distribution\n",
    "fig, ax = plt.subplots(figsize=(12, 6))\n",
    "category_counts = transactions['product_category'].value_counts()\n",
    "category_counts.plot(kind='bar', ax=ax, color='skyblue', edgecolor='black')\n",
    "ax.set_xlabel('Product Category')\n",
    "ax.set_ylabel('Number of Transactions')\n",
    "ax.set_title('Transactions by Product Category')\n",
    "ax.tick_params(axis='x', rotation=45)\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Customer demographics\n",
    "fig, axes = plt.subplots(2, 2, figsize=(15, 10))\n",
    "\n",
    "# Age distribution\n",
    "axes[0, 0].hist(customers['age'], bins=30, edgecolor='black', alpha=0.7, color='coral')\n",
    "axes[0, 0].set_xlabel('Age')\n",
    "axes[0, 0].set_ylabel('Frequency')\n",
    "axes[0, 0].set_title('Customer Age Distribution')\n",
    "\n",
    "# Gender distribution\n",
    "gender_counts = customers['gender'].value_counts()\n",
    "axes[0, 1].pie(gender_counts, labels=gender_counts.index, autopct='%1.1f%%', startangle=90)\n",
    "axes[0, 1].set_title('Customer Gender Distribution')\n",
    "\n",
    "# Country distribution\n",
    "country_counts = customers['country'].value_counts()\n",
    "axes[1, 0].barh(country_counts.index, country_counts.values, color='lightgreen', edgecolor='black')\n",
    "axes[1, 0].set_xlabel('Number of Customers')\n",
    "axes[1, 0].set_title('Customers by Country')\n",
    "\n",
    "# Payment method distribution\n",
    "payment_counts = transactions['payment_method'].value_counts()\n",
    "axes[1, 1].bar(payment_counts.index, payment_counts.values, color='plum', edgecolor='black')\n",
    "axes[1, 1].set_xlabel('Payment Method')\n",
    "axes[1, 1].set_ylabel('Number of Transactions')\n",
    "axes[1, 1].set_title('Payment Method Distribution')\n",
    "axes[1, 1].tick_params(axis='x', rotation=45)\n",
    "\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 5. Temporal Analysis"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Convert date column\n",
    "transactions['transaction_date'] = pd.to_datetime(transactions['transaction_date'])\n",
    "transactions['year_month'] = transactions['transaction_date'].dt.to_period('M')\n",
    "transactions['day_of_week'] = transactions['transaction_date'].dt.day_name()\n",
    "\n",
    "# Monthly revenue trend\n",
    "monthly_revenue = transactions.groupby('year_month')['total_amount'].sum()\n",
    "\n",
    "fig, ax = plt.subplots(figsize=(14, 6))\n",
    "monthly_revenue.plot(ax=ax, marker='o', linewidth=2, markersize=8)\n",
    "ax.set_xlabel('Month')\n",
    "ax.set_ylabel('Total Revenue ($)')\n",
    "ax.set_title('Monthly Revenue Trend')\n",
    "ax.grid(True, alpha=0.3)\n",
    "plt.xticks(rotation=45)\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Day of week analysis\n",
    "day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']\n",
    "dow_revenue = transactions.groupby('day_of_week')['total_amount'].sum().reindex(day_order)\n",
    "\n",
    "fig, ax = plt.subplots(figsize=(12, 6))\n",
    "dow_revenue.plot(kind='bar', ax=ax, color='teal', edgecolor='black')\n",
    "ax.set_xlabel('Day of Week')\n",
    "ax.set_ylabel('Total Revenue ($)')\n",
    "ax.set_title('Revenue by Day of Week')\n",
    "ax.tick_params(axis='x', rotation=45)\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 6. Customer Behavior Analysis"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Calculate customer-level metrics\n",
    "customer_metrics = transactions.groupby('customer_id').agg({\n",
    "    'transaction_id': 'count',\n",
    "    'total_amount': ['sum', 'mean'],\n",
    "    'transaction_date': ['min', 'max']\n",
    "}).reset_index()\n",
    "\n",
    "customer_metrics.columns = ['customer_id', 'purchase_count', 'total_spent', \n",
    "                            'avg_order_value', 'first_purchase', 'last_purchase']\n",
    "\n",
    "print(\"Customer Behavior Statistics:\")\n",
    "display(customer_metrics.describe())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Purchase frequency distribution\n",
    "fig, axes = plt.subplots(1, 2, figsize=(15, 5))\n",
    "\n",
    "axes[0].hist(customer_metrics['purchase_count'], bins=30, edgecolor='black', alpha=0.7)\n",
    "axes[0].set_xlabel('Number of Purchases')\n",
    "axes[0].set_ylabel('Number of Customers')\n",
    "axes[0].set_title('Distribution of Purchase Frequency')\n",
    "axes[0].axvline(customer_metrics['purchase_count'].mean(), color='red', \n",
    "                linestyle='--', label=f'Mean: {customer_metrics[\"purchase_count\"].mean():.2f}')\n",
    "axes[0].legend()\n",
    "\n",
    "axes[1].hist(customer_metrics['total_spent'], bins=30, edgecolor='black', alpha=0.7, color='orange')\n",
    "axes[1].set_xlabel('Total Spent ($)')\n",
    "axes[1].set_ylabel('Number of Customers')\n",
    "axes[1].set_title('Distribution of Customer Lifetime Value')\n",
    "axes[1].axvline(customer_metrics['total_spent'].mean(), color='red', \n",
    "                linestyle='--', label=f'Mean: ${customer_metrics[\"total_spent\"].mean():.2f}')\n",
    "axes[1].legend()\n",
    "\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 7. Correlation Analysis"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Merge customer data with metrics\n",
    "customer_analysis = customers.merge(customer_metrics, on='customer_id', how='left')\n",
    "\n",
    "# Correlation matrix\n",
    "numeric_cols = ['age', 'purchase_count', 'total_spent', 'avg_order_value']\n",
    "corr_matrix = customer_analysis[numeric_cols].corr()\n",
    "\n",
    "fig, ax = plt.subplots(figsize=(10, 8))\n",
    "sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, \n",
    "            square=True, linewidths=1, ax=ax, fmt='.2f')\n",
    "ax.set_title('Correlation Matrix of Customer Metrics', fontsize=14, fontweight='bold')\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 8. RFM Analysis Preview"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Calculate RFM metrics\n",
    "current_date = pd.to_datetime('2024-11-07')\n",
    "\n",
    "rfm = transactions.groupby('customer_id').agg({\n",
    "    'transaction_date': lambda x: (current_date - x.max()).days,\n",
    "    'transaction_id': 'count',\n",
    "    'total_amount': 'sum'\n",
    "}).reset_index()\n",
    "\n",
    "rfm.columns = ['customer_id', 'recency', 'frequency', 'monetary']\n",
    "\n",
    "print(\"RFM Statistics:\")\n",
    "display(rfm.describe())\n",
    "\n",
    "print(\"\\nTop 10 Customers by Monetary Value:\")\n",
    "display(rfm.nlargest(10, 'monetary'))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# RFM distributions\n",
    "fig, axes = plt.subplots(1, 3, figsize=(18, 5))\n",
    "\n",
    "axes[0].hist(rfm['recency'], bins=30, edgecolor='black', alpha=0.7, color='lightcoral')\n",
    "axes[0].set_xlabel('Recency (days)')\n",
    "axes[0].set_ylabel('Frequency')\n",
    "axes[0].set_title('Recency Distribution')\n",
    "\n",
    "axes[1].hist(rfm['frequency'], bins=30, edgecolor='black', alpha=0.7, color='lightblue')\n",
    "axes[1].set_xlabel('Frequency (# of purchases)')\n",
    "axes[1].set_ylabel('Frequency')\n",
    "axes[1].set_title('Frequency Distribution')\n",
    "\n",
    "axes[2].hist(rfm['monetary'], bins=30, edgecolor='black', alpha=0.7, color='lightgreen')\n",
    "axes[2].set_xlabel('Monetary ($)')\n",
    "axes[2].set_ylabel('Frequency')\n",
    "axes[2].set_title('Monetary Distribution')\n",
    "\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 9. Key Insights & Findings\n",
    "\n",
    "### Summary:\n",
    "1. **Transaction Volume**: [Add insights]\n",
    "2. **Customer Behavior**: [Add insights]\n",
    "3. **Revenue Patterns**: [Add insights]\n",
    "4. **RFM Distribution**: [Add insights]\n",
    "\n",
    "### Next Steps:\n",
    "- Feature engineering and preprocessing\n",
    "- Dimensionality reduction using PCA\n",
    "- Clustering analysis (K-Means and DBSCAN)\n",
    "- Customer segment profiling"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.8.0"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 4
}
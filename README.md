# 🛒 SuperStore Sales & Business Performance Analytics System

An End-to-End Retail Data Analytics Project built using **Python, PySpark, Databricks, Parquet, SQL, and Dashboards**.

---

## 📌 Project Overview

The SuperStore Retail company operates across multiple regions and categories such as Furniture, Office Supplies, and Technology. The business faced challenges such as:

* Sales data stored in multiple raw CSV files
* Manual reporting and analysis
* No centralized data processing system
* Difficulty identifying loss-making products and regions

This project builds a **Lakehouse-based Analytics System** that:

* Automates data ingestion
* Cleans and transforms raw sales data
* Performs profitability and trend analysis
* Generates business KPIs
* Provides interactive dashboards for decision-makers

---

## 🏗️ Architecture (Lakehouse Design)

Raw CSV Files
⬇
Bronze Layer (Parquet – Raw Ingested Data)
⬇
Silver Layer (Parquet – Cleaned & Transformed Data)
⬇
Gold Layer (Parquet – Aggregated Business KPIs)
⬇
Databricks SQL Tables / Views
⬇
Databricks Dashboard

---

## 🛠️ Technology Stack

### Data Processing

* Python
* Pandas
* PySpark

### Big Data Platform

* Databricks
* Unity Catalog
* Parquet Storage

### Data Storage

* CSV (Raw)
* Parquet (Bronze, Silver, Gold)

### Analytics & Visualization

* Databricks SQL
* Databricks Dashboard

### Workflow (Optional Extension)

* Apache Airflow (for ETL orchestration)

---

### Upload CSV files to:
/Volumes/<catalog>/<schema>/superstore_raw_vol/

## 📂 Project Structure

```
superstore-analytics/
│
├── notebooks/
│   ├── 01_Bronze_Data_Ingestion.ipynb
│   ├── 02_Silver_Data_Transformation.ipynb
│   ├── 03_Gold_Business_Analytics.ipynb
│
├── dashboards/
│   ├── SuperStore_Dashboard_Screenshots.png
│ 
├── dags/
│   ├── SuperStore_Dashboard_Screenshots.png
│
├── data/
│   ├── Sample_Superstore.csv
│
├── requirements.txt
│
└── README.md
```

---

## 📊 Core Modules & Features

### 🔹 A. Data Ingestion (Bronze Layer)

* Load multiple CSV files
* Schema validation
* Metadata tracking
* Store raw data as Parquet

---

### 🔹 B. Data Cleaning & Transformation (Silver Layer)

* Remove duplicates
* Cast data types
* Standardize columns
* Create derived columns:

  * `Order_Year`
  * `Order_Month`
  * `Profit_Margin`

---

### 🔹 C. Sales & Profitability Analytics (Gold Layer)

Implemented using **PySpark groupBy & aggregation**:

* Sales trend over years
* Category-wise performance
* Regional profitability comparison
* Loss-making product identification
* Business KPI computation

---

### 🔹 D. Dashboard & Reporting

Created using **Databricks SQL Dashboard**:

* 📈 Sales Trend (Line Chart)
* 📊 Category Sales (Bar Chart)
* 📊 Regional Profit (Bar Chart)
* 📉 Loss-Making Products (Table)
* 📌 KPI Tiles (Total Sales, Total Profit)


## 🚀 How to Run the Project

1. Upload raw CSV to Databricks Volume
2. Run Bronze Notebook
3. Run Silver Notebook
4. Run Gold Notebook
5. Create SQL Tables from Gold Parquet
6. Build Dashboard from SQL queries


## ⭐ Conclusion

This project demonstrates a complete end-to-end Retail Analytics pipeline using Lakehouse architecture, scalable Spark processing, and interactive dashboards for business decision-making.

# 🛍️ Online Retail Analytics – Data Science Project

## 📌 Project Overview

This project focuses on analysing online retail transaction data to discover sales patterns, understand customer purchasing behaviour, and identify valuable customer segments.

The project applies data cleaning, Exploratory Data Analysis (EDA), RFM (Recency, Frequency, Monetary) analysis, and K-Means clustering to transform raw retail data into meaningful business insights.

An interactive dashboard was developed using Streamlit to present the analysis through visualisations and key performance indicators (KPIs).

## 🎯 Project Objectives

- Analyse online retail sales and transaction data.
- Perform data cleaning and preprocessing.
- Conduct Exploratory Data Analysis (EDA).
- Analyse customer purchasing behaviour using RFM analysis.
- Segment customers using K-Means clustering.
- Identify high-value, regular, and at-risk customers.
- Develop an interactive dashboard to communicate business insights.

## 📊 Dataset

**Dataset:** Online Retail Dataset

**Source:** UCI Machine Learning Repository

The dataset contains online retail transactions with the following attributes:

- Invoice Number
- Stock Code
- Product Description
- Quantity
- Invoice Date
- Unit Price
- Customer ID
- Country

## 🛠️ Technologies & Tools

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Plotly
- Streamlit
- Jupyter Notebook / PyCharm

## ⚙️ Project Workflow

### 1. Data Cleaning & Preprocessing

- Identified and removed duplicate records.
- Handled missing values.
- Examined negative quantities and zero unit prices.
- Identified cancelled transactions.
- Created a Revenue feature using Quantity × Unit Price.
- Prepared the cleaned dataset for further analysis.

### 2. Exploratory Data Analysis (EDA)

- Analysed overall sales performance.
- Explored sales trends over time.
- Identified top-performing products.
- Examined sales distribution across countries.no pencil
- Investigated customer purchasing patterns.

### 3. RFM Analysis

Applied RFM analysis to evaluate customer behaviour:

- **Recency:** How recently a customer made a purchase.
- **Frequency:** How frequently a customer made purchases.
- **Monetary:** How much revenue a customer generated.

### 4. Customer Segmentation

- Applied Yeo-Johnson transformation.
- Standardised RFM features using StandardScaler.
- Used K-Means clustering for customer segmentation.
- Evaluated clustering performance using Silhouette Score, Davies-Bouldin Index, and Calinski-Harabasz Score.
- Selected four customer clusters.

### 5. Interactive Dashboard

Developed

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
- OpenPyXL
- PyCharm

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
- Examined sales distribution across countries.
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
- Evaluated clustering performance using Silhouette Score, Davies-Bouldin Index, and Calinski-Harabasz Index.
- Selected four customer clusters.

### 5. Interactive Dashboard

Developed an interactive dashboard using Streamlit and Plotly.

The dashboard includes six main sections:

- **Sales Overview** – Displays overall sales performance and key business metrics.
- **Sales Trends** – Explores sales patterns over time.
- **Product Analysis** – Identifies popular products and product performance.
- **Country Analysis** – Analyses sales distribution across countries.
- **Customer Segmentation** – Presents customer segments and their characteristics.
- **Business Insights** – Highlights important findings and potential business strategies.

## 📸 Dashboard Screenshots

### 1. Sales Overview
Displays overall sales performance through key business metrics and visualisations.

![Sales Overview](screenshots/SalesOverview.png)

### 2. Sales Trends
Explores sales performance over time and identifies trends in retail transactions.

![Sales Trends](screenshots/SalesTrends.png)

### 3. Product Analysis
Analyses product performance and identifies important purchasing patterns.

![Product Analysis](screenshots/ProductAnalysis.png)

### 4. Country Analysis
Examines country-wise sales performance and geographical distribution of transactions.

![Country Analysis](screenshots/CountryAnalysis.png)

### 5. Customer Segmentation
Presents the four customer segments identified using RFM analysis and K-Means clustering.

**Top Section**

![Customer Segmentation Top](screenshots/CustomerSegmentationTop.png)

**Bottom Section**

![Customer Segmentation Bottom](screenshots/CustomerSegmentationBottom.png)

### 6. Business Insights
Highlights key findings and potential business opportunities discovered through the analysis.

**Top Section**

![Business Insights Top](screenshots/BusinessInsightsTop.png)

**Bottom Section**

![Business Insights Bottom](screenshots/BusinessInsightsBottom.png)

## 👥 Customer Segments

The K-Means clustering model identifies four customer segments:

1. **High-Value Active Customers** – Customers who generate significant revenue and purchase frequently.
2. **Regular Moderate-Value Customers** – Customers with consistent purchasing behaviour and moderate revenue contribution.
3. **Recent Occasional Customers** – Customers who have purchased recently but have relatively low purchasing frequency.
4. **At-Risk Low-Value Customers** – Customers who have not purchased recently and contribute relatively low revenue.

## 📈 Model Evaluation

The final K-Means clustering model uses four clusters.

| Evaluation Metric | Score |
|---|---:|
| Silhouette Score | 0.3415 |
| Davies-Bouldin Index | 1.0187 |
| Calinski-Harabasz Index | 3626 |

## 💡 Key Outcomes

- Identified important retail sales patterns.
- Analysed customer purchasing behaviour.
- Developed meaningful customer segments using unsupervised machine learning.
- Identified high-value customers and customers who may require retention strategies.
- Created an interactive dashboard to support data-driven business decisions.

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/Sanduni-Kaveesha/online-retail-analytics.git
```

### 2. Navigate to the Project Folder

```bash
cd online-retail-analytics
```

### 3. Install Dependencies

```bash
pip install pandas numpy matplotlib seaborn scikit-learn plotly streamlit openpyxl
```

### 4. Run the Streamlit Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your web browser.

## 👩‍💻 Author

**Sanduni Kaveesha**

BSc (Hons) in Information Technology  
Sri Lanka Institute of Information Technology (SLIIT)

**Project Type:** Data Science & Machine Learning

---

⭐ Thank you for exploring my Online Retail Analytics project!

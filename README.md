##Live Dashboard

Explore the interactive Superstore Sales Analysis dashboard:

[**View Live Dashboard**](https://futureds01-pw3vsgjixcqgmt794agwpk.streamlit.app/)

The dashboard provides interactive insights into:
- Sales and profit performance.
- Regional sales trends.
- Product category analysis.
- Customer segment performance.
- Yearly sales trends.

# Superstore Sales Analysis

## Project Overview

This project focuses on analysing the Sample Superstore dataset to uncover meaningful business insights related to sales performance, profitability, product performance, regional performance, customer segments, and monthly sales trends.

The project was completed as part of the **Future Interns Data Analytics Internship**. It demonstrates the application of Python, data analysis, data visualization, and business intelligence techniques to transform raw transactional data into actionable insights.

An interactive dashboard was also developed using Streamlit to allow users to explore business performance through key performance indicators and visualizations.

## Project Objectives

- Clean and preprocess the raw Superstore dataset.
- Perform Exploratory Data Analysis (EDA).
- Evaluate overall sales and profitability.
- Analyse product category and subcategory performance.
- Compare sales and profitability across regions.
- Examine customer segment performance.
- Identify monthly sales trends.
- Develop an interactive business intelligence dashboard.
- Provide data-driven business recommendations.

## Technologies and Tools

| Tool | Purpose |
|---|---|
| Python | Data analysis and automation |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualization |
| Streamlit | Interactive dashboard development |
| Microsoft Excel | Data inspection and analysis |
| Git and GitHub | Version control and project management |

## Dataset Description

The project uses the Sample Superstore dataset.

The dataset contains:

- 9,994 records
- 21 columns
- Product and category information
- Customer and segment information
- Regional and geographical information
- Sales, profit, quantity, and discount information
- Order and shipping dates

The dataset covers the period from 2014 to 2017.

## Project Structure

```text
Future Interns Sale Analysis/
│
├── data/
│   ├── raw/
│   │   └── Sample - Superstore.csv
│   │
│   ├── processed/
│   │   └── cleaned_superstore.csv
│   │
│   └── business_insights/
│       ├── product_profitability.csv
│       ├── regional_performance.csv
│       ├── customer_segment_performance.csv
│       └── monthly_sales_performance.csv
│
├── visualizations/
│
├── report/
│   └── Business Insights Report
│
├── clean_data.py
├── eda.py
├── business_insights.py
├── dashboard.py
└── README.md
```

## Data Cleaning and Preprocessing

Data cleaning was performed using Python and Pandas.

The process involved:

- Loading the original CSV dataset.
- Standardizing column names.
- Converting date columns into datetime formats.
- Checking for missing values.
- Identifying duplicate records.
- Inspecting data types.
- Exporting the cleaned dataset for further analysis.

The cleaned dataset was saved separately from the original dataset.

## Exploratory Data Analysis

Exploratory Data Analysis was conducted to understand the dataset and identify patterns in business performance.

The analysis covered:

- Overall sales and profit performance.
- Product category and subcategory analysis.
- Regional sales and profitability.
- Customer segment performance.
- Monthly sales and profit trends.
- Descriptive statistics and distribution analysis.

## Key Business Findings

The analysis produced the following results:

| Performance Metric | Result |
|---|---:|
| Total Sales | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Total Orders | 5,009 |
| Unique Customers | 793 |
| Unique Products | 1,862 |
| Profit Margin | 12.47% |

### Product Performance

- Technology recorded the highest category sales and a profit margin of 17.40%.
- Office Supplies achieved a profit margin of 17.04%.
- Furniture had a considerably lower profit margin of 2.49%.
- Copiers recorded the highest subcategory profit.
- Tables recorded the largest subcategory loss.

### Regional Performance

- West recorded the highest total sales and profit.
- Central had the lowest regional profit margin at 7.92%.
- East and South also generated positive profits.

### Customer Segment Performance

- Consumer generated the highest total sales.
- Home Office recorded the highest profit margin at 14.03%.
- Corporate achieved a profit margin of 13.03%.

### Monthly Sales Trends

November 2017 recorded the highest monthly sales at $118,447.82.

The analysis also identified strong sales activity in several September, November, and December periods.

## Interactive Dashboard

An interactive dashboard was developed using Streamlit and Matplotlib.

The dashboard includes:

- Total Sales KPI.
- Total Profit KPI.
- Total Orders KPI.
- Profit Margin KPI.
- Monthly Sales Trend.
- Sales by Product Category.
- Profit by Product Subcategory.
- Sales by Region.

### Dashboard Filters

Users can interact with the dashboard using:

- Year filter.
- Region filter.
- Product category filter.

These filters allow users to explore different aspects of business performance dynamically.

## Business Recommendations

Based on the findings, the following recommendations were developed:

1. Investigate Furniture's low profit margin by reviewing pricing, discounts, and costs.
2. Review loss-making subcategories, particularly Tables and Bookcases.
3. Investigate the factors contributing to Central's low profitability.
4. Explore opportunities to increase sales in the Home Office segment.
5. Use historical sales patterns to improve inventory and sales planning.
6. Monitor business performance regularly using the interactive dashboard.

## Installation and Usage

### 1. Clone the Repository

```bash
git clone FUTURE_DS_01
```

### 2. Navigate to the Project Folder

```bash
cd "Future Interns Sale Analysis"
```

### 3. Install Dependencies

```bash
pip install pandas matplotlib streamlit
```

### 4. Run Data Cleaning

```bash
python clean_data.py
```

### 5. Run Exploratory Data Analysis

```bash
python eda.py
```

### 6. Generate Business Insights

```bash
python business_insights.py
```

### 7. Launch the Dashboard

```bash
streamlit run dashboard.py
```

The dashboard will open in your browser, usually at:

```text
http://localhost:8501
```

## Project Deliverables

- Cleaned Superstore dataset.
- Exploratory Data Analysis.
- Business insights and exported CSV results.
- Interactive Streamlit dashboard.
- Business Insights Report.

## Conclusion

This project demonstrates how data analytics can transform raw transactional data into meaningful business intelligence.

Through data cleaning, exploratory analysis, business insights generation, and interactive visualization, the project identifies important patterns in sales and profitability while providing practical recommendations to support business decision-making.

---

**Project:** Superstore Sales Analysis  
**Internship:** Future Interns Data Analytics Internship  
**Field of Study:** Data Science and Analytics  
**Institution:** JKUAT

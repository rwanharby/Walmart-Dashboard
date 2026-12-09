# 🛒 Walmart Executive BI Dashboard

An interactive Business Intelligence dashboard built with **Python, Streamlit, Pandas, and Plotly**.

The dashboard analyzes Walmart weekly sales data to help business decision-makers understand sales performance, seasonal trends, store differences, holiday effects, and economic relationships.

## 🚀 Live Dashboard

**[Open Walmart Executive BI Dashboard](YOUR_STREAMLIT_APP_URL)**

*Replace the placeholder with your deployed Streamlit Community Cloud URL.*

## 📊 Dataset

- **Source:** [Walmart Sales Dataset – Kaggle](https://www.kaggle.com/)
- **Records:** 6,435 weekly records
- **Stores:** 45 stores
- **Period:** February 2010 – October 2012
- **Main measure:** Weekly Sales

The dataset includes weekly sales, store information, holiday indicators, temperature, fuel prices, CPI, and unemployment.

## ✨ Dashboard Features

- **Interactive Filters:** Store, date range, holiday/regular weeks, and temperature range.
- **5 KPI Cards:** Sales performance metrics with previous-period comparisons and targets.
- **5 Interactive Plotly Charts:**
  - Weekly sales trend with moving average and holiday markers.
  - Store sales ranking.
  - Economic indicators and sales relationship.
  - Holiday versus regular-week sales comparison.
  - Monthly seasonality analysis.
- **Automated Business Insights:** Dynamic insights based on selected filters.
- **Store Scorecard:** Store-level performance comparison.
- **CSV Export:** Download the filtered dataset.

## 📸 Dashboard Screenshots

### Executive Dashboard
![Main Dashboard](screenshots/Dashboard.png)

### Sales Trend Analysis
![Sales Trend](screenshots/sales-trend.png)

### Store Performance Comparison
![Store Comparison](screenshots/store-comparison.png)

*Add these screenshots to the `screenshots/` folder in your repository.*

## 🔍 Key Business Findings

Based on the full dataset:

1. Holiday weeks average approximately **7.8% higher sales** than regular weeks, largely driven by Thanksgiving.
2. **November and December** are the strongest months, while January has the weakest average weekly sales.
3. Store performance varies significantly, with Store 20 averaging approximately $2.11M weekly versus approximately $0.26M for Store 33.
4. Economic indicators show relatively weak linear correlations with weekly sales.
5. The 2012 data ends in October, so full-year comparisons with earlier years should be avoided.

## 💡 Business Recommendations

1. **Improve inventory and staffing planning:** Prepare for higher demand during Thanksgiving and the November–December period.
2. **Investigate sales volatility:** Analyze high-volatility stores, such as Store 35, to improve demand forecasting and replenishment.
3. **Improve low-performing store strategies:** Benchmark lower-volume stores against comparable stores before introducing local promotions.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- NumPy

## 📁 Project Structure

```text
walmart-bi-dashboard/
│
├── app.py
├── bi_logic.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── Walmart_Sales.csv
│
├── screenshots/
│   ├── dashboard.png
│   ├── sales-trend.png
│   └── store-comparison.png
│
└── .streamlit/
    └── config.toml
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd walmart-bi-dashboard
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the environment

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. Run the dashboard

```powershell
python -m streamlit run app.py
```

The dashboard will open locally in your browser.

## ☁️ Deployment

The dashboard is deployed using [Streamlit Community Cloud](https://share.streamlit.io/).

To deploy:

1. Push the project to GitHub.
2. Sign in to Streamlit Community Cloud.
3. Select the GitHub repository.
4. Choose the `main` branch.
5. Set the main file path to `app.py`.
6. Deploy the application.

---
  
**Dashboard:** Walmart Executive BI Dashboard

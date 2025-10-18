# 🛍️ E-Commerce Sales Analysis (2022-2025)

> **A comprehensive data analytics portfolio project analyzing 12,575 e-commerce transactions to uncover revenue drivers, seasonal patterns, and strategic growth opportunities.**

![Project Banner](visualization/category_performance.png)

---

## 📊 Project Overview

This project demonstrates **end-to-end data analysis capabilities** by examining 3+ years of e-commerce transaction data across 8 product categories. The analysis reveals key business insights about customer behavior, sales trends, and operational efficiency.

**Project Type:** Data Analytics Portfolio Project  
**Domain:** E-Commerce  
**Analysis Period:** 2022-2025  
**Dataset Size:** 12,575 transactions across 8 product categories

### 🎯 Key Findings

| Metric | Finding | Business Impact |
|--------|---------|-----------------|
| **Total Revenue** | ₹1,552,071 | Baseline performance established |
| **Top Category** | Butchers (₹39,221) | Focus inventory & marketing here |
| **Peak Months** | April, July, October | Plan seasonal campaigns |
| **Payment Mix** | Cash (34%), Digital (33%), Credit (33%) | Support all payment methods equally |
| **Channel** | Online dominates | Strengthen e-commerce infrastructure |

---

## 🛠️ Tools & Technologies

- **Python 3.x** - Primary programming language
- **pandas** - Data manipulation and cleaning
- **numpy** - Numerical computations
- **matplotlib** - Data visualization
- **seaborn** - Statistical graphics
- **Jupyter Notebook** - Interactive development

---

## 📁 Project Structure

```
ecommerce-sales-analysis/
│
├── data/
│   ├── raw/                    # Original dataset
│   └── processed/              # Cleaned data
│
├── notebooks/
│   └── EDA.ipynb              # Main analysis notebook
│
├── src/
│   ├── data_cleaning.py       # Data preprocessing functions
│   ├── visualization.py       # Plotting functions
│   └── utils.py               # Helper utilities
│
├── visualization/              # Saved charts and plots
│   ├── category_performance.png
│   ├── monthly_trends.png
│   ├── payment_methods.png
│   ├── location_comparison.png
│   └── discount_impact.png
│
├── reports/
│   └── eda_report.html        # Exported notebook
│
├── README.md                   # Project documentation
├── requirements.txt            # Python dependencies
└── .gitignore                  # Git ignore file
```

---

## 📈 Key Insights

### 1. Revenue Distribution
- **Top 3 Categories**: Butchers, Electric Household Essentials, Furniture
- These 3 categories alone represent **38% of total revenue**

### 2. Seasonal Patterns
- Clear spikes in **Q2, Q3, and Q4**
- Sales increase by **20-30%** during peak months
- Identified: April, July, October as high-demand periods

### 3. Customer Behavior
- **Payment flexibility** is critical - nearly equal distribution across all methods
- **Online channel** dominates transaction volume
- **Wednesday and Sunday** show highest activity

### 4. Discount Strategy
- Discount application shows mixed results
- Opportunity for **A/B testing** to optimize discount effectiveness

---

## 💡 Strategic Recommendations

### 1. Inventory Optimization
- Increase stock for top 3 categories by **25%** before peak months
- **Implementation**: Start buildup 4 weeks before Q2, Q3, Q4

### 2. Seasonal Marketing
- Launch targeted campaigns in **April, July, October**
- Allocate **30% of annual marketing budget** to these periods

### 3. Payment Infrastructure
- Maintain equal support for all three payment methods
- **Why**: 33-34% split indicates strong customer preference diversity

### 4. Discount Testing
- Run **A/B tests** to find optimal discount levels
- Compare 10%, 15%, and no-discount groups

### 5. Online Experience
- Invest in website speed and mobile optimization
- **Justification**: Online channel handles majority of transactions

---

## 📊 Sample Visualizations

### Revenue by Category
![Category Performance](visualization/category_performance.png)

### Monthly Sales Trends
![Sales Trends](visualization/monthly_trends.png)

### Payment Method Distribution
![Payment Methods](visualization/payment_methods.png)

---

## 🚀 Installation & Usage

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Jupyter Notebook
- Git (for cloning the repository)

### Step 1: Clone the Repository
```bash
git clone https://github.com/axaymathukiya27/ecommerce-sales-analysis.git
cd ecommerce-sales-analysis
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Launch Jupyter Notebook
```bash
jupyter notebook
```

### Step 5: Open and Run the Analysis
1. In the Jupyter interface, navigate to `notebooks/`
2. Open `EDA.ipynb`
3. Run cells sequentially using `Shift + Enter` or click "Run All" from the menu
4. All visualizations will be generated automatically

### Step 6: View Saved Visualizations
- Check the `visualization/` folder for all exported charts
- Open `reports/eda_report.html` in your browser for a static report

---

## 📝 Skills Demonstrated

### Data Wrangling
- Handling missing data (imputation strategies)
- Data type conversions and standardization
- Feature engineering for temporal analysis

### Exploratory Data Analysis
- Univariate analysis (distributions, frequencies)
- Bivariate analysis (relationships between variables)
- Temporal trend analysis (seasonality, patterns)

### Data Visualization
- Category performance analysis
- Time-series visualization
- Distribution analysis
- Comparative analysis

### Business Intelligence
- Translating data insights into business recommendations
- ROI-focused strategic planning
- Stakeholder-ready reporting

### Software Engineering
- Modular code design (separate `.py` files)
- Function-based architecture for clean notebooks
- Code documentation and commenting
- Version control with Git

---

## 🎓 Key Learnings

### Technical Skills
- Advanced pandas operations for data manipulation
- Matplotlib/seaborn for professional visualizations
- Writing modular, reusable Python functions
- Jupyter notebook best practices

### Business Skills
- Understanding e-commerce business models
- Identifying actionable insights from data
- Communicating technical findings to non-technical stakeholders
- Strategic thinking and prioritization

---

## 📉 Limitations & Future Work

### Current Limitations
1. **No customer demographics** (age, gender, location details)
2. **No marketing campaign data** (cannot measure ROI)
3. **No cost data** (COGS) - revenue-only analysis
4. **Limited time period** (3 years of data)

### Proposed Future Enhancements

#### Phase 1: Advanced Analytics
- Customer Lifetime Value (CLV) modeling
- Market Basket Analysis (product associations)
- Predictive sales forecasting (ARIMA, Prophet)
- Customer churn prediction

#### Phase 2: Machine Learning
- Customer segmentation (K-means clustering)
- Price optimization algorithms
- Personalized recommendation engine
- Anomaly detection for fraud prevention

#### Phase 3: Interactive Dashboards
- Real-time sales monitoring (Tableau/Power BI)
- Automated weekly/monthly reporting
- Executive KPI dashboard

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/axaymathukiya27/ecommerce-sales-analysis/issues).

---

## 📧 Contact

**Axay Mathukiya**  
🎓 Aspiring Data Analyst | Freelancer  
📍 Rajkot, Gujarat, India

**Get in Touch:**
- 📧 Email: [axaymathukiya27@gmail.com](mailto:axaymathukiya27@gmail.com)
- 💼 LinkedIn: [linkedin.com/in/axay-mathukiya-a6989b308](https://linkedin.com/in/axay-mathukiya-a6989b308)
- 🐙 GitHub: [github.com/axaymathukiya27](https://github.com/axaymathukiya27)
- 💻 Portfolio: [Add your portfolio link here if you have one]

**Open to:**
- Freelance data analytics projects
- Collaboration on interesting datasets
- Entry-level data analyst opportunities

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙏 Acknowledgments

- Dataset inspiration from e-commerce analytics research
- Special thanks to the data analytics community for resources and guidance
- Built as part of my data analytics portfolio journey

---

## ⭐ Show Your Support

If you found this project helpful or interesting:
- ⭐ Give it a star on GitHub
- 🍴 Fork it for your own learning
- 📢 Share it with others who might benefit
- 💬 Provide feedback or suggestions

---

**Last Updated:** October 2025
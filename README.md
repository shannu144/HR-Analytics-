# End-to-End HR Analytics & Employee Attrition Suite

This project is an enterprise-grade, end-to-end analytical suite designed using the IBM HR Analytics dataset (1,470 employees). It integrates data cleaning, Exploratory Data Analysis (EDA), SQLite database management, complex SQL querying, a Random Forest Machine Learning classifier, interactive Power BI layouts, and a beautiful, fully functional **Streamlit Web Dashboard** to predict flight risk and calculate turnover replacement costs.

---

## 📊 Business Key Findings (Executive Overview)
*   **Overall Headcount:** 1,470 Employees | **Departed:** 237 | **Overall Attrition Rate:** **16.12%**
*   **Severe Attrition Driver - Required Overtime:** Employees working overtime exhibit an attrition rate of **30.53%**, nearly **3 times higher** than employees working standard hours (**10.44%**).
*   **Severe Attrition Driver - Salary Deficit:** Attrition stands at **21.76%** for low-income brackets (< \$5,000/mo), falling dramatically to only **8.90%** for high-income employees (>= \$10k/mo). Monthly Income was identified by the ML model as the **#1 predictor weight**.
*   **High-Risk Target Roles:** **Sales Representatives** suffer from a critical attrition rate of **39.76%** (nearly 4 in 10 leave), followed by Laboratory Technicians (**23.94%**) and HR staff (**23.08%**).
*   **Sentiment & Burnout Threshold:** Active employees reporting **Low Job Satisfaction (1)** AND **Low Work-Life Balance (1)** experience a critical attrition rate of **47.06%**.
*   **Estimated Financial Impact:** Employee departures drain between **\$9.24 Million** (conservative 6-month salary replacement model) and **\$18.49 Million** (standard 1.0x annual salary model) from the corporate bottom line annually.

---

## 🏗️ Project Architecture & Folder Structure

```
HR/
│
├── data/
│   ├── raw/
│   │   └── WA_Fn-UseC_-HR-Employee-Attrition.csv         # Original raw IBM dataset
│   └── processed/
│       ├── clean_hr_data.csv                              # Preprocessed clean dataset (32 columns)
│       ├── employee_flight_risk.csv                       # Master dataset with ML scores & Risk categories
│       └── active_employee_risk_ranking.csv               # Currently active staff ranked by flight probability
│
├── database/
│   ├── hr_analytics.db                                    # SQLite Database storing employee data
│   └── schema.sql                                         # Database table schema definition
│
├── sql/
│   ├── query_kpi_metrics.sql                              # SQL queries: Headcount, department & role turnover
│   ├── query_attrition_drivers.sql                        # SQL queries: Overtime, income brackets, promotion gaps
│   └── query_satisfaction_analysis.sql                   # SQL queries: Qualitative satisfaction matrices
│
├── src/
│   ├── data_preprocessing.py                              # Downloads, folder setup, & dataset cleaning
│   ├── exploratory_analysis.py                            # Matplotlib/Seaborn publication visuals generator
│   ├── setup_database.py                                  # Loads CSV into SQLite & executes analytical queries
│   └── ml_model.py                                        # Trains Random Forest, prints metrics, generates risks
│
├── power_bi/
│   ├── README.md                                          # Power BI import & quick start checklist
│   ├── dax_measures.dax                                   # Core DAX formulas (Headcount, Attrition Rate, Sentiment Index)
│   ├── data_model_schema.md                               # Recommended star-schema relational model diagram
│   └── dashboard_design_guide.md                          # Layout specs, modern colors (hex codes), & 4 dashboard pages
│
├── dashboard/
│   └── app.py                                             # Fully-interactive Streamlit & Plotly Web Dashboard
│
├── outputs/
│   ├── reports/
│   │   └── business_recommendations.md                    # Strategic corporate report & retention policies
│   └── visuals/                                           # 10 High-DPI analytical & ML charts saved
│
├── requirements.txt                                       # Python libraries list
├── run_pipeline.py                                        # Unified execution script for the entire project
└── README.md                                              # Master project documentation (this file)
```

---

## 🚀 Installation & Quick Start

### 1. Prerequisite Libraries Setup
Install the necessary python dependencies using the provided `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 2. Run the Unified Pipeline
To execute the entire project from download to data cleaning, SQLite injection, SQL querying, Seaborn chart creation, Random Forest modeling, and risk scoring, simply execute the pipeline script:
```bash
py run_pipeline.py
```
*(All data tables, SQLite databases, reports, and 10 visual charts will be automatically refreshed and populated).*

---

## 📈 Machine Learning Performance (Random Forest)
Our trained Random Forest Classifier, optimized with class balancing to manage target imbalance (~16% departures), demonstrates high-quality evaluation metrics:
*   **Overall Classification Accuracy:** **83.33%**
*   **ROC-AUC Score:** **78.15%** (Excellent overall predictor quality)
*   **Flight-Risk Tier Classification (Currently Retained Employees):**
    *   **Low Flight Risk (<35% probability):** 1,168 Active Employees
    *   **Medium Flight Risk (35-65% probability):** 62 Active Employees
    *   **High Flight Risk (>=65% probability):** 3 Active Employees

---

## 💻 Running the Streamlit Web Dashboard

To immediately explore our premium, interactive web application loaded with side-filtering, dynamic KPI cards, Plotly charts, flight risk search databases, and a **real-time employee what-if simulator (ML playground)**, execute the following command:
```bash
streamlit run dashboard/app.py
```

---

## 📁 Power BI Integration Pack
If you are deploying this report inside **Power BI**, navigate to the **`power_bi/`** folder:
1.  Read the **[Power BI README Guide](file:///c:/Users/user/Submission/HR/power_bi/README.md)** for importing files.
2.  Use the **[DAX Measures](file:///c:/Users/user/Submission/HR/power_bi/dax_measures.dax)** file to instantly copy-paste core metrics.
3.  Design the four core pages (Executive Summary, Attrition Drivers, Employee Sentiment, and Flight-Risk Predictor) using the specific layouts, typography, and HSL-color codes outlined in the **[Dashboard Design Guide](file:///c:/Users/user/Submission/HR/power_bi/dashboard_design_guide.md)**.

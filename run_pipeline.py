# Unified HR Analytics & Employee Attrition Pipeline
import os
import sys
import subprocess
import time

def print_header(title):
    print("\n" + "="*70)
    print(f" {title.upper()} ")
    print("="*70)

def run_script(script_name):
    """Run a python script using the local python/py environment."""
    # We detected 'py' is the launcher for Python 3.12 on this Windows system
    cmd = ["py", script_name]
    print(f"Executing: {' '.join(cmd)}...")
    start_time = time.time()
    
    try:
        result = subprocess.run(
            cmd, 
            capture_output=True, 
            text=True, 
            check=True
        )
        duration = time.time() - start_time
        print(result.stdout)
        print(f"[SUCCESS] {script_name} completed in {duration:.2f} seconds.")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Error executing {script_name}:")
        print(e.stderr)
        print(e.stdout)
        return False

def main():
    print_header("Corporate HR Analytics Pipeline System")
    print("Starting full pipeline process...")
    
    # Step 1: Preprocessing & Data Cleaning
    print_header("Step 1: Data Acquisition & Preprocessing")
    if not run_script("src/data_preprocessing.py"):
        print("Pipeline aborted due to errors in preprocessing.")
        sys.exit(1)
        
    # Step 2: Exploratory Data Analysis (EDA) Visualizations
    print_header("Step 2: EDA Visualization Generator")
    if not run_script("src/exploratory_analysis.py"):
        print("Pipeline aborted due to errors in EDA generation.")
        sys.exit(1)
        
    # Step 3: SQLite Database Setup & SQL Analysis
    print_header("Step 3: SQLite DB Setup & SQL Analysis Queries")
    if not run_script("src/setup_database.py"):
        print("Pipeline aborted due to errors in SQL database injection.")
        sys.exit(1)
        
    # Step 4: Machine Learning Classifier & Flight-Risk Scoring
    print_header("Step 4: ML Classifier Pipeline & Flight Risk Score Generation")
    if not run_script("src/ml_model.py"):
        print("Pipeline aborted due to errors in ML modeling.")
        sys.exit(1)
        
    print_header("Pipeline Success Status Summary")
    print("[DONE] All steps of the HR Attrition Analytics pipeline completed successfully!")
    print("\nGenerated Project Assets Summary:")
    print("  - Data Sources:")
    print("    - Clean CSV: data/processed/clean_hr_data.csv")
    print("    - Active Risk Score Table: data/processed/active_employee_risk_ranking.csv")
    print("    - Master Flight Risk Database: data/processed/employee_flight_risk.csv")
    print("  - Database Store:")
    print("    - SQLite Analytical Database: database/hr_analytics.db")
    print("  - Analytical SQL Scripts:")
    print("    - sql/query_kpi_metrics.sql, query_attrition_drivers.sql, query_satisfaction_analysis.sql")
    print("  - Publication-Grade Visualizations (outputs/visuals/):")
    print("    - 01_overall_attrition.png, 02_overtime_vs_attrition.png, 03_age_distribution.png")
    print("    - 04_job_satisfaction_vs_attrition.png, 05_income_by_role.png, 06_promotion_gap_vs_attrition.png")
    print("    - 07_correlation_heatmap.png, 08_confusion_matrix.png, 09_roc_curve.png, 10_feature_importances.png")
    print("  - Power BI Integration Package (power_bi/):")
    print("    - dax_measures.dax, data_model_schema.md, dashboard_design_guide.md, README.md")
    print("  - Interactive Web Application (dashboard/):")
    print("    - app.py (Run locally using: streamlit run dashboard/app.py)")
    print("  - Strategic Corporate Report (outputs/reports/):")
    print("    - business_recommendations.md")
    print("="*70 + "\n")

if __name__ == "__main__":
    main()

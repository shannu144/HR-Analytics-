import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def set_visual_style():
    """Configure modern, aesthetic styling for all plots."""
    # Use clean styles
    plt.rcParams['figure.facecolor'] = '#F9FAFB'  # Very light grey/white background
    plt.rcParams['axes.facecolor'] = '#F9FAFB'
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['font.size'] = 11
    plt.rcParams['axes.labelcolor'] = '#374151'  # Charcoal
    plt.rcParams['axes.edgecolor'] = '#E5E7EB'   # Light border
    plt.rcParams['xtick.color'] = '#4B5563'
    plt.rcParams['ytick.color'] = '#4B5563'
    plt.rcParams['grid.color'] = '#F3F4F6'
    plt.rcParams['grid.linestyle'] = '-'
    plt.rcParams['axes.titlecolor'] = '#111827'  # Deep black/grey
    plt.rcParams['axes.titlesize'] = 14
    plt.rcParams['axes.titleweight'] = 'bold'
    
    # Custom palette
    # Attrition = Yes: Coral (#EF4444), Attrition = No: Emerald (#10B981)
    return {'Yes': '#EF4444', 'No': '#10B981'}

def load_data():
    path = "data/processed/clean_hr_data.csv"
    if not os.path.exists(path):
        raise FileNotFoundError(f"Cleaned dataset not found at {path}. Run data_preprocessing.py first.")
    return pd.read_csv(path)

def generate_eda_visualizations():
    """Generate and save publication-grade EDA plots."""
    print("Generating EDA visualizations...")
    df = load_data()
    palette_dict = set_visual_style()
    os.makedirs("outputs/visuals", exist_ok=True)
    
    # Calculate Attrition Rate
    attrition_counts = df['Attrition'].value_counts()
    attrition_rate = (attrition_counts.get('Yes', 0) / len(df)) * 100
    
    # Plot 1: Attrition Pie Chart (Overall Rate)
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(
        [attrition_counts.get('No', 0), attrition_counts.get('Yes', 0)],
        labels=['Retained', 'Departed'],
        colors=[palette_dict['No'], palette_dict['Yes']],
        autopct='%1.1f%%',
        startangle=90,
        explode=(0, 0.1),
        textprops={'fontsize': 12, 'weight': 'bold', 'color': '#1F2937'},
        wedgeprops={'edgecolor': 'white', 'linewidth': 2}
    )
    ax.set_title(f"Overall Employee Attrition Rate ({attrition_rate:.1f}%)", pad=20)
    plt.tight_layout()
    plt.savefig("outputs/visuals/01_overall_attrition.png", dpi=150)
    plt.close()
    
    # Plot 2: Overtime vs Attrition (Stacked Percentage Bar Chart)
    # This shows if overtime is a major attrition driver
    ot_attrition = pd.crosstab(df['OverTime'], df['Attrition'], normalize='index') * 100
    fig, ax = plt.subplots(figsize=(7, 5))
    ot_attrition.plot(
        kind='bar',
        stacked=True,
        color=[palette_dict['No'], palette_dict['Yes']],
        ax=ax,
        width=0.5,
        edgecolor='white',
        linewidth=1
    )
    ax.set_title("Attrition Rate by Overtime Work Status")
    ax.set_xlabel("Required Overtime")
    ax.set_ylabel("Percentage (%)")
    ax.set_xticklabels(ax.get_xticklabels(), rotation=0)
    ax.legend(["Retained", "Departed"], loc='upper right', frameon=True, facecolor='white', edgecolor='none')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # Annotate bars
    for p in ax.patches:
        width, height = p.get_width(), p.get_height()
        x, y = p.get_xy()
        if height > 5:  # Only label if segment is big enough
            ax.annotate(f'{height:.1f}%', (x + width/2, y + height/2), 
                        ha='center', va='center', color='white', fontweight='bold', fontsize=10)
            
    plt.tight_layout()
    plt.savefig("outputs/visuals/02_overtime_vs_attrition.png", dpi=150)
    plt.close()

    # Plot 3: Age Distribution by Attrition (KDE Plot)
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.kdeplot(
        data=df[df['Attrition'] == 'No'], x='Age', 
        fill=True, color=palette_dict['No'], label='Retained', alpha=0.4, linewidth=2, ax=ax
    )
    sns.kdeplot(
        data=df[df['Attrition'] == 'Yes'], x='Age', 
        fill=True, color=palette_dict['Yes'], label='Departed', alpha=0.4, linewidth=2, ax=ax
    )
    ax.set_title("Age Distribution of Retained vs. Departed Employees")
    ax.set_xlabel("Age (Years)")
    ax.set_ylabel("Density")
    ax.legend(frameon=True, facecolor='white', edgecolor='none')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    plt.savefig("outputs/visuals/03_age_distribution.png", dpi=150)
    plt.close()

    # Plot 4: Job Satisfaction & Work-Life Balance vs Attrition
    # Let's see Attrition Rate by Job Satisfaction (1-Low to 4-Very High)
    js_attrition = pd.crosstab(df['JobSatisfaction'], df['Attrition'], normalize='index') * 100
    fig, ax = plt.subplots(figsize=(8, 5))
    js_attrition.plot(
        kind='bar',
        color=[palette_dict['No'], palette_dict['Yes']],
        ax=ax,
        width=0.7,
        edgecolor='white',
        linewidth=1
    )
    ax.set_title("Attrition Rate by Job Satisfaction Level")
    ax.set_xlabel("Job Satisfaction (1 = Low, 4 = Very High)")
    ax.set_ylabel("Percentage (%)")
    ax.set_xticklabels(["1 - Low", "2 - Medium", "3 - High", "4 - Very High"], rotation=0)
    ax.legend(["Retained", "Departed"], loc='upper right', frameon=True, facecolor='white')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # Add values on top of the departed (Yes) bars
    for i in range(len(js_attrition)):
        val = js_attrition.iloc[i]['Yes']
        ax.annotate(f'{val:.1f}% Attrition', 
                    xy=(i + 0.18, val + 2), 
                    ha='center', va='bottom', color=palette_dict['Yes'], fontweight='bold', fontsize=9)
        
    plt.tight_layout()
    plt.savefig("outputs/visuals/04_job_satisfaction_vs_attrition.png", dpi=150)
    plt.close()

    # Plot 5: Monthly Income by Job Role and Attrition (Box plot)
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.boxplot(
        data=df, x='JobRole', y='MonthlyIncome', hue='Attrition',
        palette=[palette_dict['No'], palette_dict['Yes']], ax=ax,
        width=0.6, fliersize=2
    )
    ax.set_title("Monthly Income Distribution by Job Role & Attrition Status")
    ax.set_xlabel("Job Role")
    ax.set_ylabel("Monthly Income ($)")
    ax.set_xticklabels(ax.get_xticklabels(), rotation=30, ha='right')
    ax.legend(title="Attrition", frameon=True, facecolor='white')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    plt.savefig("outputs/visuals/05_income_by_role.png", dpi=150)
    plt.close()

    # Plot 6: Years Since Last Promotion vs Attrition (Attrition Rate)
    # Group by years since last promotion
    promo_attrition = pd.crosstab(df['YearsSinceLastPromotion'], df['Attrition'], normalize='index') * 100
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.lineplot(
        x=promo_attrition.index, y=promo_attrition['Yes'], 
        color=palette_dict['Yes'], marker='o', linewidth=3, markersize=8, ax=ax
    )
    ax.set_title("Attrition Rate Trend by Years Since Last Promotion")
    ax.set_xlabel("Years Since Last Promotion")
    ax.set_ylabel("Attrition Rate (%)")
    ax.set_xticks(range(0, 16))
    ax.grid(True, axis='y', alpha=0.3)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    plt.savefig("outputs/visuals/06_promotion_gap_vs_attrition.png", dpi=150)
    plt.close()

    # Plot 7: Heatmap of Numeric Correlations
    numeric_cols = [
        'Age', 'DailyRate', 'DistanceFromHome', 'Education', 'EnvironmentSatisfaction',
        'HourlyRate', 'JobInvolvement', 'JobLevel', 'JobSatisfaction', 'MonthlyIncome',
        'MonthlyRate', 'NumCompaniesWorked', 'PercentSalaryHike', 'PerformanceRating',
        'RelationshipSatisfaction', 'StockOptionLevel', 'TotalWorkingYears',
        'TrainingTimesLastYear', 'WorkLifeBalance', 'YearsAtCompany',
        'YearsInCurrentRole', 'YearsSinceLastPromotion', 'YearsWithCurrManager'
    ]
    # Filter only columns present in df
    numeric_cols = [c for c in numeric_cols if c in df.columns]
    
    corr_matrix = df[numeric_cols].corr()
    
    fig, ax = plt.subplots(figsize=(12, 10))
    # Draw heatmap with nice custom diverging palette
    sns.heatmap(
        corr_matrix, 
        cmap='coolwarm', 
        vmin=-1, vmax=1, center=0,
        square=True, linewidths=.5, cbar_kws={"shrink": .8},
        ax=ax,
        xticklabels=True, yticklabels=True
    )
    ax.set_title("Correlation Heatmap of Employee Metrics", pad=20)
    plt.xticks(rotation=45, ha='right', fontsize=9)
    plt.yticks(fontsize=9)
    plt.tight_layout()
    plt.savefig("outputs/visuals/07_correlation_heatmap.png", dpi=150)
    plt.close()

    print("All EDA charts successfully generated and saved to 'outputs/visuals/'.")

if __name__ == "__main__":
    generate_eda_visualizations()

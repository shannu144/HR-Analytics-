import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, roc_curve, confusion_matrix, classification_report
)

def prepare_data():
    """Load cleaned dataset and prepare features for ML model."""
    path = "data/processed/clean_hr_data.csv"
    if not os.path.exists(path):
        raise FileNotFoundError(f"Cleaned dataset not found at {path}. Run data_preprocessing.py first.")
    
    df = pd.read_csv(path)
    
    # Backup original dataframe for mapping predictions back
    df_original = df.copy()
    
    # Encode target variable
    df['Target'] = df['Attrition'].map({'Yes': 1, 'No': 0})
    
    # Drop irrelevant or target columns
    # We drop EmployeeNumber from features but will keep it to align predictions
    X_raw = df.drop(columns=['Attrition', 'Target', 'EmployeeNumber'])
    y = df['Target']
    
    # Identify categorical columns to encode
    categorical_cols = X_raw.select_dtypes(include=['object']).columns.tolist()
    print(f"Categorical features for encoding: {categorical_cols}")
    
    # One-hot encode categorical features
    X = pd.get_dummies(X_raw, columns=categorical_cols, drop_first=True)
    
    return df_original, X, y

def train_and_evaluate_model():
    """Train Random Forest Classifier and generate evaluation metrics/plots."""
    print("Training Machine Learning Model (Random Forest Classifier)...")
    df_original, X, y = prepare_data()
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    
    print(f"Training set size: {X_train.shape[0]} rows, {X_train.shape[1]} features")
    print(f"Test set size: {X_test.shape[0]} rows")
    
    # Random Forest with class weighting to handle target imbalance
    rf_model = RandomForestClassifier(
        n_estimators=250,
        max_depth=9,
        min_samples_split=5,
        min_samples_leaf=2,
        class_weight='balanced',
        random_state=42,
        n_jobs=-1
    )
    
    rf_model.fit(X_train, y_train)
    
    # Predictions
    y_pred = rf_model.predict(X_test)
    y_prob = rf_model.predict_proba(X_test)[:, 1]
    
    # Calculate metrics
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    auc = roc_auc_score(y_test, y_prob)
    
    print("\n" + "="*40)
    print(" MODEL PERFORMANCE EVALUATION METRICS ")
    print("="*40)
    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}  (Ability to avoid false alarms)")
    print(f"Recall:    {recall:.4f}     (Ability to catch employees who will leave)")
    print(f"F1-Score:  {f1:.4f}     (Harmonic mean of Precision & Recall)")
    print(f"ROC-AUC:   {auc:.4f}    (Overall classifier quality)")
    print("="*40)
    
    print("\nDetailed Classification Report:")
    print(classification_report(y_test, y_pred, target_names=['Retained', 'Departed']))
    
    # Create evaluation visuals folder
    os.makedirs("outputs/visuals", exist_ok=True)
    
    # Visual 1: Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    plt.figure(figsize=(6, 5))
    sns.heatmap(
        cm, annot=True, fmt='d', cmap='Blues', 
        xticklabels=['Retained (No)', 'Departed (Yes)'], 
        yticklabels=['Retained (No)', 'Departed (Yes)'],
        cbar=False, annot_kws={'fontsize': 14, 'weight': 'bold'}
    )
    plt.title("Confusion Matrix: Employee Attrition", pad=15, fontsize=12, fontweight='bold')
    plt.xlabel("Predicted Status", fontsize=11)
    plt.ylabel("Actual Status", fontsize=11)
    plt.tight_layout()
    plt.savefig("outputs/visuals/08_confusion_matrix.png", dpi=150)
    plt.close()
    
    # Visual 2: ROC Curve
    fpr, tpr, thresholds = roc_curve(y_test, y_prob)
    plt.figure(figsize=(7, 5))
    plt.plot(fpr, tpr, color='#EF4444', lw=3, label=f'Random Forest (AUC = {auc:.3f})')
    plt.plot([0, 1], [0, 1], color='#6B7280', lw=1.5, linestyle='--')
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.xlabel('False Positive Rate (1 - Specificity)', fontsize=11)
    plt.ylabel('True Positive Rate (Sensitivity / Recall)', fontsize=11)
    plt.title('Receiver Operating Characteristic (ROC) Curve', pad=15, fontsize=12, fontweight='bold')
    plt.legend(loc="lower right", frameon=True, facecolor='white')
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.tight_layout()
    plt.savefig("outputs/visuals/09_roc_curve.png", dpi=150)
    plt.close()
    
    # Visual 3: Feature Importances
    importances = rf_model.feature_importances_
    feature_names = X.columns
    forest_importances = pd.Series(importances, index=feature_names)
    top_features = forest_importances.sort_values(ascending=False).head(15)
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x=top_features.values, y=top_features.index, palette='viridis')
    plt.title("Top 15 Most Important Predictors of Employee Attrition", pad=15, fontsize=12, fontweight='bold')
    plt.xlabel("Mean Decrease in Impurity (Feature Importance Score)", fontsize=11)
    plt.ylabel("Dataset Features", fontsize=11)
    plt.tight_layout()
    plt.savefig("outputs/visuals/10_feature_importances.png", dpi=150)
    plt.close()
    
    # 4. Generate Flight Risk Scores for ALL active employees
    print("\nGenerating individual Flight-Risk scores...")
    
    # Use full X for making corporate predictions
    full_probs = rf_model.predict_proba(X)[:, 1]
    
    # Add risk columns to our original dataset
    df_original['FlightRiskScore'] = np.round(full_probs, 4)
    
    # Assign Risk Categories
    # Low: < 0.35, Medium: 0.35 - 0.65, High: >= 0.65
    def categorize_risk(prob):
        if prob < 0.35:
            return 'Low'
        elif prob < 0.65:
            return 'Medium'
        else:
            return 'High'
            
    df_original['FlightRiskCategory'] = df_original['FlightRiskScore'].apply(categorize_risk)
    
    # Export full dataset with risks
    risk_output_path = "data/processed/employee_flight_risk.csv"
    df_original.to_csv(risk_output_path, index=False)
    print(f"Flight-Risk database successfully written to {risk_output_path} (Shape: {df_original.shape})")
    
    # Display high risk summary count
    print("\nFlight Risk Category Distribution for Active Employees:")
    active_employees = df_original[df_original['Attrition'] == 'No']
    print(active_employees['FlightRiskCategory'].value_counts())
    
    # Save a separate active employees flight risk score file
    active_risk = active_employees[['EmployeeNumber', 'Age', 'Department', 'JobRole', 'MonthlyIncome', 'OverTime', 'YearsSinceLastPromotion', 'FlightRiskScore', 'FlightRiskCategory']].copy()
    active_risk = active_risk.sort_values(by='FlightRiskScore', ascending=False)
    active_risk_path = "data/processed/active_employee_risk_ranking.csv"
    active_risk.to_csv(active_risk_path, index=False)
    print(f"Active risk-ranking list successfully written to {active_risk_path} (Shape: {active_risk.shape})")

if __name__ == "__main__":
    train_and_evaluate_model()

import os
import pandas as pd
import requests

def setup_directories():
    """Create project directories if they don't exist."""
    dirs = [
        "data/raw",
        "data/processed",
        "database",
        "sql",
        "src",
        "power_bi",
        "dashboard",
        "outputs/reports",
        "outputs/visuals"
    ]
    for d in dirs:
        os.makedirs(d, exist_ok=True)
    print("Project directory structure verified/created.")

def download_dataset():
    """Download the IBM HR Attrition dataset from public raw GitHub URL."""
    url = "https://raw.githubusercontent.com/nelson-wu/employee-attrition-ml/master/WA_Fn-UseC_-HR-Employee-Attrition.csv"
    raw_path = "data/raw/WA_Fn-UseC_-HR-Employee-Attrition.csv"
    
    if not os.path.exists(raw_path):
        print(f"Downloading raw dataset from {url}...")
        response = requests.get(url)
        if response.status_code == 200:
            with open(raw_path, 'wb') as f:
                f.write(response.content)
            print("Download complete.")
        else:
            raise Exception(f"Failed to download dataset. Status code: {response.status_code}")
    else:
        print("Raw dataset already exists locally.")
    return raw_path

def clean_data(raw_path):
    """Load, clean, and preprocess the dataset."""
    print("Loading dataset for cleaning...")
    df = pd.read_csv(raw_path)
    
    print(f"Original shape: {df.shape}")
    
    # 1. Check for duplicates
    duplicates = df.duplicated().sum()
    print(f"Number of duplicate rows: {duplicates}")
    if duplicates > 0:
        df = df.drop_duplicates()
        print("Duplicates dropped.")
        
    # 2. Check for missing values
    missing = df.isnull().sum().sum()
    print(f"Number of missing values: {missing}")
    
    # 3. Identify and drop invariant columns (columns with only 1 unique value)
    invariant_cols = [col for col in df.columns if df[col].nunique() <= 1]
    print(f"Dropping invariant columns: {invariant_cols}")
    # Typically: ['EmployeeCount', 'Over18', 'StandardHours']
    df = df.drop(columns=invariant_cols)
    
    # 4. Standardize column names (camel_case or snake_case for easy SQL/coding)
    # Let's keep them readable but clean
    # The columns are PascalCase. We will keep them as is or map them, but keeping them as is (with normal cleaning) makes it highly compatible with standard IBM templates.
    # Let's strip whitespace and verify values.
    
    # Let's do some consistency checks
    # Attrition should be Yes/No
    assert df['Attrition'].isin(['Yes', 'No']).all(), "Attrition contains unexpected values"
    
    # Save clean dataset
    processed_path = "data/processed/clean_hr_data.csv"
    df.to_csv(processed_path, index=False)
    print(f"Cleaned dataset saved to {processed_path}. Shape: {df.shape}")
    return df

if __name__ == "__main__":
    setup_directories()
    raw_p = download_dataset()
    clean_data(raw_p)

import os
import sqlite3
import pandas as pd

def setup_sqlite_db():
    csv_path = "data/processed/clean_hr_data.csv"
    db_path = "database/hr_analytics.db"
    schema_path = "database/schema.sql"
    
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Cleaned dataset not found at {csv_path}. Run data_preprocessing.py first.")
        
    print(f"Connecting to SQLite database at {db_path}...")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 1. Execute Schema Script
    print(f"Executing schema script {schema_path}...")
    with open(schema_path, 'r') as f:
        schema_sql = f.read()
    cursor.executescript(schema_sql)
    conn.commit()
    print("Database schema created.")
    
    # 2. Insert cleaned data from CSV
    print(f"Loading data from {csv_path}...")
    df = pd.read_csv(csv_path)
    
    # SQLite table name matches the one in schema
    table_name = "employee_attrition"
    
    # Insert data using Pandas to_sql
    # Since table is already created by schema, we use if_exists='append'
    df.to_sql(table_name, conn, if_exists='append', index=False)
    print(f"Successfully inserted {len(df)} records into '{table_name}' table.")
    
    # Verify row count
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    count = cursor.fetchone()[0]
    print(f"Verified row count in SQLite: {count}")
    
    # 3. Execute and display queries to verify
    run_and_display_sql_files(conn)
    
    conn.close()
    print("Database connection closed.")

def run_and_display_sql_files(conn):
    """Read sql query files, execute them, and print results."""
    sql_files = [
        ("Core KPIs", "sql/query_kpi_metrics.sql"),
        ("Attrition Drivers", "sql/query_attrition_drivers.sql"),
        ("Satisfaction Analysis", "sql/query_satisfaction_analysis.sql")
    ]
    
    for title, filepath in sql_files:
        print("\n" + "="*50)
        print(f" EXECUTION: {title} ({filepath}) ")
        print("="*50)
        
        with open(filepath, 'r') as f:
            content = f.read()
            
        # Split sql queries by semicolon (ignoring comments)
        queries = []
        current_query = []
        for line in content.split('\n'):
            if line.strip().startswith('--') or not line.strip():
                continue
            current_query.append(line)
            if ';' in line:
                queries.append('\n'.join(current_query))
                current_query = []
                
        for i, q in enumerate(queries, 1):
            print(f"\nQuery {i}:")
            # Extract comment above query if any
            print("-" * 30)
            try:
                df_res = pd.read_sql_query(q, conn)
                print(df_res.to_string(index=False))
            except Exception as e:
                print(f"Error running query: {e}")
                print(f"Query was:\n{q}")

if __name__ == "__main__":
    setup_sqlite_db()

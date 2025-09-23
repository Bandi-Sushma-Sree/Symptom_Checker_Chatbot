import pandas as pd
import numpy as np

def complete_dataset_analysis(file_path):
    """
    Complete dataset analysis function that provides all information about your dataset
    """
    
    # Load the dataset
    try:
        # Try reading as CSV first
        df = pd.read_csv(file_path)
        print("✅ Dataset loaded successfully as CSV")
    except:
        try:
            # Try reading as Excel if CSV fails
            df = pd.read_excel(file_path)
            print("✅ Dataset loaded successfully as Excel")
        except Exception as e:
            print(f"❌ Error loading dataset: {e}")
            return
    
    print("="*80)
    print("                    COMPLETE DATASET ANALYSIS")
    print("="*80)
    
    # 1. BASIC INFORMATION
    print("\n📊 BASIC DATASET INFORMATION")
    print("-" * 40)
    print(f"Shape (rows, columns): {df.shape}")
    print(f"Total elements: {df.size}")
    print(f"Number of dimensions: {df.ndim}")
    print(f"Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    
    # 2. COLUMN INFORMATION
    print("\n📋 COLUMN INFORMATION")
    print("-" * 40)
    print(f"Total columns: {len(df.columns)}")
    print(f"Column names: {list(df.columns)}")
    
    # 3. DATA TYPES
    print("\n🔍 DATA TYPES")
    print("-" * 40)
    print(df.dtypes)
    
    # Data type summary
    dtype_counts = df.dtypes.value_counts()
    print(f"\nData type summary:")
    for dtype, count in dtype_counts.items():
        print(f"  {dtype}: {count} columns")
    
    # 4. DETAILED INFO
    print("\n📝 DETAILED DATASET INFO")
    print("-" * 40)
    df.info()
    
    # 5. MISSING VALUES ANALYSIS
    print("\n❗ MISSING VALUES ANALYSIS")
    print("-" * 40)
    missing_values = df.isnull().sum()
    missing_percentage = (df.isnull().sum() / len(df)) * 100
    
    missing_df = pd.DataFrame({
        'Missing Count': missing_values,
        'Missing Percentage': missing_percentage
    })
    print(missing_df[missing_df['Missing Count'] > 0])
    
    total_missing = df.isnull().sum().sum()
    print(f"\nTotal missing values: {total_missing}")
    print(f"Percentage of dataset with missing values: {(total_missing/df.size)*100:.2f}%")
    
    # 6. DATA PREVIEW
    print("\n👀 DATA PREVIEW")
    print("-" * 40)
    print("First 5 rows:")
    print(df.head())
    print("\nLast 5 rows:")
    print(df.tail())
    
    # 7. STATISTICAL SUMMARY
    print("\n📈 STATISTICAL SUMMARY")
    print("-" * 40)
    print("For all columns:")
    print(df.describe(include='all'))
    
    # 8. UNIQUE VALUES ANALYSIS
    print("\n🔢 UNIQUE VALUES ANALYSIS")
    print("-" * 40)
    for col in df.columns:
        unique_count = df[col].nunique()
        unique_percentage = (unique_count / len(df)) * 100
        print(f"{col}: {unique_count} unique values ({unique_percentage:.2f}%)")
    
    # 9. CATEGORICAL COLUMNS ANALYSIS
    print("\n📊 CATEGORICAL COLUMNS ANALYSIS")
    print("-" * 40)
    categorical_cols = df.select_dtypes(include=['object']).columns
    for col in categorical_cols[:5]:  # Show first 5 categorical columns
        print(f"\n{col} - Value counts:")
        print(df[col].value_counts().head(10))
    
    # 10. NUMERICAL COLUMNS ANALYSIS
    print("\n🔢 NUMERICAL COLUMNS ANALYSIS")
    print("-" * 40)
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    if len(numerical_cols) > 0:
        print("Correlation matrix for numerical columns:")
        print(df[numerical_cols].corr())
    
    # 11. DUPLICATES ANALYSIS
    print("\n🔄 DUPLICATES ANALYSIS")
    print("-" * 40)
    duplicates = df.duplicated().sum()
    print(f"Number of duplicate rows: {duplicates}")
    print(f"Percentage of duplicates: {(duplicates/len(df))*100:.2f}%")
    
    # 12. DATASET QUALITY SCORE
    print("\n⭐ DATASET QUALITY SUMMARY")
    print("-" * 40)
    completeness = ((df.size - df.isnull().sum().sum()) / df.size) * 100
    uniqueness = (1 - (duplicates / len(df))) * 100 if len(df) > 0 else 0
    
    print(f"Data Completeness: {completeness:.2f}%")
    print(f"Data Uniqueness: {uniqueness:.2f}%")
    
    return df

# Usage example:
# Replace 'your_dataset.csv' with your actual file path
df = complete_dataset_analysis(r'C:\Users\sushu\OneDrive\Desktop\Symp_Check\Master_Medical_QA_train.csv')

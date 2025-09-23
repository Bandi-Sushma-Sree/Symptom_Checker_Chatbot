import pandas as pd
from sklearn.model_selection import train_test_split

# Load the  master medical QA dataset
df = pd.read_csv('Master_Medical_QA.csv')

# Split into train (70%), validation (15%), test (15%)
# First split: 70% train, 30% temp
train_df, temp_df = train_test_split(
    df, 
    test_size=0.3, 
    random_state=42, 
    stratify=df['type']  # Maintains proportion of each type
)

# Second split: Split temp into validation (15%) and test (15%)
val_df, test_df = train_test_split(
    temp_df, 
    test_size=0.5, 
    random_state=42, 
    stratify=temp_df['type']
)

# Save the split datasets
train_df.to_csv('Master_Medical_QA_train.csv', index=False)
val_df.to_csv('Master_Medical_QA_val.csv', index=False) 
test_df.to_csv('Master_Medical_QA_test.csv', index=False)

print(f"Training set: {len(train_df):,} rows")
print(f"Validation set: {len(val_df):,} rows") 
print(f"Test set: {len(test_df):,} rows")
print(f"Total: {len(df):,} rows")

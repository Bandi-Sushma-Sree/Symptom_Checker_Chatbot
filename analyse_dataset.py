import pandas as pd

# Load and analyze your merged dataset
df = pd.read_csv('Master_Medical_QA.csv')
print(f"Dataset shape: {df.shape}")
print(f"Type distribution:\n{df['type'].value_counts()}")
print(f"\nSample data:\n{df.sample(3)}")

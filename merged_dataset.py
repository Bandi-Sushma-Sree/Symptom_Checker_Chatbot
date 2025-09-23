
import pandas as pd

# Load processed datasets
med = pd.read_csv("MedDialog_processed.csv")
sym = pd.read_csv("SymCat_processed.csv")
icd = pd.read_csv("ICD10_processed.csv")

# Prepare MedDialog data (Patient-Doctor)
med_qa = med[["patient", "doctor"]].rename(columns={"patient": "question", "doctor": "answer"})
med_qa["type"] = "dialog"

# Prepare SymCat (Symptom-Disease) as QA
sym_qa = sym[["symptom", "disease"]].rename(columns={"symptom": "question", "disease": "answer"})
sym_qa["type"] = "symptom-disease"

# Prepare ICD10 (Code-Description) as QA
icd_qa = icd[["code", "description"]].rename(columns={"code": "question", "description": "answer"})
icd_qa["type"] = "icd10"

# Concatenate all
merged = pd.concat([med_qa, sym_qa, icd_qa], ignore_index=True)

# Save merged dataset
merged.to_csv("Master_Medical_QA.csv", index=False)
print(f"Master dataset created: {len(merged)} rows")


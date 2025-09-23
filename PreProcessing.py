import pandas as pd
import re
import os
from pathlib import Path

def clean_text(text):
    """Clean and standardize medical text data"""
    if pd.isna(text):
        return ""
    text = str(text)
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\w\s\.,!?;:\-\(\)\/]', '', text)
    if len(text.strip()) < 3:
        return ""
    return text.strip()

def find_files_in_folder(folder_path, extensions=['.xlsx', '.xls', '.csv', '.txt']):
    """Get all data files in a folder"""
    files = []
    if os.path.exists(folder_path):
        for ext in extensions:
            files.extend(Path(folder_path).glob(f'*{ext}'))
    return files

def load_data_file(file_path):
    """Load a dataframe from .csv, .xlsx, .xls, or .txt"""
    try:
        if str(file_path).endswith(('.xlsx', '.xls')):
            return pd.read_excel(file_path)
        elif str(file_path).endswith('.txt'):
            try:
                return pd.read_csv(file_path, delimiter='\t')  # Tab
            except:
                try:
                    return pd.read_csv(file_path, delimiter='|')  # Pipe
                except:
                    return pd.read_csv(file_path)
        else:
            return pd.read_csv(file_path)
    except Exception as e:
        print(f"Error loading {file_path}: {e}")
        return None

def preprocess_meddialog_folder(folder_path="MedDialog"):
    print("Processing MedDialog folder...")
    files = find_files_in_folder(folder_path)
    print(f"Found {len(files)} files in MedDialog folder: {[f.name for f in files]}")
    all_data = []
    for file_path in files:
        print(f"Processing: {file_path.name}")
        df = load_data_file(file_path)
        if df is None:
            continue
        print(f"  Columns: {list(df.columns)}\n  Shape: {df.shape}")
        df.columns = [col.lower().strip() for col in df.columns]
        col_pairs = [
            ('instruction', 'output'), ('question', 'answer'),
            ('patient', 'doctor'), ('human', 'assistant'),
            ('user', 'assistant'), ('input', 'output')
        ]
        for pcol, dcol in col_pairs:
            if pcol in df.columns and dcol in df.columns:
                temp = df[[pcol, dcol]].copy()
                temp.columns = ['patient', 'doctor']
                temp['patient'] = temp['patient'].apply(clean_text)
                temp['doctor'] = temp['doctor'].apply(clean_text)
                temp = temp[(temp['patient'] != '') & (temp['doctor'] != '')]
                temp = temp.dropna().drop_duplicates()
                temp['source'] = f'MedDialog_{file_path.stem}'
                all_data.append(temp)
                print(f"  ✅ {len(temp)} conversations")
                break
    if all_data:
        combined = pd.concat(all_data, ignore_index=True)
        combined.to_csv('MedDialog_processed.csv', index=False)
        print(f"✅ MedDialog: {len(combined)} conversations (saved to MedDialog_processed.csv)")
        return all_data
    return None

def preprocess_symcat_matrix_format(df, file_stem):
    print("  Detected matrix format - converting to symptom-disease pairs (optimized)")
    id_col = df.columns[0]
    symptom_cols = df.columns[1:]
    df_long = df.melt(id_vars=[id_col], 
                      value_vars=symptom_cols,
                      var_name='symptom', 
                      value_name='value')
    df_long['value'] = pd.to_numeric(df_long['value'], errors='coerce').fillna(0)
    df_filtered = df_long[df_long['value'] == 1]
    result_df = pd.DataFrame({
        'disease': df_filtered[id_col].apply(lambda x: str(x).strip()),
        'symptom': df_filtered['symptom'].str.replace('_', ' ').str.strip(),
        'probability': 1.0,
        'source': f'SymCat_{file_stem}'
    })
    print(f"  ✅ Processed {len(result_df)} symptom-disease pairs")
    return result_df

def preprocess_symcat_folder(folder_path="SymCat"):
    print("Processing SymCat folder...")
    files = find_files_in_folder(folder_path)
    print(f"Found {len(files)} files in SymCat folder: {[f.name for f in files]}")
    all_data = []
    for file_path in files:
        print(f"Processing: {file_path.name}")
        df = load_data_file(file_path)
        if df is None:
            continue
        print(f"  Columns: {list(df.columns)}\n  Shape: {df.shape}")
        df.columns = [col.lower().strip() for col in df.columns]
        if df.shape[1] <= 5 and 'symptom' in df.columns and 'disease' in df.columns:
            prob_col = 'probability' if 'probability' in df.columns else None
            temp = df[['symptom', 'disease']].copy()
            if prob_col:
                temp['probability'] = df[prob_col]
            temp['symptom'] = temp['symptom'].apply(clean_text)
            temp['disease'] = temp['disease'].apply(clean_text)
            temp = temp[(temp['symptom'] != '') & (temp['disease'] != '')]
            temp = temp.dropna().drop_duplicates()
            temp['source'] = f"SymCat_{file_path.stem}"
            all_data.append(temp)
            print(f"  ✅ {len(temp)} symptom-disease pairs")
        else:
            temp = preprocess_symcat_matrix_format(df, file_path.stem)
            if not temp.empty:
                all_data.append(temp)
    if all_data:
        combined = pd.concat(all_data, ignore_index=True)
        combined.to_csv('SymCat_processed.csv', index=False)
        print(f"✅ SymCat: {len(combined)} pairs (saved to SymCat_processed.csv)")
        return all_data
    return None

def preprocess_icd10_folder(folder_path="ICD -10"):
    print("Processing ICD-10 folder...")
    debug_path = os.path.abspath(folder_path)
    print(f"Looking for folder: {debug_path}")
    print(f"Folder exists: {os.path.exists(folder_path)}")
    print(f"Current directory: {os.getcwd()}")
    print(f"Items here: {os.listdir('.')}")
    files = find_files_in_folder(folder_path)
    print(f"Found {len(files)} files in ICD-10 folder: {[f.name for f in files]}")
    all_data = []
    for file_path in files:
        print(f"Processing: {file_path.name}")
        df = load_data_file(file_path)
        if df is None:
            continue
        print(f"  Columns: {list(df.columns)}")
        print(f"  Shape: {df.shape}")
        df.columns = [col.lower().strip() for col in df.columns]
        code_col, desc_col = None, None
        
        # Look for ICD code columns - FIXED to include 'icdcode'
        for code in ['code', 'icd_code', 'icdcode', 'icd10', 'icd10_code', 'diagnosis_code', 'dx_code']:
            if code in df.columns:
                code_col = code
                break
        
        # Look for description columns
        for desc in ['description', 'title', 'name', 'desc', 'long_description', 
                     'short_description', 'diagnosis', 'condition', 'disease', 
                     'meaning', 'definition', 'text']:
            if desc in df.columns:
                desc_col = desc
                break
        
        if code_col and desc_col:
            temp = df[[code_col, desc_col]].copy()
            temp.columns = ['code', 'description']
            temp['description'] = temp['description'].apply(clean_text)
            temp = temp[temp['description'] != '']
            temp = temp.dropna().drop_duplicates()
            temp['source'] = f'ICD10_{file_path.stem}'
            all_data.append(temp)
            print(f"  ✅ {len(temp)} ICD codes")
        else:
            print(f"  ❌ Could not identify code/description columns")
            print(f"     Available columns: {list(df.columns)}")
            text_cols = [col for col in df.columns if df[col].dtype == 'object']
            if len(text_cols) >= 2:
                print(f"  🔄 Using first two text columns: {text_cols[0]}, {text_cols[1]}")
                # FIXED: Corrected the indexing error here
                temp = df[text_cols[:2]].copy()  # ← This was the bug fix!
                temp.columns = ['code', 'description']
                temp['description'] = temp['description'].apply(clean_text)
                temp = temp[temp['description'] != '']
                temp = temp.dropna().drop_duplicates()
                temp['source'] = f'ICD10_{file_path.stem}'
                all_data.append(temp)
                print(f"  ✅ {len(temp)} ICD codes (using fallback columns)")
    
    if all_data:
        combined = pd.concat(all_data, ignore_index=True)
        combined.to_csv('ICD10_processed.csv', index=False)
        print(f"✅ ICD-10: {len(combined)} codes (saved to ICD10_processed.csv)")
        return all_data
    return None

def main():
    print("MEDICAL DATASET PREPROCESSING")
    print("="*60)
    meddialog_data = preprocess_meddialog_folder("MedDialog")
    symcat_data = preprocess_symcat_folder("SymCat")
    icd10_data = preprocess_icd10_folder("ICD -10")
    print(f"\n{'='*60}")
    print("PREPROCESSING COMPLETE!")
    if meddialog_data: print(f"✅ MedDialog: {sum(len(d) for d in meddialog_data):,} conversations")
    if symcat_data: print(f"✅ SymCat: {sum(len(d) for d in symcat_data):,} symptom-disease pairs")
    if icd10_data: print(f"✅ ICD-10: {sum(len(d) for d in icd10_data):,} codes")
    print(f"\n📁 Output Files:")
    if meddialog_data: print(f"  - MedDialog_processed.csv")
    if symcat_data: print(f"  - SymCat_processed.csv")
    if icd10_data: print(f"  - ICD10_processed.csv")
    print(f"\n🎉 All datasets ready for your symptom checker project!")

if __name__ == "__main__":
    main()

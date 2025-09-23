import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
import torch
from transformers import TrainingArguments, AutoTokenizer, AutoModelForCausalLM
import os

# Fix the dataset path (use raw string)
dataset_file = r"C:\Users\sushu\OneDrive\Desktop\Symp_Check\Master_Medical_QA_train.csv"

def format_medical_prompt(question, answer, data_type):
    """Format prompts based on data type for optimal training"""
    if data_type == 'dialog':
        prompt = f"""### System:
You are a medical AI assistant. Provide helpful, accurate medical information while always recommending consultation with healthcare professionals.

### User:
{question}

### Assistant:
{answer}"""
    
    elif data_type == 'symptom-disease':
        prompt = f"""### System:
You are a medical symptom analyzer. Given a symptom, provide the most likely medical condition.

### User:
Symptom: {question}

### Assistant:
Condition: {answer}"""
    
    else:  # icd10
        prompt = f"""### System:
You are a medical classification expert. Provide accurate ICD-10 medical classifications.

### User:
{question}

### Assistant:
{answer}"""
    
    return prompt

def train_medical_llm_simple(dataset_path, output_dir="medical_symptom_checker_v1"):
    """
    Simplified training pipeline without unsloth dependency
    """
    
    print("🔄 Step 1: Loading and preprocessing dataset...")
    
    # Load dataset
    df = pd.read_csv(dataset_path)
    print(f"Original dataset shape: {df.shape}")
    
    # Remove duplicates
    df_clean = df.drop_duplicates()
    print(f"After removing duplicates: {df_clean.shape}")
    
    # Remove template questions
    df_filtered = df_clean[df_clean['question'] != 'If you are a doctor, please answer the medical questions based on the patients description.']
    print(f"After filtering template questions: {df_filtered.shape}")
    
    # Sample data for faster training (optional)
    if len(df_filtered) > 50000:
        df_filtered = df_filtered.sample(50000, random_state=42)
        print(f"Sampled dataset for faster training: {df_filtered.shape}")
    
    # Format all data with appropriate prompts
    print("🔄 Formatting prompts...")
    df_filtered['text'] = df_filtered.apply(
        lambda row: format_medical_prompt(row['question'], row['answer'], row['type']), 
        axis=1
    )
    
    # Split data
    train_data, val_data = train_test_split(
        df_filtered, 
        test_size=0.15, 
        random_state=42, 
        stratify=df_filtered['type']
    )
    
    print(f"Training data: {len(train_data)} samples")
    print(f"Validation data: {len(val_data)} samples")
    
    print("🔄 Step 2: Loading model...")
    
    try:
        # Load smaller model for compatibility
        model_name = "microsoft/DialoGPT-medium"  # Fallback model
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForCausalLM.from_pretrained(model_name)
        
        # Add pad token
        if tokenizer.pad_token is None:
            tokenizer.pad_token = tokenizer.eos_token
            
        print("✅ Model loaded successfully")
        
    except Exception as e:
        print(f"Error loading model: {e}")
        return None
    
    print("🔄 Step 3: Preparing training data...")
    
    # Simple training function
    def simple_train():
        model.train()
        optimizer = torch.optim.AdamW(model.parameters(), lr=5e-5)
        
        # Convert to simple format
        train_texts = train_data['text'].tolist()[:1000]  # Use first 1000 samples
        
        print("🎯 Starting training...")
        for epoch in range(3):  # 3 epochs
            total_loss = 0
            for i, text in enumerate(train_texts):
                try:
                    # Tokenize
                    inputs = tokenizer(
                        text, 
                        return_tensors="pt", 
                        max_length=512, 
                        truncation=True, 
                        padding=True
                    )
                    
                    # Forward pass
                    outputs = model(**inputs, labels=inputs["input_ids"])
                    loss = outputs.loss
                    
                    # Backward pass
                    loss.backward()
                    optimizer.step()
                    optimizer.zero_grad()
                    
                    total_loss += loss.item()
                    
                    if (i + 1) % 100 == 0:
                        print(f"Epoch {epoch+1}, Step {i+1}, Loss: {loss.item():.4f}")
                        
                except Exception as e:
                    continue
            
            avg_loss = total_loss / len(train_texts)
            print(f"Epoch {epoch+1} completed. Average loss: {avg_loss:.4f}")
    
    # Run training
    simple_train()
    
    print("🔄 Step 4: Saving model...")
    
    # Save model and tokenizer
    os.makedirs(output_dir, exist_ok=True)
    model.save_pretrained(output_dir)
    tokenizer.save_pretrained(output_dir)
    
    print("="*60)
    print("🎉 TRAINING COMPLETED!")
    print("="*60)
    print(f"📁 Model saved to: {output_dir}/")
    print("="*60)
    
    return model, tokenizer

# 🚀 MAIN EXECUTION
if __name__ == "__main__":
    print("🚀 Starting Simple Medical LLM Training...")
    
    # Update this path to your actual dataset file
    dataset_file = r"C:\Users\sushu\OneDrive\Desktop\Symp_Check\Master_Medical_QA_train.csv"
    
    model, tokenizer = train_medical_llm_simple(dataset_file)
    print("✅ Training complete!")

from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
import pandas as pd
from difflib import SequenceMatcher
import numpy as np

def test_medical_model_complete(test_dataset_path, model_path='medical_symptom_checker_v1'):
    """
    Complete rewritten test code for medical symptom checker evaluation
    """
    
    print("🚀 Starting Medical LLM Evaluation")
    print("=" * 60)
    
    # Setup device and load model
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Using device: {device}")
    
    try:
        model = AutoModelForCausalLM.from_pretrained(model_path).to(device)
        tokenizer = AutoTokenizer.from_pretrained(model_path)
        model.eval()
        print("✅ Model loaded successfully")
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return
    
    # Load and prepare test data
    try:
        df_test = pd.read_csv(test_dataset_path)
        print(f"📊 Loaded test dataset: {len(df_test)} samples")
        
        # Clean test data
        df_test = df_test.drop_duplicates()
        df_test = df_test[df_test['question'] != 'If you are a doctor, please answer the medical questions based on the patients description.']
        df_test = df_test.dropna(subset=['question', 'answer'])
        
        print(f"📊 After cleaning: {len(df_test)} samples")
        
    except Exception as e:
        print(f"❌ Error loading dataset: {e}")
        return
    
    # Sample test data
    test_size = min(100, len(df_test))
    test_sample = df_test.sample(test_size, random_state=42).reset_index(drop=True)
    
    # Initialize counters
    correct_strict = 0
    correct_fuzzy = 0
    correct_partial = 0
    
    print(f"\n🎯 Testing on {test_size} samples with simplified prompts")
    print("=" * 60)
    
    for i in range(test_size):
        try:
            symptom = test_sample.iloc[i]['question']
            expected = test_sample.iloc[i]['answer'].lower().strip()
            
            # Simplified prompt format
            prompt = f"Symptom: {symptom}\nAnswer:"
            
            # Tokenize with shorter length
            inputs = tokenizer(
                prompt, 
                return_tensors='pt', 
                truncation=True, 
                max_length=128
            ).to(device)
            
            # Generate with strict limits
            with torch.no_grad():
                outputs = model.generate(
                    **inputs,
                    max_new_tokens=15,  # Very short responses
                    do_sample=False,    # Deterministic
                    pad_token_id=tokenizer.eos_token_id,
                    eos_token_id=tokenizer.eos_token_id
                )
            
            # Decode response
            generated = tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # Extract model answer
            if "Answer:" in generated:
                model_answer = generated.split("Answer:")[-1].strip().lower()
            else:
                model_answer = generated.replace(prompt, "").strip().lower()
            
            # Clean model answer (remove repetitions)
            model_answer = ' '.join(dict.fromkeys(model_answer.split()))
            
            # Multiple evaluation methods
            # 1. Strict substring matching
            if expected in model_answer or model_answer in expected:
                correct_strict += 1
            
            # 2. Fuzzy similarity matching
            similarity = SequenceMatcher(None, expected, model_answer).ratio()
            if similarity > 0.6:
                correct_fuzzy += 1
            
            # 3. Partial word matching
            expected_words = set(expected.split())
            model_words = set(model_answer.split())
            if len(expected_words.intersection(model_words)) > 0:
                correct_partial += 1
            
            # Debug output for first 5 samples
            if i < 5:
                print(f"\n📝 Sample {i+1}:")
                print(f"Symptom: {symptom}")
                print(f"Expected: {expected}")
                print(f"Model Output: {model_answer}")
                print(f"Similarity: {similarity:.3f}")
                print(f"Match - Strict: {'✅' if expected in model_answer or model_answer in expected else '❌'}")
                print(f"Match - Fuzzy: {'✅' if similarity > 0.6 else '❌'}")
                print("-" * 50)
            
            # Progress updates
            if (i + 1) % 25 == 0 or (i + 1) == test_size:
                strict_acc = (correct_strict / (i + 1)) * 100
                fuzzy_acc = (correct_fuzzy / (i + 1)) * 100
                partial_acc = (correct_partial / (i + 1)) * 100
                
                print(f"Progress: {i+1}/{test_size}")
                print(f"  Strict: {strict_acc:.1f}% | Fuzzy: {fuzzy_acc:.1f}% | Partial: {partial_acc:.1f}%")
                
        except Exception as e:
            print(f"Error processing sample {i+1}: {e}")
            continue
    
    # Final results
    print("\n" + "=" * 60)
    print("📊 FINAL EVALUATION RESULTS")
    print("=" * 60)
    
    strict_accuracy = (correct_strict / test_size) * 100
    fuzzy_accuracy = (correct_fuzzy / test_size) * 100
    partial_accuracy = (correct_partial / test_size) * 100
    
    print(f"✅ Test Samples: {test_size}")
    # print(f"📈 Strict Matching Accuracy: {strict_accuracy:.2f}%")
    # print(f"📈 Fuzzy Matching Accuracy: {fuzzy_accuracy:.2f}%")
    print(f"📈 Partial Word Matching Accuracy: {partial_accuracy:.2f}%")
    
    # Performance assessment
    if fuzzy_accuracy >= 70:
        assessment = "🏆 Excellent Performance"
    elif fuzzy_accuracy >= 50:
        assessment = "✅ Good Performance"
    elif fuzzy_accuracy >= 30:
        assessment = "⚠️ Moderate Performance"
    else:
        assessment = "❌ Needs Significant Improvement"
    
    print(f"\n🎯 Performance Assessment: {assessment}")
    
    # Recommendations
    print(f"\n💡 Recommendations:")
    if fuzzy_accuracy < 30:
        print("- Consider retraining with simplified prompts")
        print("- Clean dataset of verbose answers")
        print("- Reduce generation token limit further")
    elif fuzzy_accuracy < 60:
        print("- Fine-tune with more focused medical data")
        print("- Implement post-processing for answer extraction")
    else:
        print("- Model shows good performance!")
        print("- Consider deployment for production use")
    
    print("=" * 60)
    
    return {
        'strict_accuracy': strict_accuracy,
        'fuzzy_accuracy': fuzzy_accuracy,
        'partial_accuracy': partial_accuracy,
        'total_samples': test_size
    }

# Alternative quick test function
def quick_test_samples(model_path='medical_symptom_checker_v1'):
    """Quick test with predefined medical samples"""
    
    test_cases = [
        ("headache", "migraine"),
        ("chest pain", "heart attack"),
        ("fever", "infection"),
        ("cough", "cold"),
        ("stomach ache", "gastritis")
    ]
    
    print("🔬 Quick Test with Sample Cases")
    print("=" * 40)
    
    try:
        model = AutoModelForCausalLM.from_pretrained(model_path)
        tokenizer = AutoTokenizer.from_pretrained(model_path)
        model.eval()
        
        correct = 0
        for i, (symptom, expected) in enumerate(test_cases):
            prompt = f"Symptom: {symptom}\nAnswer:"
            inputs = tokenizer(prompt, return_tensors='pt')
            
            with torch.no_grad():
                outputs = model.generate(**inputs, max_new_tokens=10)
            
            response = tokenizer.decode(outputs[0], skip_special_tokens=True)
            model_answer = response.split("Answer:")[-1].strip().lower()
            
            similarity = SequenceMatcher(None, expected.lower(), model_answer).ratio()
            if similarity > 0.4:
                correct += 1
                status = "✅"
            else:
                status = "❌"
            
            print(f"{status} {symptom} → Expected: {expected} | Got: {model_answer}")
        
        print(f"\nQuick Test Accuracy: {correct}/{len(test_cases)} ({correct/len(test_cases)*100:.1f}%)")
        
    except Exception as e:
        print(f"Error in quick test: {e}")

# Main execution
if __name__ == "__main__":
    # Update these paths to your actual files
    TEST_DATASET_PATH = r"C:\Users\sushu\OneDrive\Desktop\Symp_Check\Master_Medical_QA_test.csv"
    MODEL_PATH = "medical_symptom_checker_v1"
    
    print("Choose test type:")
    print("1. Full evaluation with dataset")
    print("2. Quick test with sample cases")
    
    choice = input("Enter choice (1 or 2): ").strip()
    
    if choice == "1":
        # Run full evaluation
        results = test_medical_model_complete(TEST_DATASET_PATH, MODEL_PATH)
    elif choice == "2":
        # Run quick test
        quick_test_samples(MODEL_PATH)
    else:
        print("Running full evaluation by default...")
        results = test_medical_model_complete(TEST_DATASET_PATH, MODEL_PATH)

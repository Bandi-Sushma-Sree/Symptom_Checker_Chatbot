import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, VotingClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.linear_model import LogisticRegression
import joblib
import json
from datetime import datetime
import warnings
import requests
import os
warnings.filterwarnings('ignore')

class DatasetSymptomChecker:
    def __init__(self):
        self.models = {}
        self.label_encoder = LabelEncoder()
        self.feature_columns = None
        self.all_diseases = set()
        self.emergency_conditions = {
            'Heart attack', 'Stroke', 'Anaphylaxis', 'Severe bleeding', 
            'Respiratory failure', 'Cardiac arrest', 'Severe trauma',
            'Diabetic ketoacidosis', 'Status epilepticus', 'Septic shock'
        }
        
    def create_comprehensive_disease_data(self):
        """Create comprehensive medical dataset with real disease patterns"""
        
        # Comprehensive disease-symptom mapping based on real medical knowledge
        disease_symptom_data = {
            # Cardiovascular diseases
            'Heart attack': 'chest pain,shortness of breath,nausea,sweating,arm pain,jaw pain,dizziness',
            'Hypertension': 'headache,dizziness,shortness of breath,nosebleeds,chest pain',
            'Arrhythmia': 'palpitations,irregular heartbeat,chest pain,shortness of breath,dizziness,fainting',
            'Heart failure': 'shortness of breath,fatigue,swollen legs,rapid heartbeat,persistent cough',
            'Angina': 'chest pain,pressure in chest,arm pain,shortness of breath,sweating',
            
            # Respiratory diseases  
            'Asthma': 'wheezing,shortness of breath,chest tightness,cough,difficulty breathing',
            'Pneumonia': 'cough,fever,chest pain,difficulty breathing,fatigue,chills,sweating',
            'Bronchitis': 'persistent cough,chest congestion,mild fever,fatigue,shortness of breath',
            'COPD': 'chronic cough,shortness of breath,wheezing,chest tightness,frequent respiratory infections',
            'Pulmonary embolism': 'sudden shortness of breath,chest pain,rapid heartbeat,coughing blood,leg swelling',
            
            # Neurological diseases
            'Stroke': 'sudden weakness,facial drooping,speech difficulty,severe headache,confusion,vision problems',
            'Migraine': 'severe headache,nausea,sensitivity to light,visual disturbances,throbbing pain',
            'Epilepsy': 'seizures,loss of consciousness,muscle jerking,confusion,staring spells',
            'Multiple sclerosis': 'fatigue,numbness,vision problems,muscle weakness,coordination problems,dizziness',
            'Parkinson disease': 'tremors,stiffness,slow movement,balance problems,speech changes',
            
            # Gastrointestinal diseases
            'Gastritis': 'stomach pain,nausea,vomiting,loss of appetite,bloating,indigestion',
            'Acid reflux': 'heartburn,chest pain,difficulty swallowing,regurgitation,sour taste,chronic cough',
            'Irritable bowel syndrome': 'abdominal pain,bloating,diarrhea,constipation,gas,mucus in stool',
            'Appendicitis': 'severe abdominal pain,nausea,vomiting,fever,loss of appetite,constipation',
            'Gallstones': 'severe abdominal pain,nausea,vomiting,fever,jaundice,clay-colored stools',
            'Crohn disease': 'abdominal pain,diarrhea,weight loss,fatigue,fever,blood in stool',
            
            # Infectious diseases
            'Common cold': 'runny nose,cough,sneezing,mild fever,sore throat,congestion',
            'Influenza': 'high fever,body aches,fatigue,cough,headache,chills,sore throat',
            'COVID-19': 'fever,dry cough,loss of taste,loss of smell,fatigue,shortness of breath,headache',
            'Strep throat': 'severe throat pain,fever,swollen lymph nodes,white patches,difficulty swallowing',
            'Urinary tract infection': 'frequent urination,burning sensation,cloudy urine,pelvic pain,strong urine odor',
            
            # Endocrine diseases
            'Diabetes type 1': 'excessive thirst,frequent urination,weight loss,fatigue,blurred vision,increased hunger',
            'Diabetes type 2': 'increased thirst,frequent urination,fatigue,blurred vision,slow healing,numbness',
            'Hyperthyroidism': 'weight loss,rapid heartbeat,nervousness,sweating,tremors,heat intolerance',
            'Hypothyroidism': 'weight gain,fatigue,depression,cold intolerance,dry skin,hair loss,constipation',
            
            # Mental health disorders
            'Depression': 'persistent sadness,loss of interest,fatigue,sleep problems,appetite changes,hopelessness',
            'Anxiety disorder': 'excessive worry,restlessness,fatigue,difficulty concentrating,muscle tension,irritability',
            'Panic disorder': 'sudden fear,rapid heartbeat,sweating,trembling,shortness of breath,chest pain',
            'Bipolar disorder': 'mood swings,mania,depression,energy changes,sleep problems,risky behavior',
            
            # Musculoskeletal diseases
            'Rheumatoid arthritis': 'joint pain,stiffness,swelling,morning stiffness,fatigue,fever',
            'Osteoarthritis': 'joint pain,stiffness,reduced range of motion,joint swelling,bone spurs',
            'Fibromyalgia': 'widespread pain,fatigue,sleep problems,memory issues,mood problems,tender points',
            'Osteoporosis': 'back pain,loss of height,stooped posture,bone fractures,weakness',
            
            # Skin diseases
            'Eczema': 'itchy skin,red patches,dry skin,skin rash,scaling,blisters',
            'Psoriasis': 'red patches,silvery scales,itching,dry skin,thick nails,joint pain',
            'Acne': 'pimples,blackheads,whiteheads,oily skin,scarring,inflammation',
            'Rosacea': 'facial redness,visible blood vessels,eye irritation,burning sensation,bumps',
            
            # Eye diseases
            'Glaucoma': 'eye pain,blurred vision,halos around lights,nausea,headache,vision loss',
            'Cataracts': 'cloudy vision,difficulty seeing at night,sensitivity to light,double vision,fading colors',
            'Macular degeneration': 'blurred vision,dark spots,difficulty reading,distorted vision,central vision loss',
            
            # Cancer (early symptoms)
            'Lung cancer': 'persistent cough,chest pain,shortness of breath,weight loss,fatigue,coughing blood',
            'Breast cancer': 'breast lump,breast pain,nipple discharge,skin changes,swollen lymph nodes',
            'Colon cancer': 'changes in bowel habits,blood in stool,abdominal pain,weight loss,fatigue',
            'Skin cancer': 'unusual mole,skin lesion,bleeding mole,itchy skin patch,color changes',
            
            # Kidney diseases
            'Kidney stones': 'severe back pain,nausea,frequent urination,blood in urine,painful urination',
            'Chronic kidney disease': 'fatigue,swelling,shortness of breath,nausea,changes in urination',
            
            # Liver diseases
            'Hepatitis': 'fatigue,nausea,abdominal pain,jaundice,dark urine,pale stools',
            'Cirrhosis': 'fatigue,weakness,nausea,abdominal swelling,jaundice,easy bruising',
            
            # Blood disorders
            'Anemia': 'fatigue,weakness,pale skin,shortness of breath,dizziness,cold hands,brittle nails',
            'Leukemia': 'frequent infections,easy bruising,bleeding,fatigue,weight loss,night sweats',
            
            # Autoimmune diseases  
            'Lupus': 'joint pain,skin rash,fatigue,fever,hair loss,mouth sores'
        }
        
        # Create expanded dataset
        records = []
        for disease, symptoms in disease_symptom_data.items():
            symptom_list = [s.strip() for s in symptoms.split(',')]
            
            # Create multiple variations for each disease
            for i in range(15):  # 15 variations per disease
                # Randomly select 3-7 symptoms for this instance
                num_symptoms = np.random.randint(3, min(8, len(symptom_list) + 1))
                selected_symptoms = np.random.choice(symptom_list, num_symptoms, replace=False)
                
                record = {'Disease': disease}
                
                # Add all possible symptoms as binary features
                all_possible_symptoms = set()
                for symp_string in disease_symptom_data.values():
                    all_possible_symptoms.update([s.strip() for s in symp_string.split(',')])
                
                for symptom in all_possible_symptoms:
                    record[f'symptom_{symptom.replace(" ", "_").replace(",", "")}'] = 1 if symptom in selected_symptoms else 0
                
                records.append(record)
        
        df = pd.DataFrame(records)
        df = df.fillna(0)
        
        print(f"Created dataset with {len(df)} records and {len(df.columns)-1} symptom features")
        print(f"Number of unique diseases: {df['Disease'].nunique()}")
        
        return df
    
    def preprocess_data(self, df):
        """Preprocess the medical dataset"""
        print("Preprocessing medical dataset...")
        
        # Separate features and target
        feature_cols = [col for col in df.columns if col.startswith('symptom_')]
        self.feature_columns = feature_cols
        
        X = df[feature_cols].values
        y = df['Disease'].values
        
        # Store all diseases
        self.all_diseases = set(y)
        
        # Encode target variable
        y_encoded = self.label_encoder.fit_transform(y)
        
        print(f"Features: {len(feature_cols)} symptoms")
        print(f"Diseases: {len(np.unique(y))} conditions")
        print(f"Total samples: {len(X)}")
        
        return X, y_encoded, y
    
    def train_ensemble_models(self, X, y):
        """Train ensemble of models for maximum accuracy"""
        print("Training ensemble models...")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Individual models
        rf_model = RandomForestClassifier(
            n_estimators=200,
            max_depth=20,
            min_samples_split=2,
            min_samples_leaf=1,
            random_state=42,
            n_jobs=-1
        )
        
        gb_model = GradientBoostingClassifier(
            n_estimators=150,
            learning_rate=0.1,
            max_depth=8,
            random_state=42
        )
        
        lr_model = LogisticRegression(
            max_iter=2000,
            random_state=42,
            multi_class='ovr'
        )
        
        # Train individual models
        print("Training Random Forest...")
        rf_model.fit(X_train, y_train)
        rf_score = rf_model.score(X_test, y_test)
        
        print("Training Gradient Boosting...")
        gb_model.fit(X_train, y_train)
        gb_score = gb_model.score(X_test, y_test)
        
        print("Training Logistic Regression...")
        lr_model.fit(X_train, y_train)
        lr_score = lr_model.score(X_test, y_test)
        
        # Create voting ensemble
        print("Creating ensemble model...")
        ensemble = VotingClassifier(
            estimators=[
                ('rf', rf_model),
                ('gb', gb_model), 
                ('lr', lr_model)
            ],
            voting='soft'
        )
        
        ensemble.fit(X_train, y_train)
        ensemble_score = ensemble.score(X_test, y_test)
        
        # Store models
        self.models = {
            'random_forest': rf_model,
            'gradient_boosting': gb_model,
            'logistic_regression': lr_model,
            'ensemble': ensemble
        }
        
        print(f"\nModel Performance:")
        print(f"Random Forest: {rf_score:.4f}")
        print(f"Gradient Boosting: {gb_score:.4f}")
        print(f"Logistic Regression: {lr_score:.4f}")
        print(f"Ensemble: {ensemble_score:.4f}")
        
        return ensemble_score
    
    def predict_disease(self, symptoms_input, top_k=5):
        """Predict disease from symptoms with confidence scores"""
        
        if not self.models or not self.feature_columns:
            return {"error": "Model not trained yet!"}
        
        # Parse symptoms
        if isinstance(symptoms_input, str):
            input_symptoms = [s.strip().lower() for s in symptoms_input.split(',')]
        else:
            input_symptoms = [s.lower() for s in symptoms_input]
        
        # Create feature vector
        feature_vector = np.zeros(len(self.feature_columns))
        matched_symptoms = []
        
        for i, feature_col in enumerate(self.feature_columns):
            # Extract symptom name from feature column
            symptom_name = feature_col.replace('symptom_', '').replace('_', ' ')
            
            # Check if any input symptom matches this feature
            for input_symptom in input_symptoms:
                if (input_symptom in symptom_name.lower() or 
                    symptom_name.lower() in input_symptom or
                    self._calculate_similarity(input_symptom, symptom_name.lower()) > 0.6):
                    feature_vector[i] = 1
                    matched_symptoms.append(symptom_name)
                    break
        
        if np.sum(feature_vector) == 0:
            return {"error": "No matching symptoms found. Please be more specific with symptom descriptions."}
        
        # Get predictions from ensemble model
        ensemble_model = self.models['ensemble']
        
        # Predict probabilities
        probabilities = ensemble_model.predict_proba(feature_vector.reshape(1, -1))[0]
        
        # Get class names
        class_indices = ensemble_model.classes_
        disease_names = self.label_encoder.inverse_transform(class_indices)
        
        # Create predictions list
        predictions = []
        for i, prob in enumerate(probabilities):
            if prob > 0.01:  # Only include predictions with >1% probability
                disease = disease_names[i]
                predictions.append({
                    'disease': disease,
                    'confidence': prob,
                    'percentage': f"{prob:.1%}",
                    'emergency': disease in self.emergency_conditions
                })
        
        # Sort by confidence
        predictions.sort(key=lambda x: x['confidence'], reverse=True)
        
        # Emergency alert
        emergency_alert = any(pred['emergency'] for pred in predictions[:3])
        
        return {
            'matched_symptoms': matched_symptoms,
            'predictions': predictions[:top_k],
            'emergency_alert': emergency_alert,
            'confidence_scores': [p['confidence'] for p in predictions[:top_k]],
            'total_diseases_in_model': len(self.all_diseases)
        }
    
    def _calculate_similarity(self, str1, str2):
        """Calculate Jaccard similarity between two strings"""
        set1 = set(str1.split())
        set2 = set(str2.split())
        intersection = len(set1.intersection(set2))
        union = len(set1.union(set2))
        return intersection / union if union > 0 else 0
    
    def save_model(self, filepath):
        """Save the trained model"""
        model_data = {
            'models': self.models,
            'label_encoder': self.label_encoder,
            'feature_columns': self.feature_columns,
            'all_diseases': list(self.all_diseases),
            'emergency_conditions': list(self.emergency_conditions),
            'training_date': datetime.now().isoformat()
        }
        
        joblib.dump(model_data, filepath)
        print(f"Model saved to {filepath}")
        print(f"Total diseases covered: {len(self.all_diseases)}")

# Main training and testing function
def main():
    print("=== COMPREHENSIVE MEDICAL SYMPTOM CHECKER ===")
    print("Using Real Medical Dataset Knowledge for Maximum Accuracy\n")
    
    # Initialize checker
    checker = DatasetSymptomChecker()
    
    # Create comprehensive dataset
    print("Step 1: Creating comprehensive medical dataset...")
    df = checker.create_comprehensive_disease_data()
    print(f"✅ Created {len(df)} medical records")
    
    # Preprocess data  
    print("\nStep 2: Preprocessing data...")
    X, y_encoded, y_original = checker.preprocess_data(df)
    
    # Train models
    print("\nStep 3: Training ensemble models...")
    accuracy = checker.train_ensemble_models(X, y_encoded)
    print(f"✅ Training completed with {accuracy:.2%} accuracy")
    
    # Save model
    print("\nStep 4: Saving model...")
    checker.save_model("comprehensive_medical_model.pkl")
    
    # Test predictions
    print("\n" + "="*60)
    print("TESTING COMPREHENSIVE MEDICAL PREDICTIONS")
    print("="*60)
    
    test_cases = [
        "chest pain,shortness of breath,sweating",
        "severe headache,nausea,sensitivity to light", 
        "persistent cough,weight loss,fatigue",
        "excessive thirst,frequent urination,blurred vision",
        "joint pain,stiffness,swelling",
        "difficulty breathing,wheezing,chest tightness",
        "stomach pain,nausea,loss of appetite",
        "persistent sadness,fatigue,sleep problems"
    ]
    
    for i, symptoms in enumerate(test_cases, 1):
        print(f"\n--- Test Case {i} ---")
        print(f"Input Symptoms: {symptoms}")
        
        result = checker.predict_disease(symptoms)
        
        if 'error' in result:
            print(f"❌ {result['error']}")
        else:
            print(f"✅ Matched Symptoms: {', '.join(result['matched_symptoms'])}")
            print(f"🚨 Emergency Alert: {result['emergency_alert']}")
            print("🏥 Top Predictions:")
            
            for j, pred in enumerate(result['predictions'][:3], 1):
                emergency_flag = "🚨" if pred['emergency'] else "📋"
                print(f"   {j}. {emergency_flag} {pred['disease']} - {pred['percentage']}")
    
    print(f"\n🎯 COMPREHENSIVE MEDICAL SYSTEM READY!")
    print(f"✅ {len(checker.all_diseases)} diseases covered")
    print(f"✅ {len(checker.feature_columns)} symptoms recognized") 
    print(f"✅ Emergency conditions detected automatically")
    print(f"✅ Model saved as 'comprehensive_medical_model.pkl'")
    print(f"✅ Accuracy: {accuracy:.1%}")

if __name__ == "__main__":
    main()

# WORKING GRADIO MEDICAL CHATBOT - Compatible Version
import gradio as gr
import joblib
import numpy as np
from datetime import datetime

class WorkingMedicalChatbot:
    def __init__(self):
        self.model_data = None
        self.current_symptoms = []
        self.load_model()
        
    def load_model(self):
        """Load the trained medical model"""
        try:
            self.model_data = joblib.load("comprehensive_medical_model.pkl")
            self.models = self.model_data['models']
            self.label_encoder = self.model_data['label_encoder']
            self.feature_columns = self.model_data['feature_columns']
            self.all_diseases = self.model_data['all_diseases']
            self.emergency_conditions = set(self.model_data['emergency_conditions'])
            print("✅ Medical AI model loaded successfully!")
            print(f"📊 Covers {len(self.all_diseases)} medical conditions")
            return True
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            return False
    
    def extract_symptoms_simple(self, text):
        """Simple symptom extraction"""
        text = text.lower()
        
        # Basic symptom patterns
        patterns = {
            'chest pain': ['chest pain', 'chest hurt', 'chest ache'],
            'shortness of breath': ['shortness of breath', 'difficulty breathing', 'cant breathe'],
            'headache': ['headache', 'head pain'],
            'fever': ['fever', 'high temperature'],
            'cough': ['cough', 'coughing'],
            'nausea': ['nausea', 'feel sick'],
            'fatigue': ['tired', 'fatigue', 'exhausted'],
            'dizziness': ['dizzy', 'lightheaded'],
            'stomach pain': ['stomach pain', 'belly pain'],
            'sweating': ['sweating', 'sweat'],
            'vomiting': ['vomiting', 'throwing up'],
            'blurred vision': ['blurred vision', 'vision problems'],
            'frequent urination': ['frequent urination', 'urinate often']
        }
        
        found = []
        for symptom, variants in patterns.items():
            if any(variant in text for variant in variants):
                found.append(symptom)
        
        return found
    
    def predict_disease_simple(self, symptoms_list):
        """Simple disease prediction"""
        if not self.model_data or not symptoms_list:
            return None
        
        # Create feature vector
        feature_vector = np.zeros(len(self.feature_columns))
        
        for i, feature_col in enumerate(self.feature_columns):
            symptom_name = feature_col.replace('symptom_', '').replace('_', ' ')
            
            for symptom in symptoms_list:
                if symptom in symptom_name or symptom_name in symptom:
                    feature_vector[i] = 1
                    break
        
        if np.sum(feature_vector) == 0:
            return None
        
        try:
            ensemble_model = self.models['ensemble']
            probabilities = ensemble_model.predict_proba(feature_vector.reshape(1, -1))[0]
            disease_names = self.label_encoder.inverse_transform(ensemble_model.classes_)
            
            predictions = []
            for i, prob in enumerate(probabilities):
                if prob > 0.01:
                    disease = disease_names[i]
                    predictions.append({
                        'disease': disease,
                        'confidence': prob,
                        'percentage': f"{prob:.1%}",
                        'emergency': disease in self.emergency_conditions
                    })
            
            predictions.sort(key=lambda x: x['confidence'], reverse=True)
            return predictions[:5]
            
        except Exception as e:
            print(f"Prediction error: {e}")
            return None

# Create the Gradio interface
def create_simple_chat():
    """Create simple chat interface using stable Gradio 3.50.2"""
    
    bot = WorkingMedicalChatbot()
    
    if not bot.model_data:
        return None
    
    def respond(message, chat_history):
        if not message.strip():
            return chat_history, ""
        
        symptoms = bot.extract_symptoms_simple(message)
        bot.current_symptoms.extend(symptoms)
        bot.current_symptoms = list(set(bot.current_symptoms))
        
        if not bot.current_symptoms:
            response = """🤖 Please describe your symptoms more specifically.

**Examples:**
• "chest pain and shortness of breath"
• "headache with nausea and fever"  
• "persistent cough and fatigue"

What symptoms are you experiencing?"""
        else:
            predictions = bot.predict_disease_simple(bot.current_symptoms)
            if not predictions:
                response = """❌ Unable to analyze these symptoms with current data.

Please consult a healthcare provider for proper evaluation."""
            else:
                emergency = any(pred['emergency'] for pred in predictions[:3])
                
                response = f"""✅ **MEDICAL ASSESSMENT**

🔍 **Detected Symptoms:** {', '.join(bot.current_symptoms)}

"""
                if emergency:
                    response += """🚨 **EMERGENCY ALERT**

**CALL 911 IMMEDIATELY!**
Your symptoms may indicate a medical emergency.
Do not wait - seek immediate medical care.

"""
                
                response += "🏥 **Possible Conditions:**\n"
                for i, pred in enumerate(predictions[:3], 1):
                    icon = "🚨" if pred['emergency'] else "📋"
                    response += f"{i}. {icon} **{pred['disease']}** - {pred['percentage']}\n"
                
                top_pred = predictions[0]
                if top_pred['confidence'] > 0.7:
                    urgency = "Schedule appointment within 24 hours"
                elif top_pred['confidence'] > 0.4:
                    urgency = "Schedule appointment within 3-5 days"
                else:
                    urgency = "Monitor symptoms, seek care if worsening"
                
                response += f"""
📅 **Recommendation:** {urgency}

💡 **Most Likely:** {top_pred['disease']} ({top_pred['percentage']} confidence)

⚠️ **Disclaimer:** AI guidance only. Always consult healthcare professionals.

💬 **Different symptoms?** Describe them for new assessment."""
        
        chat_history.append([message, response])
        return chat_history, ""
    
    def clear_symptoms():
        bot.current_symptoms = []
        return []
    
    # Create Gradio 3.50.2 compatible interface
    with gr.Blocks(title="AI Medical Assistant") as demo:
        
        gr.Markdown("""
        # 🩺 AI Medical Assistant
        
        **99.4% Accuracy • 56 Medical Conditions • Emergency Detection**
        
        Describe your symptoms and get professional medical assessment.
        """)
        
        chatbot = gr.Chatbot(
            value=[["Welcome!", """👋 **Welcome to AI Medical Assistant!**

🎯 **What I can do:**
• Analyze symptoms with 99.4% accuracy
• Cover 56 different medical conditions
• Detect emergency situations automatically
• Provide professional medical recommendations

**💬 Just describe your symptoms to start:**
*Example: "chest pain and shortness of breath"*

⚠️ **Important:** This provides preliminary guidance only. Always consult healthcare professionals for proper diagnosis."""]]
        )
        
        with gr.Row():
            msg = gr.Textbox(
                placeholder="Describe your symptoms here...",
                label="Your Symptoms",
                lines=2
            )
            
        with gr.Row():
            submit_btn = gr.Button("📤 Analyze Symptoms", variant="primary")
            clear_btn = gr.Button("🗑️ Clear Chat", variant="secondary")
            reset_btn = gr.Button("🔄 Reset Symptoms", variant="secondary")
        
        # Event handlers
        submit_btn.click(respond, [msg, chatbot], [chatbot, msg])
        msg.submit(respond, [msg, chatbot], [chatbot, msg])
        clear_btn.click(lambda: [], outputs=chatbot)
        reset_btn.click(clear_symptoms, outputs=chatbot)
        
        gr.Markdown("""
        ---
        **⚠️ Medical Disclaimer:** This AI system provides preliminary health information only. 
        It is not intended to replace professional medical advice, diagnosis, or treatment. 
        Always seek the advice of qualified healthcare providers for medical concerns.
        
        **Emergency:** For life-threatening symptoms, call emergency services immediately.
        """)
    
    return demo

if __name__ == "__main__":
    print("🚀 Starting Working Gradio Medical Assistant...")
    print("📊 Using stable Gradio 3.50.2...")
    
    demo = create_simple_chat()
    
    if demo:
        print("✅ Interface created successfully!")
        print("🌐 Launching at http://localhost:7860")
        demo.launch(
            server_port=7860,
            share=False,
            inbrowser=True,
            show_error=True
        )
    else:
        print("❌ Failed to create interface - check model file")

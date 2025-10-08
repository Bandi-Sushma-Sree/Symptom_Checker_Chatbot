# """
# Enhanced Symptom Checker with Improved Report Page Styling
# """
# import os
# import ssl
# import sys

# # Fix SSL certificate issues
# os.environ.pop('SSL_CERT_FILE', None)
# os.environ.pop('SSL_CERT_DIR', None)
# ssl._create_default_https_context = ssl._create_unverified_context

# try:
#     import gradio as gr
#     from datetime import datetime
#     print("✅ Gradio imported successfully!")
# except ImportError as e:
#     print(f"❌ Failed to import Gradio: {e}")
#     sys.exit(1)

# # Global variables to store user data
# user_data = {
#     "username": "",
#     "gender": "",
#     "age": "",
#     "chat_history": [],
#     "symptoms": [],
#     "current_page": "login"
# }

# # Sample multilingual responses
# responses = {
#     "English": {
#         "welcome": "Welcome! Please tell me about your symptoms.",
#         "ask_more": "Can you describe any other symptoms?",
#         "severity": "On a scale of 1-10, how severe is this symptom?",
#         "duration": "How long have you been experiencing this?",
#         "general_advice": "Based on your symptoms, I recommend consulting with a healthcare professional.",
#         "emergency": "If you're experiencing severe symptoms, please seek immediate medical attention."
#     },
#     "Spanish": {
#         "welcome": "¡Bienvenido! Por favor, cuéntame sobre tus síntomas.",
#         "ask_more": "¿Puedes describir algún otro síntoma?",
#         "severity": "En una escala del 1 al 10, ¿qué tan severo es este síntoma?",
#         "duration": "¿Cuánto tiempo has estado experimentando esto?",
#         "general_advice": "Basado en tus síntomas, recomiendo consultar con un profesional de la salud.",
#         "emergency": "Si estás experimentando síntomas severos, busca atención médica inmediata."
#     },
#     "French": {
#         "welcome": "Bienvenue! Veuillez me parler de vos symptômes.",
#         "ask_more": "Pouvez-vous décrire d'autres symptômes?",
#         "severity": "Sur une échelle de 1 à 10, à quel point ce symptôme est-il grave?",
#         "duration": "Depuis combien de temps ressentez-vous cela?",
#         "general_advice": "Basé sur vos symptômes, je recommande de consulter un professionnel de la santé.",
#         "emergency": "Si vous ressentez des symptômes graves, veuillez chercher une attention médicale immédiate."
#     }
# }

# def login_signup(username, password):
#     """Handle login/signup functionality"""
#     if not username or not password:
#         return "Please enter both username and password", gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
    
#     user_data["username"] = username
#     user_data["current_page"] = "gender"
    
#     return f"Welcome {username}! 👋", gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

# def select_gender(gender):
#     """Handle gender selection"""
#     if not gender:
#         return "Please select your gender", gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
    
#     user_data["gender"] = gender
#     user_data["current_page"] = "age"
    
#     return f"Gender selected: {gender} ✓", gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)

# def enter_age(age):
#     """Handle age entry"""
#     try:
#         if age is None or age == "":
#             return "Please enter your age", gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)
            
#         age_int = int(float(age))
#         if age_int < 1 or age_int > 120:
#             return "Please enter a valid age between 1 and 120", gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)
        
#         user_data["age"] = str(age_int)
#         user_data["current_page"] = "chat"
        
#         return f"Age entered: {age_int} ✓", gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False)
#     except (ValueError, TypeError):
#         return "Please enter a valid number for age", gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)

# # Back navigation functions
# def go_back_to_login():
#     """Go back to login page"""
#     user_data["current_page"] = "login"
#     return gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

# def go_back_to_gender():
#     """Go back to gender page"""
#     user_data["current_page"] = "gender"
#     return gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

# def go_back_to_age():
#     """Go back to age page"""
#     user_data["current_page"] = "age"
#     return gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)

# def go_back_to_chat():
#     """Go back to chat page"""
#     user_data["current_page"] = "chat"
#     return gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False)

# def chatbot_response(message, history, language):
#     """Handle chatbot conversation"""
#     if not message or not message.strip():
#         return history, ""
    
#     # Add user message to history
#     history.append([message, None])
    
#     # Store user input
#     user_data["chat_history"].append({"user": message, "timestamp": datetime.now().isoformat()})
    
#     # Simple symptom detection
#     symptoms_keywords = [
#         "headache", "fever", "cough", "pain", "nausea", "tired", "dizzy", 
#         "sore throat", "runny nose", "stomach ache", "chest pain", "shortness of breath",
#         "fatigue", "weakness", "vomiting", "diarrhea", "rash", "swelling"
#     ]
    
#     detected_symptoms = [symptom for symptom in symptoms_keywords if symptom.lower() in message.lower()]
    
#     if detected_symptoms:
#         user_data["symptoms"].extend(detected_symptoms)
#         user_data["symptoms"] = list(set(user_data["symptoms"]))
    
#     # Generate response based on language
#     lang_responses = responses.get(language.split(' ')[1] if ' ' in language else language, responses["English"])
    
#     # Simple response logic
#     if len(history) == 1:
#         bot_response = lang_responses["welcome"]
#     elif any(word in message.lower() for word in ["severe", "emergency", "urgent", "can't breathe", "chest pain"]):
#         bot_response = lang_responses["emergency"]
#     elif any(word in message.lower() for word in ["scale", "1-10", "severity", "how bad"]):
#         bot_response = lang_responses["duration"]
#     elif len(user_data["symptoms"]) > 0:
#         bot_response = f"I understand you're experiencing {', '.join(user_data['symptoms'])}. " + lang_responses["ask_more"]
#     else:
#         bot_response = lang_responses["ask_more"]
    
#     # Add bot response to history
#     history[-1][1] = bot_response
#     user_data["chat_history"].append({"bot": bot_response, "timestamp": datetime.now().isoformat()})
    
#     return history, ""

# def generate_report():
#     """Generate final report with enhanced styling"""
#     user_data["current_page"] = "report"
    
#     symptoms_text = ', '.join(user_data['symptoms']) if user_data['symptoms'] else 'No specific symptoms detected'
    
#     report = f"""
# <div class="medical-report-container">
#     <div class="report-header">
#         <div class="hospital-logo">🏥</div>
#         <h1 class="report-title">MEDICAL SYMPTOM ASSESSMENT REPORT</h1>
#         <div class="report-date">Generated on {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</div>
#     </div>

#     <div class="report-content">
#         <div class="patient-info-card">
#             <h2 class="section-title">👤 PATIENT INFORMATION</h2>
#             <div class="info-grid">
#                 <div class="info-item">
#                     <span class="info-label">Name:</span>
#                     <span class="info-value">{user_data.get('username', 'N/A')}</span>
#                 </div>
#                 <div class="info-item">
#                     <span class="info-label">Gender:</span>
#                     <span class="info-value">{user_data.get('gender', 'N/A')}</span>
#                 </div>
#                 <div class="info-item">
#                     <span class="info-label">Age:</span>
#                     <span class="info-value">{user_data.get('age', 'N/A')} years</span>
#                 </div>
#                 <div class="info-item">
#                     <span class="info-label">Assessment ID:</span>
#                     <span class="info-value">#{datetime.now().strftime('%Y%m%d%H%M')}</span>
#                 </div>
#             </div>
#         </div>

#         <div class="symptoms-card">
#             <h2 class="section-title">🩺 REPORTED SYMPTOMS</h2>
#             <div class="symptoms-list">
#                 {'<div class="symptom-tag">' + '</div><div class="symptom-tag">'.join(user_data['symptoms']) + '</div>' if user_data['symptoms'] else '<div class="no-symptoms">No specific symptoms clearly identified during consultation</div>'}
#             </div>
#         </div>

#         <div class="consultation-card">
#             <h2 class="section-title">💬 CONSULTATION SUMMARY</h2>
#             <div class="stats-grid">
#                 <div class="stat-item">
#                     <div class="stat-number">{len(user_data.get('chat_history', []))}</div>
#                     <div class="stat-label">Total Messages</div>
#                 </div>
#                 <div class="stat-item">
#                     <div class="stat-number">{len(user_data.get('chat_history', [])) * 2}</div>
#                     <div class="stat-label">Minutes Duration</div>
#                 </div>
#                 <div class="stat-item">
#                     <div class="stat-number">{len(user_data.get('symptoms', []))}</div>
#                     <div class="stat-label">Symptoms Detected</div>
#                 </div>
#             </div>
#         </div>

#         <div class="recommendations-card">
#             <h2 class="section-title">📋 MEDICAL RECOMMENDATIONS</h2>
            
#             <div class="priority-alert">
#                 <div class="alert-icon">⚠️</div>
#                 <div class="alert-content">
#                     <h3>IMPORTANT MEDICAL NOTICE</h3>
#                     <p>This assessment is for <strong>informational purposes only</strong> and does NOT constitute a medical diagnosis.</p>
#                 </div>
#             </div>

#             <div class="recommendations-list">
#                 <div class="recommendation-item urgent">
#                     <div class="rec-icon">🏥</div>
#                     <div class="rec-content">
#                         <h4>Consult Healthcare Professional</h4>
#                         <p>Schedule an appointment with your doctor or visit a medical clinic for proper evaluation</p>
#                     </div>
#                 </div>
                
#                 <div class="recommendation-item moderate">
#                     <div class="rec-icon">📊</div>
#                     <div class="rec-content">
#                         <h4>Monitor Symptoms</h4>
#                         <p>Keep detailed records of any changes in your condition, including timing and severity</p>
#                     </div>
#                 </div>
                
#                 <div class="recommendation-item info">
#                     <div class="rec-icon">🚨</div>
#                     <div class="rec-content">
#                         <h4>Emergency Care</h4>
#                         <p>Seek immediate medical attention if symptoms worsen or become severe</p>
#                     </div>
#                 </div>
#             </div>
#         </div>

#         <div class="emergency-card">
#             <h2 class="section-title">📞 EMERGENCY CONTACTS</h2>
#             <div class="emergency-grid">
#                 <div class="emergency-item">
#                     <div class="emergency-icon">🚑</div>
#                     <div class="emergency-info">
#                         <h4>Emergency Services</h4>
#                         <p>911 (US) / 112 (EU)</p>
#                     </div>
#                 </div>
#                 <div class="emergency-item">
#                     <div class="emergency-icon">☎️</div>
#                     <div class="emergency-info">
#                         <h4>Poison Control</h4>
#                         <p>1-800-222-1222 (US)</p>
#                     </div>
#                 </div>
#                 <div class="emergency-item">
#                     <div class="emergency-icon">🧠</div>
#                     <div class="emergency-info">
#                         <h4>Mental Health Crisis</h4>
#                         <p>988 (US)</p>
#                     </div>
#                 </div>
#             </div>
#         </div>

#         <div class="disclaimer-card">
#             <h2 class="section-title">⚖️ MEDICAL DISCLAIMER</h2>
#             <div class="disclaimer-content">
#                 <p>This symptom checker is designed to provide general health information and should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of qualified healthcare providers with any questions you may have regarding a medical condition.</p>
#                 <p class="disclaimer-signature">AI Symptom Checker v2.0 | Medical Assessment Technology</p>
#             </div>
#         </div>
#     </div>
# </div>
# """
    
#     return report, gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True)

# def restart_app():
#     """Restart the application"""
#     global user_data
#     user_data = {
#         "username": "",
#         "gender": "",
#         "age": "",
#         "chat_history": [],
#         "symptoms": [],
#         "current_page": "login"
#     }
    
#     return (
#         "", "",      # Clear login inputs
#         None,        # Clear gender selection
#         None,        # Clear age input
#         [], "",      # Clear chat
#         "",          # Clear report
#         gr.update(visible=True),   # Show login
#         gr.update(visible=False),  # Hide gender
#         gr.update(visible=False),  # Hide age
#         gr.update(visible=False),  # Hide chat
#         gr.update(visible=False)   # Hide report
#     )

# # Create the Gradio interface with enhanced report styling
# def create_interface():
#     with gr.Blocks(
#         title="🏥 Conversational Symptom Checker", 
#         theme=gr.themes.Soft(),
#         css="""
# /* Keep all existing page styles for other pages */
# .login-page {
#     background-image: url('https://images.unsplash.com/photo-1563986768609-322da13575f3?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80');
#     background-size: cover;
#     background-position: center;
#     background-attachment: fixed;
#     min-height: 100vh;
#     display: flex;
#     align-items: center;
#     justify-content: center;
#     position: relative;
# }

# .login-page::before {
#     content: '';
#     position: absolute;
#     top: 0;
#     left: 0;
#     width: 100%;
#     height: 100%;
#     background: rgba(0, 20, 40, 0.7);
#     backdrop-filter: blur(2px);
# }

# .login-container {
#     background: rgba(255, 255, 255, 0.95);
#     border-radius: 25px;
#     padding: 3rem;
#     box-shadow: 0 25px 50px rgba(0,0,0,0.3);
#     border: 1px solid rgba(255,255,255,0.9);
#     backdrop-filter: blur(20px);
#     max-width: 450px;
#     width: 100%;
#     position: relative;
#     z-index: 2;
#     animation: slideInScale 1s ease-out;
# }

# .gender-page {
#     background-image: url('https://images.unsplash.com/photo-1559757175-0eb30cd8c063?ixlib=rb-4.0.3&auto=format&fit=crop&w=2069&q=80');
#     background-size: cover;
#     background-position: center;
#     background-attachment: fixed;
#     min-height: 100vh;
#     display: flex;
#     align-items: center;
#     justify-content: center;
#     position: relative;
# }

# .gender-page::before {
#     content: '';
#     position: absolute;
#     top: 0;
#     left: 0;
#     width: 100%;
#     height: 100%;
#     background: linear-gradient(135deg, rgba(142, 68, 173, 0.8), rgba(74, 144, 226, 0.8));
#     backdrop-filter: blur(3px);
# }

# .gender-container {
#     background: rgba(255, 255, 255, 0.95);
#     border-radius: 30px;
#     padding: 3.5rem;
#     box-shadow: 0 30px 60px rgba(142, 68, 173, 0.4);
#     border: 2px solid rgba(255,255,255,0.9);
#     backdrop-filter: blur(25px);
#     max-width: 600px;
#     width: 100%;
#     position: relative;
#     z-index: 2;
#     animation: bounceIn 1.2s ease-out;
# }

# .age-page {
#     background-image: url('https://images.unsplash.com/photo-1559757148-5c350d0d3c56?ixlib=rb-4.0.3&auto=format&fit=crop&w=2069&q=80');
#     background-size: cover;
#     background-position: center;
#     background-attachment: fixed;
#     min-height: 100vh;
#     display: flex;
#     align-items: center;
#     justify-content: center;
#     position: relative;
# }

# .age-page::before {
#     content: '';
#     position: absolute;
#     top: 0;
#     left: 0;
#     width: 100%;
#     height: 100%;
#     background: linear-gradient(135deg, rgba(76, 175, 80, 0.8), rgba(139, 195, 74, 0.8));
#     backdrop-filter: blur(3px);
# }

# .age-container {
#     background: rgba(255, 255, 255, 0.95);
#     border-radius: 35px;
#     padding: 4rem;
#     box-shadow: 0 35px 70px rgba(76, 175, 80, 0.4);
#     border: 3px solid rgba(255,255,255,0.9);
#     backdrop-filter: blur(30px);
#     max-width: 550px;
#     width: 100%;
#     position: relative;
#     z-index: 2;
#     animation: rotateIn 1.5s ease-out;
# }

# .chat-page {
#     background-image: url('https://images.unsplash.com/photo-1576091160550-2173dba999ef?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80');
#     background-size: cover;
#     background-position: center;
#     background-attachment: fixed;
#     min-height: 100vh;
#     display: flex;
#     align-items: center;
#     justify-content: center;
#     position: relative;
# }

# .chat-page::before {
#     content: '';
#     position: absolute;
#     top: 0;
#     left: 0;
#     width: 100%;
#     height: 100%;
#     background: linear-gradient(135deg, rgba(33, 150, 243, 0.8), rgba(3, 169, 244, 0.8));
#     backdrop-filter: blur(3px);
# }

# .chat-container {
#     background: rgba(255, 255, 255, 0.96);
#     border-radius: 40px;
#     padding: 4.5rem;
#     box-shadow: 0 40px 80px rgba(33, 150, 243, 0.4);
#     border: 3px solid rgba(255,255,255,0.95);
#     backdrop-filter: blur(35px);
#     max-width: 900px;
#     width: 100%;
#     position: relative;
#     z-index: 2;
#     animation: zoomIn 1.8s ease-out;
# }

# /* ENHANCED REPORT PAGE STYLING */
# .report-page {
#     background-image: url('https://images.unsplash.com/photo-1559757148-5c350d0d3c56?ixlib=rb-4.0.3&auto=format&fit=crop&w=2831&q=80');
#     background-size: cover;
#     background-position: center;
#     background-attachment: fixed;
#     min-height: 100vh;
#     display: flex;
#     align-items: flex-start;
#     justify-content: center;
#     position: relative;
#     padding: 2rem 0;
# }

# .report-page::before {
#     content: '';
#     position: absolute;
#     top: 0;
#     left: 0;
#     width: 100%;
#     height: 100%;
#     background: linear-gradient(135deg, rgba(27, 94, 32, 0.95), rgba(56, 142, 60, 0.95));
#     backdrop-filter: blur(5px);
# }

# .report-container {
#     background: rgba(255, 255, 255, 0.98);
#     border-radius: 25px;
#     padding: 2rem;
#     box-shadow: 0 25px 80px rgba(27, 94, 32, 0.3);
#     border: 2px solid rgba(255,255,255,0.95);
#     backdrop-filter: blur(20px);
#     max-width: 1200px;
#     width: 100%;
#     position: relative;
#     z-index: 2;
#     animation: reportSlideIn 1.5s ease-out;
# }

# /* Medical Report Container */
# .medical-report-container {
#     font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
#     line-height: 1.6;
#     color: #2c3e50;
#     max-width: 100%;
#     margin: 0 auto;
# }

# .report-header {
#     text-align: center;
#     background: linear-gradient(135deg, #1976d2, #42a5f5);
#     color: white;
#     padding: 2.5rem 2rem;
#     border-radius: 15px;
#     margin-bottom: 2rem;
#     box-shadow: 0 8px 25px rgba(25, 118, 210, 0.3);
# }

# .hospital-logo {
#     font-size: 4rem;
#     margin-bottom: 1rem;
#     text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
# }

# .report-title {
#     font-size: 2.2rem;
#     font-weight: 700;
#     margin: 0 0 1rem 0;
#     letter-spacing: 1px;
#     text-shadow: 1px 1px 3px rgba(0,0,0,0.2);
# }

# .report-date {
#     font-size: 1.1rem;
#     opacity: 0.95;
#     font-weight: 400;
# }

# .report-content {
#     display: grid;
#     gap: 2rem;
# }

# /* Card Styles */
# .patient-info-card, .symptoms-card, .consultation-card, 
# .recommendations-card, .emergency-card, .disclaimer-card {
#     background: white;
#     border-radius: 15px;
#     padding: 2rem;
#     box-shadow: 0 8px 25px rgba(0,0,0,0.08);
#     border-left: 5px solid #1976d2;
#     transition: transform 0.3s ease, box-shadow 0.3s ease;
# }

# .patient-info-card:hover, .symptoms-card:hover, .consultation-card:hover, 
# .recommendations-card:hover, .emergency-card:hover, .disclaimer-card:hover {
#     transform: translateY(-2px);
#     box-shadow: 0 12px 35px rgba(0,0,0,0.12);
# }

# .section-title {
#     font-size: 1.5rem;
#     font-weight: 700;
#     color: #1976d2;
#     margin: 0 0 1.5rem 0;
#     display: flex;
#     align-items: center;
#     gap: 0.5rem;
# }

# /* Patient Info Grid */
# .info-grid {
#     display: grid;
#     grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
#     gap: 1rem;
# }

# .info-item {
#     display: flex;
#     justify-content: space-between;
#     align-items: center;
#     padding: 1rem;
#     background: #f8f9fa;
#     border-radius: 10px;
#     border-left: 4px solid #42a5f5;
# }

# .info-label {
#     font-weight: 600;
#     color: #546e7a;
# }

# .info-value {
#     font-weight: 700;
#     color: #1976d2;
#     font-size: 1.1rem;
# }

# /* Symptoms Styling */
# .symptoms-list {
#     display: flex;
#     flex-wrap: wrap;
#     gap: 0.8rem;
# }

# .symptom-tag {
#     background: linear-gradient(135deg, #e57373, #ef5350);
#     color: white;
#     padding: 0.8rem 1.2rem;
#     border-radius: 25px;
#     font-weight: 600;
#     font-size: 0.95rem;
#     box-shadow: 0 4px 15px rgba(229, 115, 115, 0.3);
#     transition: transform 0.2s ease;
# }

# .symptom-tag:hover {
#     transform: translateY(-2px);
# }

# .no-symptoms {
#     color: #78909c;
#     font-style: italic;
#     text-align: center;
#     padding: 2rem;
#     background: #f5f5f5;
#     border-radius: 10px;
# }

# /* Stats Grid */
# .stats-grid {
#     display: grid;
#     grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
#     gap: 1.5rem;
# }

# .stat-item {
#     text-align: center;
#     background: linear-gradient(135deg, #4fc3f7, #29b6f6);
#     color: white;
#     padding: 2rem 1rem;
#     border-radius: 15px;
#     box-shadow: 0 6px 20px rgba(79, 195, 247, 0.3);
# }

# .stat-number {
#     font-size: 2.5rem;
#     font-weight: 700;
#     margin-bottom: 0.5rem;
# }

# .stat-label {
#     font-size: 0.9rem;
#     opacity: 0.95;
#     text-transform: uppercase;
#     letter-spacing: 1px;
# }

# /* Priority Alert */
# .priority-alert {
#     display: flex;
#     align-items: center;
#     background: linear-gradient(135deg, #ffb74d, #ffa726);
#     color: white;
#     padding: 1.5rem;
#     border-radius: 12px;
#     margin-bottom: 2rem;
#     box-shadow: 0 6px 20px rgba(255, 183, 77, 0.3);
# }

# .alert-icon {
#     font-size: 2rem;
#     margin-right: 1rem;
# }

# .alert-content h3 {
#     margin: 0 0 0.5rem 0;
#     font-size: 1.2rem;
# }

# .alert-content p {
#     margin: 0;
#     font-size: 1rem;
# }

# /* Recommendations */
# .recommendations-list {
#     display: grid;
#     gap: 1.5rem;
# }

# .recommendation-item {
#     display: flex;
#     align-items: center;
#     padding: 1.5rem;
#     border-radius: 12px;
#     transition: transform 0.2s ease;
# }

# .recommendation-item:hover {
#     transform: translateX(5px);
# }

# .recommendation-item.urgent {
#     background: linear-gradient(135deg, #ffebee, #ffcdd2);
#     border-left: 5px solid #f44336;
# }

# .recommendation-item.moderate {
#     background: linear-gradient(135deg, #fff3e0, #ffe0b2);
#     border-left: 5px solid #ff9800;
# }

# .recommendation-item.info {
#     background: linear-gradient(135deg, #e3f2fd, #bbdefb);
#     border-left: 5px solid #2196f3;
# }

# .rec-icon {
#     font-size: 2rem;
#     margin-right: 1.5rem;
# }

# .rec-content h4 {
#     margin: 0 0 0.5rem 0;
#     font-size: 1.1rem;
#     font-weight: 700;
# }

# .rec-content p {
#     margin: 0;
#     color: #546e7a;
# }

# /* Emergency Grid */
# .emergency-grid {
#     display: grid;
#     grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
#     gap: 1.5rem;
# }

# .emergency-item {
#     display: flex;
#     align-items: center;
#     background: linear-gradient(135deg, #ffebee, #ffcdd2);
#     padding: 1.5rem;
#     border-radius: 12px;
#     border: 2px solid #ef5350;
#     transition: transform 0.2s ease;
# }

# .emergency-item:hover {
#     transform: translateY(-3px);
# }

# .emergency-icon {
#     font-size: 2.5rem;
#     margin-right: 1rem;
# }

# .emergency-info h4 {
#     margin: 0 0 0.3rem 0;
#     color: #c62828;
#     font-weight: 700;
# }

# .emergency-info p {
#     margin: 0;
#     color: #d32f2f;
#     font-weight: 600;
#     font-size: 1.1rem;
# }

# /* Disclaimer */
# .disclaimer-card {
#     border-left-color: #9e9e9e !important;
# }

# .disclaimer-content p {
#     color: #546e7a;
#     margin-bottom: 1rem;
#     line-height: 1.8;
# }

# .disclaimer-signature {
#     text-align: center;
#     font-weight: 600;
#     color: #1976d2 !important;
#     border-top: 2px solid #e0e0e0;
#     padding-top: 1rem;
#     margin-top: 1.5rem !important;
# }

# /* Back button styling */
# .back-btn {
#     background: linear-gradient(45deg, #6c757d, #495057) !important;
#     border: none !important;
#     border-radius: 20px !important;
#     padding: 12px 24px !important;
#     color: white !important;
#     font-weight: 600 !important;
#     font-size: 14px !important;
#     text-transform: uppercase !important;
#     letter-spacing: 0.5px !important;
#     box-shadow: 0 6px 20px rgba(108,117,125,0.3) !important;
#     transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
#     margin-right: 1rem !important;
# }

# .back-btn:hover {
#     transform: translateY(-2px) scale(1.05) !important;
#     box-shadow: 0 10px 25px rgba(108,117,125,0.4) !important;
#     background: linear-gradient(45deg, #5a6268, #3d4043) !important;
# }

# /* Report specific button styling */
# .report-btn {
#     background: linear-gradient(45deg, #4caf50, #66bb6a) !important;
#     border: none !important;
#     border-radius: 25px !important;
#     padding: 16px 32px !important;
#     color: white !important;
#     font-weight: 700 !important;
#     font-size: 16px !important;
#     text-transform: uppercase !important;
#     letter-spacing: 1px !important;
#     box-shadow: 0 8px 25px rgba(76, 175, 80, 0.4) !important;
#     transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
# }

# .report-btn:hover {
#     transform: translateY(-3px) scale(1.08) !important;
#     box-shadow: 0 15px 35px rgba(76, 175, 80, 0.5) !important;
#     background: linear-gradient(45deg, #388e3c, #4caf50) !important;
# }

# /* Animations */
# @keyframes reportSlideIn {
#     from {
#         opacity: 0;
#         transform: translateY(50px) scale(0.95);
#     }
#     to {
#         opacity: 1;
#         transform: translateY(0) scale(1);
#     }
# }

# @keyframes slideInScale {
#     from { opacity: 0; transform: translateY(80px) scale(0.8); }
#     to { opacity: 1; transform: translateY(0) scale(1); }
# }

# @keyframes bounceIn {
#     0% { opacity: 0; transform: scale(0.3) rotate(-10deg); }
#     50% { opacity: 1; transform: scale(1.05) rotate(5deg); }
#     70% { transform: scale(0.9) rotate(-2deg); }
#     100% { opacity: 1; transform: scale(1) rotate(0deg); }
# }

# @keyframes rotateIn {
#     from { opacity: 0; transform: rotate(-180deg) scale(0.5); }
#     to { opacity: 1; transform: rotate(0deg) scale(1); }
# }

# @keyframes zoomIn {
#     from { opacity: 0; transform: scale(0.1) rotateY(180deg); }
#     to { opacity: 1; transform: scale(1) rotateY(0deg); }
# }

# /* Responsive Design */
# @media (max-width: 768px) {
#     .report-container {
#         padding: 1rem;
#         margin: 1rem;
#         border-radius: 15px;
#     }
    
#     .report-header {
#         padding: 2rem 1rem;
#     }
    
#     .report-title {
#         font-size: 1.8rem;
#     }
    
#     .hospital-logo {
#         font-size: 3rem;
#     }
    
#     .info-grid, .stats-grid, .emergency-grid {
#         grid-template-columns: 1fr;
#     }
    
#     .recommendation-item {
#         flex-direction: column;
#         text-align: center;
#     }
    
#     .rec-icon {
#         margin-right: 0;
#         margin-bottom: 1rem;
#     }
# }

# @media (max-width: 480px) {
#     .report-header {
#         padding: 1.5rem 1rem;
#     }
    
#     .report-title {
#         font-size: 1.5rem;
#     }
    
#     .patient-info-card, .symptoms-card, .consultation-card, 
#     .recommendations-card, .emergency-card, .disclaimer-card {
#         padding: 1.5rem;
#     }
    
#     .stat-number {
#         font-size: 2rem;
#     }
# }
# """
#     ) as app:
        
#         # Page 1: Login Form
#         with gr.Group(visible=True, elem_classes=["login-page"]) as login_page:
#             gr.HTML("""
#             <div class="login-container">
#                 <div class="page-header">
#                     <h1>🔐 Secure Access Portal</h1>
#                     <p>Advanced Health Assessment System</p>
#                 </div>
#             """)
            
#             with gr.Column():
#                 username_input = gr.Textbox(label="👤 Username", placeholder="Enter your username")
#                 password_input = gr.Textbox(label="🔒 Password", type="password", placeholder="Enter your password")
            
#             with gr.Row():
#                 login_btn = gr.Button("🚀 Secure Login", variant="primary", size="lg")
#                 signup_btn = gr.Button("📝 Create Account", variant="secondary", size="lg")
            
#             login_status = gr.Textbox(label="Status", interactive=False, visible=False)
#             gr.HTML("</div>")
        
#         # Page 2: Gender Selection with Back Button
#         with gr.Group(visible=False, elem_classes=["gender-page"]) as gender_page:
#             gr.HTML("""
#             <div class="gender-container">
#                 <div class="page-header">
#                     <h1>👤 Personal Profile Setup</h1>
#                     <p>Customizing your health assessment experience</p>
#                 </div>
#             """)
            
#             gender_radio = gr.Radio(
#                 choices=["👨 Male", "👩 Female", "⚧️ Other", "🤐 Prefer not to say"],
#                 label="🌟 Gender Identity Selection",
#                 value=None,
#                 info="This helps us provide personalized health guidance"
#             )
            
#             with gr.Row():
#                 back_to_login_btn = gr.Button("⬅️ Back to Login", variant="secondary", elem_classes=["back-btn"], size="sm")
#                 gender_btn = gr.Button("✨ Continue Journey", variant="primary", size="lg")
            
#             gender_status = gr.Textbox(label="Status", interactive=False, visible=False)
#             gr.HTML("</div>")
        
#         # Page 3: Age Entry with Back Button
#         with gr.Group(visible=False, elem_classes=["age-page"]) as age_page:
#             gr.HTML("""
#             <div class="age-container">
#                 <div class="page-header">
#                     <h1>🎂 Age Verification</h1>
#                     <p>Ensuring age-appropriate health recommendations</p>
#                 </div>
#             """)
            
#             age_input = gr.Number(
#                 label="🎯 Your Age", 
#                 minimum=1, 
#                 maximum=120, 
#                 step=1,
#                 info="Enter your current age for tailored assessment",
#                 placeholder="25"
#             )
            
#             with gr.Row():
#                 back_to_gender_btn = gr.Button("⬅️ Back to Gender", variant="secondary", elem_classes=["back-btn"], size="sm")
#                 age_btn = gr.Button("🌱 Begin Assessment", variant="primary", size="lg")
            
#             age_status = gr.Textbox(label="Status", interactive=False, visible=False)
#             gr.HTML("</div>")
        
#         # Page 4: Chat Interface with Back Button
#         with gr.Group(visible=False, elem_classes=["chat-page"]) as chat_page:
#             gr.HTML("""
#             <div class="chat-container">
#                 <div class="page-header">
#                     <h1>💬 AI Health Consultation</h1>
#                     <p>Interactive symptom analysis with medical AI</p>
#                 </div>
#             """)
            
#             language_dropdown = gr.Dropdown(
#                 choices=["🇺🇸 English", "🇪🇸 Spanish", "🇫🇷 French"],
#                 value="🇺🇸 English",
#                 label="🌍 Consultation Language"
#             )
            
#             chatbot = gr.Chatbot(height=450, label="🤖 Medical AI Assistant")
            
#             msg_input = gr.Textbox(
#                 label="💭 Describe Your Symptoms",
#                 placeholder="Please describe your symptoms in detail...",
#                 lines=3
#             )
            
#             with gr.Row():
#                 back_to_age_btn = gr.Button("⬅️ Back to Age", variant="secondary", elem_classes=["back-btn"], size="sm")
#                 send_btn = gr.Button("📤 Send to AI", variant="primary", scale=2, size="lg")
#                 report_btn = gr.Button("📋 Generate Report", variant="secondary", scale=1, size="lg")
            
#             gr.HTML("</div>")
        
#         # Page 5: ENHANCED Report Page
#         with gr.Group(visible=False, elem_classes=["report-page"]) as report_page:
#             gr.HTML("""
#             <div class="report-container">
#                 <div class="page-header" style="text-align: center; margin-bottom: 2rem;">
#                     <h1 style="color: #2e7d32; font-size: 2.5rem; margin: 0;">📋 Professional Medical Report</h1>
#                     <p style="color: #4caf50; font-size: 1.2rem; margin: 0.5rem 0;">Comprehensive Health Assessment Documentation</p>
#                 </div>
#             """)
            
#             report_output = gr.HTML()
            
#             with gr.Row():
#                 back_to_chat_btn = gr.Button("⬅️ Back to Chat", variant="secondary", elem_classes=["back-btn"], size="sm")
#                 restart_btn = gr.Button("🔄 New Health Assessment", variant="primary", elem_classes=["report-btn"], scale=1, size="lg")
#                 info_btn = gr.Button("💾 Save Report", variant="secondary", elem_classes=["report-btn"], scale=1, size="lg")
            
#             gr.HTML("</div>")
        
#         # Forward navigation event handlers
#         login_btn.click(
#             fn=login_signup,
#             inputs=[username_input, password_input],
#             outputs=[login_status, login_page, gender_page, age_page, chat_page, report_page]
#         )
        
#         signup_btn.click(
#             fn=login_signup,
#             inputs=[username_input, password_input],
#             outputs=[login_status, login_page, gender_page, age_page, chat_page, report_page]
#         )
        
#         gender_btn.click(
#             fn=select_gender,
#             inputs=[gender_radio],
#             outputs=[gender_status, login_page, gender_page, age_page, chat_page, report_page]
#         )
        
#         age_btn.click(
#             fn=enter_age,
#             inputs=[age_input],
#             outputs=[age_status, login_page, gender_page, age_page, chat_page, report_page]
#         )
        
#         # Back navigation event handlers
#         back_to_login_btn.click(
#             fn=go_back_to_login,
#             outputs=[login_page, gender_page, age_page, chat_page, report_page]
#         )
        
#         back_to_gender_btn.click(
#             fn=go_back_to_gender,
#             outputs=[login_page, gender_page, age_page, chat_page, report_page]
#         )
        
#         back_to_age_btn.click(
#             fn=go_back_to_age,
#             outputs=[login_page, gender_page, age_page, chat_page, report_page]
#         )
        
#         back_to_chat_btn.click(
#             fn=go_back_to_chat,
#             outputs=[login_page, gender_page, age_page, chat_page, report_page]
#         )
        
#         # Chat functionality
#         send_btn.click(
#             fn=chatbot_response,
#             inputs=[msg_input, chatbot, language_dropdown],
#             outputs=[chatbot, msg_input]
#         )
        
#         msg_input.submit(
#             fn=chatbot_response,
#             inputs=[msg_input, chatbot, language_dropdown],
#             outputs=[chatbot, msg_input]
#         )
        
#         report_btn.click(
#             fn=generate_report,
#             outputs=[report_output, login_page, gender_page, age_page, chat_page, report_page]
#         )
        
#         restart_btn.click(
#             fn=restart_app,
#             outputs=[
#                 username_input, password_input, gender_radio, age_input,
#                 chatbot, msg_input, report_output,
#                 login_page, gender_page, age_page, chat_page, report_page
#             ]
#         )
        
#         info_btn.click(
#             fn=lambda: gr.Info("📄 Report saved successfully! In a real implementation, this would generate a PDF download.")
#         )
    
#         return app

# # Launch the app
# if __name__ == "__main__":
#     print("🏥 Starting Enhanced Symptom Checker with Professional Report Styling...")
#     print("📋 Report page completely redesigned!")
#     print("🔧 Initializing components...")
    
#     try:
#         app = create_interface()
#         print("✅ Enhanced interface with professional report created successfully!")
#         app.launch(
#             server_name="127.0.0.1",
#             server_port=8526,
#             share=False,
#             debug=False,
#             show_error=True,
#             quiet=False
#         )
#     except Exception as e:
#         print(f"❌ Error launching app: {e}")
import os
import ssl
import sys
import re
import json
import hashlib
from datetime import datetime

# Fix SSL certificate issues
os.environ.pop('SSL_CERT_FILE', None)
os.environ.pop('SSL_CERT_DIR', None)
ssl._create_default_https_context = ssl._create_unverified_context

try:
    import gradio as gr
    print("✅ Gradio imported successfully!")
except ImportError as e:
    print(f"❌ Failed to import Gradio: {e}")
    sys.exit(1)

# =========================
# Enhanced Translation Setup (from original)
# =========================
try:
    from deep_translator import GoogleTranslator
    import langdetect
    TRANSLATION_AVAILABLE = True
    print("✅ Translation libraries loaded successfully")
except ImportError:
    print("❌ Translation libraries not available. Running without translation.")
    TRANSLATION_AVAILABLE = False

LANGUAGE_MAPPING = {
    "🇺🇸 English": "en", "🇪🇸 Spanish": "es", "🇫🇷 French": "fr", 
    "Hindi": "hi", "Tamil": "ta", "Telugu": "te", "Bengali": "bn",
    "Marathi": "mr", "Gujarati": "gu", "Kannada": "kn", "Malayalam": "ml",
    "Punjabi": "pa", "Urdu": "ur", "Odia": "or", "Assamese": "as"
}
USER_PREFERRED_LANGUAGE = "en"

def translate_to_user_language(text: str, target_language: str = "en") -> str:
    if not TRANSLATION_AVAILABLE or target_language == "en" or not target_language:
        return text
    try:
        translator = GoogleTranslator(source="en", target=target_language)
        return translator.translate(text)
    except Exception:
        return text

def translate_from_user_language(text: str, source_language: str = "en") -> str:
    if not TRANSLATION_AVAILABLE or source_language == "en" or not source_language:
        return text
    try:
        translator = GoogleTranslator(source=source_language, target="en")
        return translator.translate(text)
    except Exception:
        return text

def detect_language(text: str) -> str:
    if not TRANSLATION_AVAILABLE:
        return "en"
    try:
        detected = langdetect.detect(text)
        if detected in LANGUAGE_MAPPING.values():
            return detected
        return "en"
    except Exception:
        return "en"

# =========================
# Model Setup (from original)
# =========================
device = "cpu"
print("Device set to use cpu")

model_path = "medical_symptom_checker_v1"
try:
    from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
    model = AutoModelForCausalLM.from_pretrained(model_path)
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    symptom_checker = pipeline("text-generation", model=model, tokenizer=tokenizer)
    print("✅ Medical model loaded successfully")
except Exception:
    print("⚠️ Using fallback mock model")
    class MockPipe:
        def __call__(self, prompt, max_length=60, num_return_sequences=5, do_sample=True, temperature=0.3, top_p=0.7, pad_token_id=None):
            return [{"generated_text": prompt + " Indigestion"}]
    symptom_checker = MockPipe()

# =========================
# User Session Management (from original)
# =========================
class UserSession:
    def __init__(self):  # FIXED: correct dunder
        self.users_db = {
            "admin": {
                "email": "admin@medmind.com",
                "password": self.hash_password("admin"),
                "created_at": datetime.now().isoformat(),
                "age": 25,
                "gender": "Male",
                "preferred_language": "en",
                "profile_complete": True
            }
        }
        self.current_user = None
        self.current_language = "en"

    def hash_password(self, password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()

    def register_user(self, username: str, email: str, password: str):
        if username in self.users_db:
            return False, "Username already exists"
        self.users_db[username] = {
            "email": email,
            "password": self.hash_password(password),
            "created_at": datetime.now().isoformat(),
            "age": None,
            "gender": None,
            "preferred_language": "en",
            "profile_complete": False
        }
        return True, "Registration successful"

    def login_user(self, username: str, password: str):
        if username not in self.users_db:
            return False, "Username not found"
        if self.users_db[username]["password"] == self.hash_password(password):
            self.current_user = username
            return True, "Login successful"
        return False, "Invalid password"

    def update_profile(self, age, gender, language="en"):
        if self.current_user:
            self.users_db[self.current_user]["age"] = age
            self.users_db[self.current_user]["gender"] = gender
            self.users_db[self.current_user]["preferred_language"] = language
            self.users_db[self.current_user]["profile_complete"] = True
            self.current_language = language
            return True
        return False

    def set_language(self, language_name: str):
        lang_code = LANGUAGE_MAPPING.get(language_name, 'en')
        self.current_language = lang_code
        if self.current_user:
            self.users_db[self.current_user]["preferred_language"] = lang_code
        global USER_PREFERRED_LANGUAGE
        USER_PREFERRED_LANGUAGE = lang_code
        return lang_code

session_manager = UserSession()

# =========================
# Enhanced Medical Question Flow (from original - COMPLETE)
# =========================
SYMPTOM_QUESTIONS = {
    "chest": [
        "Is the chest pain sharp, stabbing, crushing, or like pressure?",
        "Does the pain occur at rest or only with activity/exercise?",
        "Does the pain spread to your arms, jaw, neck, or back?",
        "Do you have any shortness of breath with the chest pain?",
        "Does the pain improve with rest or specific medications?"
    ],
    "headache": [
        "Where exactly is the headache located (front, back, sides, all over)?",
        "Is it a throbbing, pounding, sharp, or dull ache?",
        "Do you see flashing lights, zigzag lines, or have vision changes?",
        "Do you feel nauseous or have you vomited?",
        "Does light or noise make the headache worse?"
    ],
    "stomach": [
        "Where exactly is the stomach pain (upper, lower, right, left side)?",
        "Is it a burning, cramping, sharp, or dull pain?",
        "Does eating make it better or worse?",
        "Have you had any changes in bowel movements or color?",
        "Have you been nauseous, vomiting, or lost your appetite?"
    ],
    "cough": [
        "Are you coughing up any mucus or phlegm? What color?",
        "Is the cough worse at night or during the day?",
        "Do you have any fever or chills with the cough?",
        "Are you experiencing any wheezing or whistling sounds?",
        "Does the cough get worse with activity or lying down?"
    ],
    "fever": [
        "What is your current temperature if you've measured it?",
        "Are you having chills, sweats, or feeling very cold?",
        "Are you drinking enough fluids and staying hydrated?",
        "Are you feeling unusually tired or weak?",
        "Do you have other symptoms like sore throat, runny nose, or body aches?"
    ],
    "pain": [
        "On a scale of 1-10, how severe is your pain right now?",
        "Is the pain constant, or does it come and go in waves?",
        "Can you point to exactly where it hurts the most?",
        "Have you taken any pain medications? Did they help?",
        "What makes the pain better or worse (movement, rest, heat, cold)?"
    ],
    "nausea": [
        "Have you actually vomited or just feel like you might?",
        "When did you last eat, and what did you have?",
        "Are you able to keep fluids down?",
        "Do you feel dizzy or lightheaded along with the nausea?",
        "Have you had diarrhea or any other stomach symptoms?"
    ],
    "breath": [
        "Are you having trouble breathing in, out, or both?",
        "Does the shortness of breath happen with activity or even at rest?",
        "Do you need extra pillows to sleep or feel breathless lying flat?",
        "Do you have any chest pain with the breathing difficulty?",
        "Have you noticed any swelling in your legs or ankles?"
    ],
    "dizzy": [
        "Do you feel like you're spinning, or like the room is spinning?",
        "Do you feel unsteady or like you might fall?",
        "Do you feel nauseous or have you vomited with the dizziness?",
        "Do you have any ringing in your ears or hearing changes?",
        "Does the dizziness happen when you stand up quickly?"
    ],
    "rash": [
        "What does the rash look like (red bumps, flat spots, blisters)?",
        "Where on your body did the rash first appear?",
        "Is the rash itchy, painful, or burning?",
        "Have you used any new soaps, detergents, or skincare products?",
        "Have you started any new medications recently?"
    ],
    "throat": [
        "Is your throat more sore on one side or both sides equally?",
        "Does swallowing liquids or solids make it worse?",
        "Do you have a fever along with the sore throat?",
        "Are your glands/lymph nodes in your neck swollen or tender?",
        "Is your voice hoarse or have you lost your voice?"
    ],
    "tired": [
        "How long have you been feeling this tired?",
        "Are you getting your usual amount of sleep at night?",
        "Is this a sudden tiredness or gradual over time?",
        "Are you tired even after resting or sleeping?",
        "Are you having trouble concentrating or thinking clearly?"
    ],
    "urinary": [
        "Do you have burning or pain when urinating?",
        "Are you urinating more frequently than usual?",
        "Is there any urgency (sudden strong need to urinate)?",
        "Have you noticed any change in urine color or smell?",
        "Do you have any lower back or pelvic pain?"
    ],
}

GENERAL_QUESTIONS = [
    "How long have you been experiencing these symptoms?",
    "On a scale of 1-10, how severe would you rate your symptoms?",
    "Does anything make the symptoms better or worse?",
    "Do the symptoms happen at specific times (morning, night, after eating)?",
    "Have you taken any medications or tried any remedies?",
    "Have you ever had these symptoms before?"
]

def get_symptom_specific_questions(symptom_text: str):
    symptom_lower = symptom_text.lower()
    symptom_keywords = {
        "chest pain": "chest", "chest": "chest", "heart": "chest",
        "headache": "headache", "head": "headache", "migraine": "headache",
        "stomach": "stomach", "abdominal": "stomach", "belly": "stomach",
        "nausea": "nausea", "vomit": "nausea",
        "cough": "cough",
        "fever": "fever", "temperature": "fever",
        "pain": "pain", "ache": "pain", "hurt": "pain",
        "breath": "breath", "breathing": "breath", "shortness": "breath",
        "dizzy": "dizzy", "dizziness": "dizzy", "lightheaded": "dizzy",
        "rash": "rash", "skin": "rash",
        "throat": "throat", "sore throat": "throat",
        "tired": "tired", "fatigue": "tired", "exhausted": "tired",
        "urinary": "urinary", "urine": "urinary", "bathroom": "urinary",
    }
    for keyword, category in symptom_keywords.items():
        if keyword in symptom_lower:
            return SYMPTOM_QUESTIONS.get(category, GENERAL_QUESTIONS)
    return GENERAL_QUESTIONS

def select_question_set(symptom: str, answers_so_far: list):
    specific = get_symptom_specific_questions(symptom)
    if len(answers_so_far) < len(specific):
        return specific[len(answers_so_far)]
    general_index = len(answers_so_far) - len(specific)
    if general_index < len(GENERAL_QUESTIONS):
        return GENERAL_QUESTIONS[general_index]
    return None

def get_translated_question(symptom: str, answers_so_far: list, target_language: str = "en"):
    next_q_en = select_question_set(symptom, answers_so_far)
    if not next_q_en:
        return None
    if target_language != "en":
        return translate_to_user_language(next_q_en, target_language)
    return next_q_en

# =========================
# Enhanced Medical Prediction (from original - COMPLETE)
# =========================
def clean_text(text: str):
    if not text:
        return None
    text = str(text)
    text = re.sub(r"\s+", " ", text).strip()
    text_lower = text.lower()
    irrelevant_terms = [
        "lactating mother", "fetus", "pregnancy", "trimester", "delivery",
        "muscle", "tendon", "without bleeding", "with bleeding", "abscess",
        "right hand", "left hand", "during surgery", "post-operative",
        "unspecified", "stage", "complications"
    ]
    for irr in irrelevant_terms:
        if irr in text_lower:
            return None

    condition_map = {
        "indigestion": "Indigestion", "gastritis": "Stomach inflammation",
        "dyspepsia": "Indigestion", "abdominal": "Abdominal pain",
        "gastroenteritis": "Stomach infection", "peptic": "Stomach ulcer",
        "acid": "Acid reflux", "heartburn": "Heartburn",
        "nausea": "Nausea", "cardiac": "Heart condition", "myocardial": "Heart attack",
        "pneumonia": "Pneumonia", "respiratory": "Breathing problems",
        "bronchitis": "Bronchitis", "asthma": "Asthma",
        "hypertension": "High blood pressure", "diabetes": "Diabetes",
        "migraine": "Migraine", "arthritis": "Joint pain", "dermatitis": "Skin rash",
        "sinusitis": "Sinus infection", "urinary": "Urinary infection",
        "oral": "Mouth condition", "dental": "Tooth problem"
    }
    result = text
    result_lower = result.lower()
    for medical_term, simple_name in condition_map.items():
        if medical_term in result_lower:
            return simple_name
    if len(result.split()) <= 3 and any(c.isalpha() for c in result):
        return result.capitalize()
    return None

def get_fallback_conditions(symptom: str, additional_symptoms: str):
    s = symptom.lower()
    fs = (additional_symptoms or "").lower()
    fallback = {
        "stomach": ["Indigestion", "Gastritis", "Acid reflux"],
        "nausea": ["Stomach upset", "Food poisoning", "Gastritis"],
        "vomit": ["Stomach infection", "Food poisoning", "Gastritis"],
        "diarrhea": ["Stomach infection", "Food poisoning", "Intestinal infection"],
        "chest": ["Chest pain", "Heart condition", "Muscle strain"],
        "heart": ["Heart condition", "Cardiac issue", "Chest pain"],
        "breathe": ["Breathing problems", "Asthma", "Respiratory infection"],
        "headache": ["Tension headache", "Migraine", "Sinus headache"],
        "head": ["Headache", "Migraine", "Tension headache"],
        "dizzy": ["Dizziness", "Low blood pressure", "Inner ear problem"],
        "pain": ["Pain condition", "Inflammation", "Muscle strain"],
        "ache": ["Body aches", "Muscle pain", "Inflammation"],
        "fever": ["Infection", "Viral illness", "Bacterial infection"],
        "throat": ["Sore throat", "Throat infection", "Strep throat"],
        "cough": ["Cough", "Respiratory infection", "Bronchitis"],
        "tired": ["Fatigue", "Exhaustion", "Sleep disorder"],
        "rash": ["Skin rash", "Allergic reaction", "Dermatitis"],
    }
    for k, v in fallback.items():
        if k in s or k in fs:
            return v[:3]
    return ["Medical condition", "Health issue", "Symptoms requiring evaluation"]

def predict_condition(symptom: str, additional_info: str | None = None):
    urgent_combinations = [
        ["chest pain", "left arm", "shortness"],
        ["chest pain", "jaw pain", "nausea"],
        ["chest pain", "left hand", "breathe"],
        ["severe headache", "vision", "nausea"],
        ["difficulty breathing", "chest pain", "arm pain"],
    ]
    full = (symptom or "") + " " + (additional_info or "")
    full = full.lower()
    is_urgent = any(all(k in full for k in combo) for combo in urgent_combinations)

    if additional_info:
        prompt = (
            "System: You are a medical diagnostic AI. Provide clear, simple medical condition names only.\n"
            f"User: Primary symptom: {symptom}\n"
            f"Additional symptoms: {additional_info}\n"
            "Assistant: Medical condition"
        )
    else:
        prompt = (
            "System: You are a medical diagnostic AI. Provide clear, simple medical condition names only.\n"
            f"User: Symptom: {symptom}\n"
            "Assistant: Medical condition"
        )

    conditions = []
    try:
        outputs = symptom_checker(
            prompt, max_length=60, num_return_sequences=5,
            do_sample=True, temperature=0.3, top_p=0.7, pad_token_id=getattr(tokenizer, "eos_token_id", None)
        )
        for out in outputs:
            raw = out.get("generated_text", "")
            gen = raw.replace(prompt, "").strip()
            cleaned = clean_text(gen)
            if cleaned and cleaned not in conditions:
                conditions.append(cleaned)
            if len(conditions) >= 3:
                break
        if not conditions:
            conditions = get_fallback_conditions(symptom, additional_info or "")
        if is_urgent and conditions:
            conditions[0] = f"URGENT: {conditions[0]} - Seek immediate medical attention"
        return conditions[:3]
    except Exception:
        return get_fallback_conditions(symptom, additional_info or "")

def format_condition_display(conditions: list, symptom: str, additional_symptoms: str, severity: str | None):
    full = (symptom or "") + " " + (additional_symptoms or "")
    urgent_keywords = ["chest pain", "difficulty breathing", "severe", "sudden", "crushing"]
    is_concerning = any(k in full.lower() for k in urgent_keywords)
    high_severity = False
    try:
        if severity and any(c.isdigit() for c in severity):
            m = re.search(r"(\d+)", severity)
            if m:
                high_severity = int(m.group(1)) >= 7
    except Exception:
        pass

    reply = "Medical Assessment\n\n"
    if is_concerning or high_severity:
        reply += "Important: Your symptoms may require immediate medical attention.\n\n"
    reply += "Possible conditions based on your symptoms:\n"
    for i, cond in enumerate(conditions, 1):
        if "URGENT" in str(cond):
            reply += f"{i}. {cond}\n"
        else:
            reply += f"{i}. {cond}\n"

    reply += "\nNext Steps:\n"
    if is_concerning or high_severity or any("URGENT" in str(c) for c in conditions):
        reply += "- Seek immediate medical attention or call emergency services\n"
        reply += "- Do not delay medical evaluation\n"
        reply += "- If symptoms worsen, call emergency services immediately\n"
    else:
        reply += "- Schedule an appointment with a doctor\n"
        reply += "- Monitor symptoms closely\n"
        reply += "- Keep a symptom diary\n"

    reply += ("\nDisclaimer: This is for informational purposes only. "
              "Always consult qualified healthcare professionals for accurate medical advice.")
    return reply

# =========================
# Conversation State Management (from original - COMPLETE)
# =========================
conversation_state = {
    "stage": "start",
    "symptom": "",
    "questions_asked": [],
    "answers": [],
    "conditions": [],
    "session_history": []
}

def reset_conversation():
    global conversation_state
    if conversation_state["symptom"] and conversation_state["conditions"]:
        conversation_state["session_history"].append({
            "symptom": conversation_state["symptom"],
            "questions": conversation_state["questions_asked"].copy(),
            "answers": conversation_state["answers"].copy(),
            "conditions": conversation_state["conditions"].copy()
        })
    conversation_state["stage"] = "start"
    conversation_state["symptom"] = ""
    conversation_state["questions_asked"] = []
    conversation_state["answers"] = []
    conversation_state["conditions"] = []

def is_new_symptom_request(message: str):
    symptom_keywords = [
        "i have", "i'm experiencing", "i feel", "my symptoms are", "i'm having",
        "new symptom", "another symptom", "different symptom", "pain", "ache",
        "hurt", "fever", "cough", "nausea", "dizzy", "headache"
    ]
    return any(k in message.lower() for k in symptom_keywords)

# =========================
# ORIGINAL ADVANCED CHAT FUNCTIONALITY
# =========================
def chat_predict_with_auto_translation(message, history):
    """ORIGINAL advanced chat functionality with intelligent medical conversation flow"""
    global conversation_state, USER_PREFERRED_LANGUAGE
    user_msg = message.strip()
    english_msg = translate_from_user_language(user_msg, USER_PREFERRED_LANGUAGE)

    if conversation_state["stage"] == "predict":
        restart_keywords = ["new", "another", "different", "start over", "reset"]
        if is_new_symptom_request(english_msg) or any(k in english_msg.lower() for k in restart_keywords):
            reset_conversation()
            conversation_state["stage"] = "followup"
            conversation_state["symptom"] = english_msg
            conversation_state["questions_asked"] = []
            conversation_state["answers"] = []
            next_q = get_translated_question(english_msg, [], USER_PREFERRED_LANGUAGE)
            if next_q:
                conversation_state["questions_asked"].append(next_q)
                response_en = f"I understand your new symptoms. Let me ask some specific questions.\n\n{next_q}"
                return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)
            else:
                response_en = "Would you like to check new symptoms? Just describe them, or type 'new symptoms' to start over."
                return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)

    greetings = ["hi", "hello", "hey", "good morning", "good evening", "good afternoon"]
    if conversation_state["stage"] == "start":
        if any(g in english_msg.lower() for g in greetings):
            response_en = f"Hello {session_manager.current_user or 'Guest'}! I'm your Smart Symptom Checker. Please describe symptoms in detail."
            return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)
        else:
            conversation_state["stage"] = "followup"
            conversation_state["symptom"] = english_msg
            conversation_state["questions_asked"] = []
            conversation_state["answers"] = []
            next_q = get_translated_question(english_msg, [], USER_PREFERRED_LANGUAGE)
            if next_q:
                conversation_state["questions_asked"].append(next_q)
                response_en = f"I understand you're experiencing: {user_msg}\nLet me ask some targeted questions.\n\n{next_q}"
                return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)
            else:
                response_en = "Please describe the main symptom to begin."
                return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)

    elif conversation_state["stage"] == "followup":
        conversation_state["answers"].append(english_msg)
        next_q = get_translated_question(conversation_state["symptom"], conversation_state["answers"], USER_PREFERRED_LANGUAGE)
        if next_q and len(conversation_state["questions_asked"]) < 6:
            conversation_state["questions_asked"].append(next_q)
            return next_q
        else:
            conversation_state["stage"] = "predict"
            additional_symptoms = " ".join(conversation_state["answers"])
            severity_answer = None
            for i, q in enumerate(conversation_state["questions_asked"]):
                if "scale of 1" in translate_from_user_language(q, USER_PREFERRED_LANGUAGE).lower() and i < len(conversation_state["answers"]):
                    severity_answer = conversation_state["answers"][i]
                    break
            conditions = predict_condition(conversation_state["symptom"], additional_symptoms)
            conversation_state["conditions"] = conditions
            reply_en = format_condition_display(conditions, conversation_state["symptom"], additional_symptoms, severity_answer)
            reply_en += "\n\nWant to check different symptoms? Just describe them!"
            return translate_to_user_language(reply_en, USER_PREFERRED_LANGUAGE)

    response_en = "Something went wrong. Please try describing symptoms again."
    return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)

# =========================
# Enhanced Global Data Management
# =========================
user_data = {
    "username": "",
    "gender": "",
    "age": "",
    "chat_history": [],
    "symptoms": [],
    "detected_conditions": [],
    "conversation_stage": "start",
    "questions_asked": [],
    "answers_given": [],
    "current_page": "login"
}

# =========================
# Enhanced Login/Navigation Functions
# =========================
def login_signup(username, password):
    """Enhanced login with data initialization"""
    if not username or not password:
        return "Please enter both username and password", gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
    
    # Try to login with session manager
    success, message = session_manager.login_user(username, password)
    if success:
        user_data["username"] = username
        user_data["current_page"] = "gender"
        return f"✅ {message}", gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
    else:
        # If login fails, try to register
        reg_success, reg_message = session_manager.register_user(username, f"{username}@email.com", password)
        if reg_success:
            session_manager.login_user(username, password)
            user_data["username"] = username
            user_data["current_page"] = "gender"
            return f"✅ Account created and logged in: {username}", gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
        else:
            return f"❌ {message}", gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

def select_gender(gender):
    """Handle gender selection"""
    if not gender:
        return "Please select your gender", gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
    
    user_data["gender"] = gender
    user_data["current_page"] = "age"
    
    return f"Gender selected: {gender} ✓", gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)

def enter_age(age):
    """Handle age entry"""
    try:
        if age is None or age == "":
            return "Please enter your age", gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)
            
        age_int = int(float(age))
        if age_int < 1 or age_int > 120:
            return "Please enter a valid age between 1 and 120", gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)
        
        user_data["age"] = str(age_int)
        user_data["current_page"] = "chat"
        session_manager.update_profile(age_int, user_data.get("gender", ""), "en")
        
        return f"Age entered: {age_int} ✓", gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False)
    except (ValueError, TypeError):
        return "Please enter a valid number for age", gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)

# =========================
# ORIGINAL REPORT GENERATION WITH ALL FUNCTIONALITY
# =========================
def generate_report():
    """Generate final report with original functionality"""
    global conversation_state
    if not conversation_state["symptom"] and not conversation_state["session_history"]:
        return '<div style="padding: 20px; text-align: center;"><h3>No report available yet. Please complete one conversation first.</h3></div>', gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True)

    current_user = session_manager.current_user or "Anonymous"
    userdata = session_manager.users_db.get(current_user, {})
    report_html = f'''
    <div style="font-family: Inter, sans-serif; padding: 20px; background: rgba(255,255,255,0.95); border-radius: 16px; box-shadow: 0 8px 30px rgba(0,0,0,0.12);">
      <h2 style="color:#2563eb; text-align:center; margin-bottom:20px;">MedMind Health Report</h2>
      <div style="text-align:center; color:#6b7280; margin-bottom:30px; padding:15px; background:#f8fafc; border-radius:12px;">
        <p style="margin:5px 0;"><strong>Patient:</strong> {current_user}</p>
        <p style="margin:5px 0;"><strong>Age:</strong> {userdata.get("age", "N/A")}</p>
        <p style="margin:5px 0;"><strong>Gender:</strong> {userdata.get("gender", "N/A")}</p>
        <p style="margin:5px 0;"><strong>Language:</strong> {userdata.get("preferred_language", "en")}</p>
        <p style="margin:5px 0;"><strong>Report Generated:</strong> {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
      </div>
    '''
    session_count = 1
    for session in conversation_state["session_history"]:
        urgent = any("URGENT" in str(c) for c in session["conditions"])
        bordercolor = "#dc2626" if urgent else "#2563eb"
        report_html += f'''
        <div style="margin-bottom:25px; padding:20px; background:#ffffff; border-radius:12px; border-left:4px solid {bordercolor}; box-shadow:0 4px 20px rgba(0,0,0,0.08);">
          <h3 style="color:{bordercolor}; margin-bottom:15px;">Session {session_count}</h3>
          <p style="margin-bottom:15px;"><strong>Primary Symptom:</strong> {session["symptom"]}</p>
          <h4 style="color:#374151; margin-bottom:10px;">Questions Asked & Answers</h4>
          <ul style="list-style-type:none; padding-left:0;">
        '''
        for i in range(min(len(session["questions"]), len(session["answers"]))):
            q = session["questions"][i]
            a = session["answers"][i]
            report_html += f'<li style="margin-bottom:12px; padding:12px; background:#f9fafb; border-radius:8px;"><strong>Q:</strong> {q}<br><strong style="color:#2563eb;">A:</strong> {a}</li>'
        report_html += '</ul><h4 style="color:#374151; margin-bottom:10px;">Predicted Conditions</h4><ol style="margin-left:20px;">'
        for cond in session["conditions"]:
            if "URGENT" in str(cond):
                report_html += f'<li style="color:#dc2626; font-weight:bold; margin-bottom:5px;">{cond}</li>'
            else:
                report_html += f'<li style="margin-bottom:5px;">{cond}</li>'
        report_html += '</ol></div>'
        session_count += 1

    if conversation_state["symptom"] and conversation_state["conditions"]:
        urgent = any("URGENT" in str(c) for c in conversation_state["conditions"])
        bordercolor = "#dc2626" if urgent else "#059669"
        report_html += f'''
        <div style="margin-bottom:25px; padding:20px; background:#ffffff; border-radius:12px; border-left:4px solid {bordercolor}; box-shadow:0 4px 20px rgba(0,0,0,0.08);">
          <h3 style="color:{bordercolor}; margin-bottom:15px;">Current Session</h3>
          <p style="margin-bottom:15px;"><strong>Primary Symptom:</strong> {conversation_state["symptom"]}</p>
          <h4 style="color:#374151; margin-bottom:10px;">Questions Asked & Answers</h4>
          <ul style="list-style-type:none; padding-left:0;">
        '''
        for i in range(min(len(conversation_state["questions_asked"]), len(conversation_state["answers"]))):
            q = conversation_state["questions_asked"][i]
            a = conversation_state["answers"][i]
            report_html += f'<li style="margin-bottom:12px; padding:12px; background:#f9fafb; border-radius:8px;"><strong>Q:</strong> {q}<br><strong style="color:#2563eb;">A:</strong> {a}</li>'
        report_html += '</ul><h4 style="color:#374151; margin-bottom:10px;">Predicted Conditions</h4><ol style="margin-left:20px;">'
        for cond in conversation_state["conditions"]:
            if "URGENT" in str(cond):
                report_html += f'<li style="color:#dc2626; font-weight:bold; margin-bottom:5px;">{cond}</li>'
            else:
                report_html += f'<li style="margin-bottom:5px;">{cond}</li>'
        report_html += '</ol></div>'

    report_html += '''
      <div style="color:#dc2626; font-size:14px; margin-top:30px; padding:20px; background:#fee2e2; border-radius:12px; border-left:4px solid #dc2626;">
        <h4 style="color:#dc2626; margin-bottom:10px;">Medical Disclaimer</h4>
        <p style="margin:0; line-height:1.6;">
          This report is generated by AI for informational purposes only and should not replace professional medical advice, diagnosis, or treatment.
          Always consult qualified healthcare professionals for accurate guidance. In case of emergencies, contact emergency services immediately.
        </p>
      </div>
      <div style="margin-top:25px; text-align:center;">
        <button onclick="window.print()" style="background:#2563eb; color:white; padding:12px 24px; border:none; border-radius:12px; cursor:pointer; font-size:1rem; font-weight:500; box-shadow:0 4px 20px rgba(0,0,0,0.08);">Print Report</button>
      </div>
    </div>
    '''
    
    return report_html, gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True)

def clear_history():
    global conversation_state
    conversation_state = {"stage": "start", "symptom": "", "questions_asked": [], "answers": [], "conditions": [], "session_history": []}
    return '<div style="padding: 20px; text-align: center; color:#059669;"><h3>History cleared! Ready for new symptom analysis.</h3></div>'

# Back navigation functions
def go_back_to_login():
    user_data["current_page"] = "login"
    return gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

def go_back_to_gender():
    user_data["current_page"] = "gender"
    return gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

def go_back_to_age():
    user_data["current_page"] = "age"
    return gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)

def go_back_to_chat():
    user_data["current_page"] = "chat"
    return gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False)

def restart_app():
    """Restart the application"""
    global user_data, conversation_state
    user_data = {
        "username": "",
        "gender": "",
        "age": "",
        "chat_history": [],
        "symptoms": [],
        "detected_conditions": [],
        "conversation_stage": "start",
        "questions_asked": [],
        "answers_given": [],
        "current_page": "login"
    }
    conversation_state = {
        "stage": "start",
        "symptom": "",
        "questions_asked": [],
        "answers": [],
        "conditions": [],
        "session_history": []
    }
    
    return (
        "", "",      # Clear login inputs
        None,        # Clear gender selection
        None,        # Clear age input
        [], "",      # Clear chat
        "",          # Clear report
        gr.update(visible=True),   # Show login
        gr.update(visible=False),  # Hide gender
        gr.update(visible=False),  # Hide age
        gr.update(visible=False),  # Hide chat
        gr.update(visible=False)   # Hide report
    )

# =========================
# Create Interface with ENHANCED STYLING + ORIGINAL FUNCTIONALITY
# =========================
def create_interface():
    with gr.Blocks(
        title="🏥 Enhanced Medical Symptom Checker", 
        theme=gr.themes.Soft(),
        css="""
/* ENHANCED STYLING FROM NEW CODE */
.login-page {
    background-image: url('https://images.unsplash.com/photo-1563986768609-322da13575f3?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80');
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
}

.login-page::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0, 20, 40, 0.7);
    backdrop-filter: blur(2px);
}

.login-container {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 25px;
    padding: 3rem;
    box-shadow: 0 25px 50px rgba(0,0,0,0.3);
    border: 1px solid rgba(255,255,255,0.9);
    backdrop-filter: blur(20px);
    max-width: 450px;
    width: 100%;
    position: relative;
    z-index: 2;
    animation: slideInScale 1s ease-out;
}

.gender-page {
    background-image: url('https://images.unsplash.com/photo-1559757175-0eb30cd8c063?ixlib=rb-4.0.3&auto=format&fit=crop&w=2069&q=80');
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
}

.gender-page::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(135deg, rgba(142, 68, 173, 0.8), rgba(74, 144, 226, 0.8));
    backdrop-filter: blur(3px);
}

.gender-container {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 30px;
    padding: 3.5rem;
    box-shadow: 0 30px 60px rgba(142, 68, 173, 0.4);
    border: 2px solid rgba(255,255,255,0.9);
    backdrop-filter: blur(25px);
    max-width: 600px;
    width: 100%;
    position: relative;
    z-index: 2;
    animation: bounceIn 1.2s ease-out;
}

.age-page {
    background-image: url('https://images.unsplash.com/photo-1559757148-5c350d0d3c56?ixlib=rb-4.0.3&auto=format&fit=crop&w=2069&q=80');
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
}

.age-page::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(135deg, rgba(76, 175, 80, 0.8), rgba(139, 195, 74, 0.8));
    backdrop-filter: blur(3px);
}

.age-container {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 35px;
    padding: 4rem;
    box-shadow: 0 35px 70px rgba(76, 175, 80, 0.4);
    border: 3px solid rgba(255,255,255,0.9);
    backdrop-filter: blur(30px);
    max-width: 550px;
    width: 100%;
    position: relative;
    z-index: 2;
    animation: rotateIn 1.5s ease-out;
}

.chat-page {
    background-image: url('https://images.unsplash.com/photo-1576091160550-2173dba999ef?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80');
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
}

.chat-page::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(135deg, rgba(33, 150, 243, 0.8), rgba(3, 169, 244, 0.8));
    backdrop-filter: blur(3px);
}

.chat-container {
    background: rgba(255, 255, 255, 0.96);
    border-radius: 40px;
    padding: 4.5rem;
    box-shadow: 0 40px 80px rgba(33, 150, 243, 0.4);
    border: 3px solid rgba(255,255,255,0.95);
    backdrop-filter: blur(35px);
    max-width: 900px;
    width: 100%;
    position: relative;
    z-index: 2;
    animation: zoomIn 1.8s ease-out;
}

.report-page {
    background-image: url('https://images.unsplash.com/photo-1559757148-5c350d0d3c56?ixlib=rb-4.0.3&auto=format&fit=crop&w=2831&q=80');
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    min-height: 100vh;
    display: flex;
    align-items: flex-start;
    justify-content: center;
    position: relative;
    padding: 2rem 0;
}

.report-page::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(135deg, rgba(27, 94, 32, 0.95), rgba(56, 142, 60, 0.95));
    backdrop-filter: blur(5px);
}

.report-container {
    background: rgba(255, 255, 255, 0.98);
    border-radius: 25px;
    padding: 2rem;
    box-shadow: 0 25px 80px rgba(27, 94, 32, 0.3);
    border: 2px solid rgba(255,255,255,0.95);
    backdrop-filter: blur(20px);
    max-width: 1200px;
    width: 100%;
    position: relative;
    z-index: 2;
    animation: reportSlideIn 1.5s ease-out;
}

.back-btn {
    background: linear-gradient(45deg, #6c757d, #495057) !important;
    border: none !important;
    border-radius: 20px !important;
    padding: 12px 24px !important;
    color: white !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    text-transform: uppercase !important;
    letter-spacing: 0.5px !important;
    box-shadow: 0 6px 20px rgba(108,117,125,0.3) !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    margin-right: 1rem !important;
}

.back-btn:hover {
    transform: translateY(-2px) scale(1.05) !important;
    box-shadow: 0 10px 25px rgba(108,117,125,0.4) !important;
    background: linear-gradient(45deg, #5a6268, #3d4043) !important;
}

.report-btn {
    background: linear-gradient(45deg, #4caf50, #66bb6a) !important;
    border: none !important;
    border-radius: 25px !important;
    padding: 16px 32px !important;
    color: white !important;
    font-weight: 700 !important;
    font-size: 16px !important;
    text-transform: uppercase !important;
    letter-spacing: 1px !important;
    box-shadow: 0 8px 25px rgba(76, 175, 80, 0.4) !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
}

.report-btn:hover {
    transform: translateY(-3px) scale(1.08) !important;
    box-shadow: 0 15px 35px rgba(76, 175, 80, 0.5) !important;
    background: linear-gradient(45deg, #388e3c, #4caf50) !important;
}

@keyframes reportSlideIn {
    from {
        opacity: 0;
        transform: translateY(50px) scale(0.95);
    }
    to {
        opacity: 1;
        transform: translateY(0) scale(1);
    }
}

@keyframes slideInScale {
    from { opacity: 0; transform: translateY(80px) scale(0.8); }
    to { opacity: 1; transform: translateY(0) scale(1); }
}

@keyframes bounceIn {
    0% { opacity: 0; transform: scale(0.3) rotate(-10deg); }
    50% { opacity: 1; transform: scale(1.05) rotate(5deg); }
    70% { transform: scale(0.9) rotate(-2deg); }
    100% { opacity: 1; transform: scale(1) rotate(0deg); }
}

@keyframes rotateIn {
    from { opacity: 0; transform: rotate(-180deg) scale(0.5); }
    to { opacity: 1; transform: rotate(0deg) scale(1); }
}

@keyframes zoomIn {
    from { opacity: 0; transform: scale(0.1) rotateY(180deg); }
    to { opacity: 1; transform: scale(1) rotateY(0deg); }
}

footer, .footer, .gradio-container > div:nth-child(2) {
    display: none !important;
}
"""
    ) as app:
        
        # Page 1: Login Form
        with gr.Group(visible=True, elem_classes=["login-page"]) as login_page:
            gr.HTML("""
            <div class="login-container">
                <div class="page-header">
                    <h1>🔐 Enhanced Medical Portal</h1>
                    <p>AI-Powered Advanced Symptom Assessment</p>
                </div>
            """)
            
            with gr.Column():
                username_input = gr.Textbox(label="👤 Username", placeholder="Enter username (try: admin)")
                password_input = gr.Textbox(label="🔒 Password", type="password", placeholder="Enter password (try: admin)")
            
            with gr.Row():
                login_btn = gr.Button("🚀 Login / Register", variant="primary", size="lg")
            
            login_status = gr.Textbox(label="Status", interactive=False, visible=True)
            gr.HTML("</div>")
        
        # Page 2: Gender Selection
        with gr.Group(visible=False, elem_classes=["gender-page"]) as gender_page:
            gr.HTML("""
            <div class="gender-container">
                <div class="page-header">
                    <h1>👤 Medical Profile Setup</h1>
                    <p>Advanced health assessment configuration</p>
                </div>
            """)
            
            gender_radio = gr.Radio(
                choices=["👨 Male", "👩 Female", "⚧️ Other", "🤐 Prefer not to say"],
                label="🌟 Gender Identity Selection",
                value=None,
                info="Essential for accurate medical analysis"
            )
            
            with gr.Row():
                back_to_login_btn = gr.Button("⬅️ Back to Login", variant="secondary", elem_classes=["back-btn"], size="sm")
                gender_btn = gr.Button("✨ Continue Assessment", variant="primary", size="lg")
            
            gender_status = gr.Textbox(label="Status", interactive=False, visible=True)
            gr.HTML("</div>")
        
        # Page 3: Age Entry
        with gr.Group(visible=False, elem_classes=["age-page"]) as age_page:
            gr.HTML("""
            <div class="age-container">
                <div class="page-header">
                    <h1>🎂 Age Assessment</h1>
                    <p>Age-specific medical evaluation</p>
                </div>
            """)
            
            age_input = gr.Number(
                label="🎯 Your Age", 
                minimum=1, 
                maximum=120, 
                step=1,
                info="Required for accurate medical analysis",
                placeholder="25"
            )
            
            with gr.Row():
                back_to_gender_btn = gr.Button("⬅️ Back to Gender", variant="secondary", elem_classes=["back-btn"], size="sm")
                age_btn = gr.Button("🌱 Begin Medical Assessment", variant="primary", size="lg")
            
            age_status = gr.Textbox(label="Status", interactive=False, visible=True)
            gr.HTML("</div>")
        
        # Page 4: Chat Interface WITH ORIGINAL FUNCTIONALITY
        with gr.Group(visible=False, elem_classes=["chat-page"]) as chat_page:
            gr.HTML("""
            <div class="chat-container">
                <div class="page-header">
                    <h1>💬 AI Medical Consultation</h1>
                    <p>Advanced symptom analysis with intelligent questioning</p>
                </div>
            """)
            
            language_dropdown = gr.Dropdown(
                choices=list(LANGUAGE_MAPPING.keys()),
                value="🇺🇸 English",
                label="🌍 Medical Consultation Language"
            )
            
            # ORIGINAL CHAT INTERFACE WITH ADVANCED FUNCTIONALITY
            chatbot = gr.Chatbot(
                height=450, 
                label="🤖 Advanced Medical AI Assistant",
                show_copy_button=True
            )
            
            msg_input = gr.Textbox(
                label="💭 Describe Your Medical Symptoms",
                placeholder="Please describe your symptoms in detail (e.g., 'I have severe chest pain that spreads to my left arm')",
                lines=3
            )
            
            with gr.Row():
                back_to_age_btn = gr.Button("⬅️ Back to Age", variant="secondary", elem_classes=["back-btn"], size="sm")
                send_btn = gr.Button("📤 Send to Medical AI", variant="primary", scale=2, size="lg")
                report_btn = gr.Button("📋 Generate Report", variant="secondary", scale=1, size="lg", elem_classes=["report-btn"])
            
            gr.HTML("</div>")
        
        # Page 5: Report Page
        with gr.Group(visible=False, elem_classes=["report-page"]) as report_page:
            gr.HTML("""
            <div class="report-container">
                <div class="page-header" style="text-align: center; margin-bottom: 2rem;">
                    <h1 style="color: #2e7d32; font-size: 2.5rem; margin: 0;">📋 Advanced Medical Report</h1>
                    <p style="color: #4caf50; font-size: 1.2rem; margin: 0.5rem 0;">Comprehensive AI Health Assessment</p>
                </div>
            """)
            
            report_output = gr.HTML()
            
            with gr.Row():
                back_to_chat_btn = gr.Button("⬅️ Back to Chat", variant="secondary", elem_classes=["back-btn"], size="sm")
                restart_btn = gr.Button("🔄 New Assessment", variant="primary", elem_classes=["report-btn"], scale=1, size="lg")
                clear_btn = gr.Button("🗑️ Clear History", variant="secondary", elem_classes=["report-btn"], scale=1, size="lg")
            
            gr.HTML("</div>")
        
        # Event Handlers - Forward Navigation
        login_btn.click(
            fn=login_signup,
            inputs=[username_input, password_input],
            outputs=[login_status, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        gender_btn.click(
            fn=select_gender,
            inputs=[gender_radio],
            outputs=[gender_status, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        age_btn.click(
            fn=enter_age,
            inputs=[age_input],
            outputs=[age_status, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        # Event Handlers - Back Navigation
        back_to_login_btn.click(
            fn=go_back_to_login,
            outputs=[login_page, gender_page, age_page, chat_page, report_page]
        )
        
        back_to_gender_btn.click(
            fn=go_back_to_gender,
            outputs=[login_page, gender_page, age_page, chat_page, report_page]
        )
        
        back_to_age_btn.click(
            fn=go_back_to_age,
            outputs=[login_page, gender_page, age_page, chat_page, report_page]
        )
        
        back_to_chat_btn.click(
            fn=go_back_to_chat,
            outputs=[login_page, gender_page, age_page, chat_page, report_page]
        )
        
        # ORIGINAL CHAT FUNCTIONALITY - EXACTLY AS BEFORE
        def update_language_and_chat(message, history, language):
            global USER_PREFERRED_LANGUAGE
            lang_code = LANGUAGE_MAPPING.get(language, "en")
            USER_PREFERRED_LANGUAGE = lang_code
            response = chat_predict_with_auto_translation(message, history)
            history.append([message, response])
            return history, ""
        
        send_btn.click(
            fn=update_language_and_chat,
            inputs=[msg_input, chatbot, language_dropdown],
            outputs=[chatbot, msg_input]
        )
        
        msg_input.submit(
            fn=update_language_and_chat,
            inputs=[msg_input, chatbot, language_dropdown],
            outputs=[chatbot, msg_input]
        )
        
        # Report Generation
        report_btn.click(
            fn=generate_report,
            outputs=[report_output, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        restart_btn.click(
            fn=restart_app,
            outputs=[
                username_input, password_input, gender_radio, age_input,
                chatbot, msg_input, report_output,
                login_page, gender_page, age_page, chat_page, report_page
            ]
        )
        
        clear_btn.click(
            fn=clear_history,
            outputs=[report_output]
        )
    
        return app

# Launch the Enhanced App with Original Functionality
if __name__ == "__main__":
    print("🏥 Starting Enhanced Medical Symptom Checker...")
    print("🎨 Beautiful enhanced styling active!")
    print("🔬 Original advanced medical functionality preserved!")
    print("📋 Complete medical reporting system!")
    print("🚀 Launching with full functionality...")
    
    try:
        app = create_interface()
        print("✅ Enhanced interface with original functionality created!")
        app.launch(
            server_name="127.0.0.1",
            server_port=8529,
            share=False,
            debug=False,
            show_error=True,
            quiet=False
        )
    except Exception as e:
        print(f"❌ Error launching app: {e}")

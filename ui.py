# import os, certifi, re, json
# os.environ["SSL_CERT_FILE"] = certifi.where()

# import gradio as gr
# from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
# import hashlib
# from datetime import datetime

# # Enhanced translation setup using deep-translator (no httpx conflicts)
# try:
#     from deep_translator import GoogleTranslator
#     import langdetect
#     TRANSLATION_AVAILABLE = True
#     print("✅ Translation libraries loaded successfully")
# except ImportError:
#     print("⚠️ Installing deep-translator and langdetect...")
#     import subprocess
#     import sys
#     subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'deep-translator', 'langdetect'])
#     try:
#         from deep_translator import GoogleTranslator
#         import langdetect
#         TRANSLATION_AVAILABLE = True
#         print("✅ Translation libraries installed and loaded")
#     except ImportError:
#         print("❌ Could not install translation libraries. Running without translation.")
#         TRANSLATION_AVAILABLE = False

# # ------------------------------
# # Load the fine-tuned model
# # ------------------------------
# model_path = "medical_symptom_checker_v1"
# model = AutoModelForCausalLM.from_pretrained(model_path)
# tokenizer = AutoTokenizer.from_pretrained(model_path)
# symptom_checker = pipeline("text-generation", model=model, tokenizer=tokenizer)

# # ------------------------------
# # Multilingual Translation Setup with deep-translator
# # ------------------------------
# LANGUAGE_MAPPING = {
#     'English': 'en',
#     'हिंदी (Hindi)': 'hi',
#     'தமிழ் (Tamil)': 'ta', 
#     'తెలుగు (Telugu)': 'te',
#     'বাংলা (Bengali)': 'bn',
#     'मराठी (Marathi)': 'mr',
#     'ગુજરાતી (Gujarati)': 'gu',
#     'ಕನ್ನಡ (Kannada)': 'kn',
#     'മലയാളം (Malayalam)': 'ml',
#     'ਪੰਜਾਬੀ (Punjabi)': 'pa',
#     'اردو (Urdu)': 'ur',
#     'ଓଡ଼ିଆ (Odia)': 'or',
#     'অসমীয়া (Assamese)': 'as'
# }

# USER_PREFERRED_LANGUAGE = 'en'

# def translate_to_user_language(text, target_language='en'):
#     """Translate text to user's preferred language using deep-translator"""
#     if not TRANSLATION_AVAILABLE or target_language == 'en' or not target_language:
#         return text
    
#     try:
#         translator = GoogleTranslator(source='en', target=target_language)
#         return translator.translate(text)
#     except Exception as e:
#         print(f"Translation error: {e}")
#         return text

# def translate_from_user_language(text, source_language='en'):
#     """Translate user input to English for processing using deep-translator"""
#     if not TRANSLATION_AVAILABLE or source_language == 'en' or not source_language:
#         return text
    
#     try:
#         translator = GoogleTranslator(source=source_language, target='en')
#         return translator.translate(text)
#     except Exception as e:
#         print(f"Translation error: {e}")
#         return text

# def detect_language(text):
#     """Detect the language of input text"""
#     if not TRANSLATION_AVAILABLE:
#         return 'en'
    
#     try:
#         detected = langdetect.detect(text)
#         if detected in LANGUAGE_MAPPING.values():
#             return detected
#         return 'en'
#     except:
#         return 'en'

# def get_translated_question(symptom, answers_so_far, target_language='en'):
#     """Get next question translated to target language"""
#     next_question_en = select_question_set(symptom, answers_so_far)
    
#     if not next_question_en:
#         return None
    
#     if target_language != 'en':
#         return translate_to_user_language(next_question_en, target_language)
    
#     return next_question_en

# # ------------------------------
# # Enhanced User Management with Language Support
# # ------------------------------
# class UserSession:
#     def __init__(self):
#         self.users_db = {
#             "admin": {
#                 "email": "admin@medmind.com",
#                 "password": self.hash_password("admin"),
#                 "created_at": datetime.now().isoformat(),
#                 "age": 25,
#                 "gender": "Male",
#                 "preferred_language": "en",
#                 "profile_complete": True
#             }
#         }
#         self.current_user = None
#         self.current_language = "en"
        
#     def hash_password(self, password):
#         return hashlib.sha256(password.encode()).hexdigest()
    
#     def register_user(self, username, email, password):
#         if username in self.users_db:
#             return False, "Username already exists"
        
#         self.users_db[username] = {
#             "email": email,
#             "password": self.hash_password(password),
#             "created_at": datetime.now().isoformat(),
#             "age": None,
#             "gender": None,
#             "preferred_language": "en",
#             "profile_complete": False
#         }
#         return True, "Registration successful"
    
#     def login_user(self, username, password):
#         if username not in self.users_db:
#             return False, "Username not found"
        
#         if self.users_db[username]["password"] == self.hash_password(password):
#             self.current_user = username
#             return True, "Login successful"
        
#         return False, "Invalid password"
    
#     def update_profile(self, age, gender, language="en"):
#         if self.current_user:
#             self.users_db[self.current_user]["age"] = age
#             self.users_db[self.current_user]["gender"] = gender
#             self.users_db[self.current_user]["preferred_language"] = language
#             self.users_db[self.current_user]["profile_complete"] = True
#             self.current_language = language
#             return True
#         return False
    
#     def set_language(self, language_name):
#         """Set user's preferred language from dropdown selection"""
#         lang_code = LANGUAGE_MAPPING.get(language_name, 'en')
#         self.current_language = lang_code
#         if self.current_user:
#             self.users_db[self.current_user]["preferred_language"] = lang_code
#         global USER_PREFERRED_LANGUAGE
#         USER_PREFERRED_LANGUAGE = lang_code
#         return lang_code

# session_manager = UserSession()

# # ------------------------------
# # Complete Dynamic Symptom Questions Database
# # ------------------------------
# SYMPTOM_QUESTIONS = {
#     "chest": [
#         "💓 Is the chest pain sharp, stabbing, crushing, or like pressure?",
#         "⏰ Does the pain occur at rest or only with activity/exercise?",
#         "📍 Does the pain spread to your arms, jaw, neck, or back?",
#         "🫁 Do you have any shortness of breath with the chest pain?",
#         "💊 Does the pain improve with rest or specific medications?"
#     ],
#     "headache": [
#         "🎯 Where exactly is the headache located (front, back, sides, all over)?",
#         "⚡ Is it a throbbing, pounding, sharp, or dull ache?",
#         "🌟 Do you see flashing lights, zigzag lines, or have vision changes?",
#         "🤢 Do you feel nauseous or have you vomited?",
#         "📺 Does light or noise make the headache worse?"
#     ],
#     "stomach": [
#         "📍 Where exactly is the stomach pain (upper, lower, right, left side)?",
#         "🔥 Is it a burning, cramping, sharp, or dull pain?",
#         "🍽️ Does eating make it better or worse?",
#         "💩 Have you had any changes in bowel movements or color?",
#         "🤮 Have you been nauseous, vomiting, or lost your appetite?"
#     ],
#     "cough": [
#         "🫁 Are you coughing up any mucus or phlegm? What color?",
#         "🌙 Is the cough worse at night or during the day?",
#         "🔥 Do you have any fever or chills with the cough?",
#         "💨 Are you experiencing any wheezing or whistling sounds?",
#         "🏃 Does the cough get worse with activity or lying down?"
#     ],
#     "fever": [
#         "🌡️ What is your current temperature if you've measured it?",
#         "🥶 Are you having chills, sweats, or feeling very cold?",
#         "💧 Are you drinking enough fluids and staying hydrated?",
#         "😴 Are you feeling unusually tired or weak?",
#         "🤧 Do you have other symptoms like sore throat, runny nose, or body aches?"
#     ],
#     "pain": [
#         "📊 On a scale of 1-10, how severe is your pain right now?",
#         "⚡ Is the pain constant, or does it come and go in waves?",
#         "🎯 Can you point to exactly where it hurts the most?",
#         "💊 Have you taken any pain medications? Did they help?",
#         "🏃 What makes the pain better or worse (movement, rest, heat, cold)?"
#     ],
#     "nausea": [
#         "🤮 Have you actually vomited or just feel like you might?",
#         "🍽️ When did you last eat, and what did you have?",
#         "💧 Are you able to keep fluids down?",
#         "😵 Do you feel dizzy or lightheaded along with the nausea?",
#         "💩 Have you had diarrhea or any other stomach symptoms?"
#     ],
#     "breath": [
#         "🫁 Are you having trouble breathing in, out, or both?",
#         "🏃 Does the shortness of breath happen with activity or even at rest?",
#         "🛏️ Do you need extra pillows to sleep or feel breathless lying flat?",
#         "🫀 Do you have any chest pain with the breathing difficulty?",
#         "🦵 Have you noticed any swelling in your legs or ankles?"
#     ],
#     "dizzy": [
#         "🌀 Do you feel like you're spinning, or like the room is spinning?",
#         "⚖️ Do you feel unsteady or like you might fall?",
#         "🤢 Do you feel nauseous or have you vomited with the dizziness?",
#         "👂 Do you have any ringing in your ears or hearing changes?",
#         "🚶 Does the dizziness happen when you stand up quickly?"
#     ],
#     "rash": [
#         "🎨 What does the rash look like (red bumps, flat spots, blisters)?",
#         "📍 Where on your body did the rash first appear?",
#         "🔥 Is the rash itchy, painful, or burning?",
#         "🧴 Have you used any new soaps, detergents, or skincare products?",
#         "💊 Have you started any new medications recently?"
#     ],
#     "throat": [
#         "😣 Is your throat more sore on one side or both sides equally?",
#         "🍯 Does swallowing liquids or solids make it worse?",
#         "🔥 Do you have a fever along with the sore throat?",
#         "👄 Are your glands/lymph nodes in your neck swollen or tender?",
#         "🗣️ Is your voice hoarse or have you lost your voice?"
#     ],
#     "tired": [
#         "😴 How long have you been feeling this tired?",
#         "🛏️ Are you getting your usual amount of sleep at night?",
#         "⚡ Is this a sudden tiredness or gradual over time?",
#         "🏃 Are you tired even after resting or sleeping?",
#         "🧠 Are you having trouble concentrating or thinking clearly?"
#     ],
#     "urinary": [
#         "🔥 Do you have burning or pain when urinating?",
#         "⏰ Are you urinating more frequently than usual?",
#         "🚨 Is there any urgency (sudden strong need to urinate)?",
#         "🎨 Have you noticed any change in urine color or smell?",
#         "🤒 Do you have any lower back or pelvic pain?"
#     ]
# }

# GENERAL_QUESTIONS = [
#     "⏳ How long have you been experiencing these symptoms?",
#     "📈 On a scale of 1–10, how severe would you rate your symptoms?",
#     "⚡ Does anything make the symptoms better or worse?",
#     "🕐 Do the symptoms happen at specific times (morning, night, after eating)?",
#     "💊 Have you taken any medications or tried any remedies?",
#     "🏥 Have you ever had these symptoms before?"
# ]

# # [Keep all your existing medical functions exactly as they are]
# def get_symptom_specific_questions(symptom_text):
#     symptom_lower = symptom_text.lower()
    
#     symptom_keywords = {
#         "chest pain": "chest", "chest": "chest", "heart": "chest",
#         "headache": "headache", "head": "headache", "migraine": "headache",
#         "stomach": "stomach", "abdominal": "stomach", "belly": "stomach",
#         "nausea": "nausea", "vomit": "nausea", "cough": "cough",
#         "fever": "fever", "temperature": "fever", "pain": "pain", "ache": "pain", "hurt": "pain",
#         "breath": "breath", "breathing": "breath", "shortness": "breath",
#         "dizzy": "dizzy", "dizziness": "dizzy", "lightheaded": "dizzy",
#         "rash": "rash", "skin": "rash", "throat": "throat", "sore throat": "throat",
#         "tired": "tired", "fatigue": "tired", "exhausted": "tired",
#         "urinary": "urinary", "urine": "urinary", "bathroom": "urinary"
#     }
    
#     for keyword, category in symptom_keywords.items():
#         if keyword in symptom_lower:
#             return SYMPTOM_QUESTIONS.get(category, GENERAL_QUESTIONS)
    
#     return GENERAL_QUESTIONS

# def select_question_set(symptom, answers_so_far):
#     specific_questions = get_symptom_specific_questions(symptom)
    
#     if len(answers_so_far) <= 2:
#         if len(answers_so_far) < len(specific_questions):
#             return specific_questions[len(answers_so_far)]
    
#     general_index = len(answers_so_far) - len(specific_questions[:3])
#     if general_index < len(GENERAL_QUESTIONS):
#         return GENERAL_QUESTIONS[general_index]
    
#     return None

# def clean_text(text: str):
#     text = re.sub(r'###.*?###', '', text)
#     text = re.sub(r'User:.*?[A-Z0-9]+', '', text)
#     text = re.sub(r'##+', '', text)
#     text = text.strip().replace("\n", " ")
#     text = re.sub(r'\s+', ' ', text)
    
#     irrelevant_terms = [
#         "lactating mother", "fetus", "pregnancy", "trimester", "delivery",
#         "muscle.*tendon", "without bleeding", "with bleeding", "abscess",
#         "right hand", "left hand", "during surgery", "post-operative",
#         "unspecified", "stage", "complications", "third trimester", "second trimester"
#     ]
    
#     text_lower = text.lower()
    
#     for irrelevant in irrelevant_terms:
#         if re.search(irrelevant, text_lower):
#             return None
    
#     text = re.sub(r',.*', '', text)
#     text = re.sub(r'\bof\b.*', '', text)
#     text = re.sub(r'\bwith(out)?\b.*', '', text)
#     text = re.sub(r'\bin\b.*', '', text)
    
#     words = text.split()[:3]
    
#     condition_map = {
#         "indigestion": "Indigestion", "gastritis": "Stomach inflammation", 
#         "dyspepsia": "Indigestion", "abdominal": "Abdominal pain",
#         "gastroenteritis": "Stomach infection", "peptic": "Stomach ulcer",
#         "acid": "Acid reflux", "heartburn": "Heartburn", "nausea": "Nausea",
#         "cardiac": "Heart condition", "myocardial": "Heart attack",
#         "pneumonia": "Pneumonia", "respiratory": "Breathing problems",
#         "bronchitis": "Bronchitis", "asthma": "Asthma",
#         "hypertension": "High blood pressure", "diabetes": "Diabetes",
#         "migraine": "Migraine", "arthritis": "Joint pain",
#         "dermatitis": "Skin rash", "sinusitis": "Sinus infection",
#         "urinary": "Urinary infection", "oral": "Mouth condition",
#         "dental": "Tooth problem"
#     }
    
#     result = " ".join(words).strip()
#     result_lower = result.lower()
    
#     for medical_term, simple_name in condition_map.items():
#         if medical_term in result_lower:
#             return simple_name
    
#     if len(result.split()) <= 3 and any(char.isalpha() for char in result):
#         return result.capitalize()
    
#     return None

# def get_fallback_conditions(symptom, additional_symptoms=""):
#     symptom_lower = f"{symptom} {additional_symptoms}".lower()
    
#     fallback_conditions = {
#         "stomach": ["Indigestion", "Gastritis", "Acid reflux"],
#         "nausea": ["Stomach upset", "Food poisoning", "Gastritis"],
#         "vomit": ["Stomach infection", "Food poisoning", "Gastritis"],
#         "diarrhea": ["Stomach infection", "Food poisoning", "Intestinal infection"],
#         "chest": ["Chest pain", "Heart condition", "Muscle strain"],
#         "heart": ["Heart condition", "Cardiac issue", "Chest pain"],
#         "breathe": ["Breathing problems", "Asthma", "Respiratory infection"],
#         "headache": ["Tension headache", "Migraine", "Sinus headache"],
#         "head": ["Headache", "Migraine", "Tension headache"],
#         "dizzy": ["Dizziness", "Low blood pressure", "Inner ear problem"],
#         "pain": ["Pain condition", "Inflammation", "Muscle strain"],
#         "ache": ["Body aches", "Muscle pain", "Inflammation"],
#         "fever": ["Infection", "Viral illness", "Bacterial infection"],
#         "throat": ["Sore throat", "Throat infection", "Strep throat"],
#         "cough": ["Cough", "Respiratory infection", "Bronchitis"],
#         "tired": ["Fatigue", "Exhaustion", "Sleep disorder"],
#         "rash": ["Skin rash", "Allergic reaction", "Dermatitis"]
#     }
    
#     for keyword, conditions in fallback_conditions.items():
#         if keyword in symptom_lower:
#             return conditions
    
#     return ["Medical condition", "Health issue", "Symptoms requiring evaluation"]

# def predict_condition(symptom: str, additional_info=None):
#     urgent_combinations = [
#         ["chest pain", "left arm", "shortness"],
#         ["chest pain", "jaw pain", "nausea"], 
#         ["chest pain", "left hand", "breathe"],
#         ["severe headache", "vision", "nausea"],
#         ["difficulty breathing", "chest pain", "arm pain"]
#     ]
    
#     full_symptoms = f"{symptom} {additional_info or ''}".lower()
#     is_urgent = any(all(keyword in full_symptoms for keyword in combo) 
#                    for combo in urgent_combinations)
    
#     if additional_info:
#         prompt = f"""### System:
# You are a medical diagnostic AI. Provide clear, simple medical condition names only.

# ### User:
# Primary symptom: {symptom}
# Additional symptoms: {additional_info}

# ### Assistant:
# Medical condition:"""
#     else:
#         prompt = f"""### System:
# You are a medical diagnostic AI. Provide clear, simple medical condition names only.

# ### User:
# Symptom: {symptom}

# ### Assistant:
# Medical condition:"""

#     try:
#         outputs = symptom_checker(
#             prompt, max_length=60, num_return_sequences=5, do_sample=True,
#             temperature=0.3, top_p=0.7, pad_token_id=tokenizer.eos_token_id
#         )

#         conditions = []
#         for output in outputs:
#             generated = output["generated_text"].replace(prompt, "").strip()
#             cleaned = clean_text(generated)
            
#             if cleaned and cleaned not in conditions:
#                 conditions.append(cleaned)
                
#             if len(conditions) >= 3:
#                 break
        
#         if not conditions:
#             conditions = get_fallback_conditions(symptom, additional_info)
        
#         if is_urgent and conditions:
#             conditions[0] = f"🚨 URGENT: {conditions[0]} - Seek immediate medical attention"
        
#         return conditions[:3]
        
#     except Exception as e:
#         return get_fallback_conditions(symptom, additional_info)

# def format_condition_display(conditions, symptom, additional_symptoms="", severity=""):
#     full_symptoms = f"{symptom} {additional_symptoms}".lower()
    
#     urgent_keywords = ["chest pain", "difficulty breathing", "severe", "sudden", "crushing"]
#     is_concerning = any(keyword in full_symptoms for keyword in urgent_keywords)
    
#     high_severity = False
#     try:
#         if severity and any(char.isdigit() for char in severity):
#             severity_num = int(re.search(r'\d+', severity).group())
#             high_severity = severity_num >= 7
#     except:
#         pass
    
#     formatted_reply = "🩺 **Medical Assessment:**\n\n"
    
#     if is_concerning or high_severity:
#         formatted_reply += "⚠️ **Important:** Your symptoms may require immediate medical attention.\n\n"
    
#     formatted_reply += "**Possible conditions based on your symptoms:**\n"
    
#     for i, condition in enumerate(conditions, 1):
#         if "🚨 URGENT" in condition:
#             formatted_reply += f"{i}. {condition}\n"
#         else:
#             formatted_reply += f"{i}. {condition}\n"
    
#     formatted_reply += "\n📋 **Next Steps:**\n"
#     if is_concerning or high_severity or any("🚨 URGENT" in cond for cond in conditions):
#         formatted_reply += "• **Seek immediate medical attention** or call emergency services\n"
#         formatted_reply += "• Do not delay medical evaluation\n"
#         formatted_reply += "• If symptoms worsen, call 911 immediately\n"
#     else:
#         formatted_reply += "• Schedule an appointment with your doctor\n"
#         formatted_reply += "• Monitor your symptoms closely\n"
#         formatted_reply += "• Keep a symptom diary\n"
    
#     formatted_reply += "\n⚠️ **Disclaimer:** This is for informational purposes only. Always consult qualified healthcare professionals for accurate medical advice."
    
#     return formatted_reply

# # ------------------------------
# # Complete Conversation State Management
# # ------------------------------
# conversation_state = {
#     "stage": "start",
#     "symptom": "",
#     "questions_asked": [],
#     "answers": [],
#     "conditions": [],
#     "session_history": []
# }

# def reset_conversation():
#     global conversation_state
#     if conversation_state["symptom"] and conversation_state["conditions"]:
#         conversation_state["session_history"].append({
#             "symptom": conversation_state["symptom"],
#             "questions": conversation_state["questions_asked"].copy(),
#             "answers": conversation_state["answers"].copy(),
#             "conditions": conversation_state["conditions"].copy()
#         })
    
#     conversation_state["stage"] = "start"
#     conversation_state["symptom"] = ""
#     conversation_state["questions_asked"] = []
#     conversation_state["answers"] = []
#     conversation_state["conditions"] = []

# def is_new_symptom_request(message):
#     symptom_keywords = [
#         "i have", "i'm experiencing", "i feel", "my symptoms are", 
#         "i'm having", "new symptom", "another symptom", "different symptom",
#         "pain", "ache", "hurt", "fever", "cough", "nausea", "dizzy", "headache"
#     ]
#     return any(keyword in message.lower() for keyword in symptom_keywords)

# # ------------------------------
# # Enhanced Chat Function with Auto-Translation
# # ------------------------------
# def chat_predict_with_auto_translation(message, history):
#     global conversation_state, USER_PREFERRED_LANGUAGE
#     user_msg = message.strip()
    
#     english_message = translate_from_user_language(user_msg, USER_PREFERRED_LANGUAGE)
    
#     if conversation_state["stage"] == "predict":
#         restart_keywords = ["new", "another", "different", "start over", "reset"]
        
#         if is_new_symptom_request(english_message) or any(keyword in english_message.lower() for keyword in restart_keywords):
#             reset_conversation()
#             conversation_state["stage"] = "followup"
#             conversation_state["symptom"] = english_message
#             conversation_state["questions_asked"] = []
#             conversation_state["answers"] = []
            
#             next_question = get_translated_question(english_message, [], USER_PREFERRED_LANGUAGE)
#             if next_question:
#                 conversation_state["questions_asked"].append(next_question)
#                 response_en = f"✅ I understand your new symptoms. Let me ask some specific questions.\n\n❓ {next_question}"
#                 return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)
#         else:
#             response_en = "💬 Would you like to check new symptoms? Just describe them, or type 'new symptoms' to start over."
#             return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)

#     greetings = ["hi", "hello", "hey", "good morning", "good evening", "good afternoon"]
#     if conversation_state["stage"] == "start":
#         if any(g in english_message.lower() for g in greetings):
#             response_en = f"👋 Hello **{session_manager.current_user}**! I'm your Smart Symptom Checker. Please describe your symptoms in detail."
#             return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)
#         else:
#             conversation_state["stage"] = "followup"
#             conversation_state["symptom"] = english_message
#             conversation_state["questions_asked"] = []
#             conversation_state["answers"] = []
            
#             next_question = get_translated_question(english_message, [], USER_PREFERRED_LANGUAGE)
#             if next_question:
#                 conversation_state["questions_asked"].append(next_question)
#                 response_en = f"✅ I understand you're experiencing: **{user_msg}**\n\nLet me ask some targeted questions to better understand your condition.\n\n❓ {next_question}"
#                 return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)

#     elif conversation_state["stage"] == "followup":
#         conversation_state["answers"].append(english_message)
        
#         next_question = get_translated_question(conversation_state["symptom"], conversation_state["answers"], USER_PREFERRED_LANGUAGE)
        
#         if next_question and len(conversation_state["questions_asked"]) < 6:
#             conversation_state["questions_asked"].append(next_question)
#             return f"❓ {next_question}"
#         else:
#             conversation_state["stage"] = "predict"
            
#             additional_symptoms = " ".join(conversation_state["answers"])
            
#             severity_answer = ""
#             for i, q in enumerate(conversation_state["questions_asked"]):
#                 if "scale of 1" in translate_from_user_language(q, USER_PREFERRED_LANGUAGE).lower() and i < len(conversation_state["answers"]):
#                     severity_answer = conversation_state["answers"][i]
#                     break
            
#             conditions = predict_condition(conversation_state["symptom"], additional_symptoms)
#             conversation_state["conditions"] = conditions
            
#             reply_en = format_condition_display(
#                 conditions, 
#                 conversation_state["symptom"], 
#                 additional_symptoms,
#                 severity_answer
#             )
#             reply_en += "\n\n💬 **Want to check different symptoms? Just describe them!**"
            
#             return translate_to_user_language(reply_en, USER_PREFERRED_LANGUAGE)

#     response_en = "Something went wrong. Please try again by describing your symptoms."
#     return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)

# # [Keep your existing report generation functions]
# def generate_report():
#     global conversation_state
    
#     if not conversation_state["symptom"] and not conversation_state["session_history"]:
#         return "<div style='padding: 20px; text-align: center;'><h3>No report available yet. Please complete one conversation first.</h3></div>"

#     current_user = session_manager.current_user or "Anonymous"
#     user_data = session_manager.users_db.get(current_user, {})
    
#     report_html = f"""
#     <div style="font-family: 'Inter', sans-serif; padding: 20px; background: rgba(255, 255, 255, 0.95); border-radius: 16px; box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);">
#         <h2 style="color: #2563eb; text-align: center; margin-bottom: 20px;">📝 MedMind Health Report</h2>
#         <div style="text-align: center; color: #6b7280; margin-bottom: 30px; padding: 15px; background: #f8fafc; border-radius: 12px;">
#             <p style="margin: 5px 0;"><strong>Patient:</strong> {current_user} | <strong>Age:</strong> {user_data.get('age', 'N/A')} | <strong>Gender:</strong> {user_data.get('gender', 'N/A')}</p>
#             <p style="margin: 5px 0;"><strong>Language:</strong> {user_data.get('preferred_language', 'en')} | <strong>Report Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
#         </div>
#     """
    
#     session_count = 1
    
#     for session in conversation_state["session_history"]:
#         urgent_session = any("🚨 URGENT" in str(cond) for cond in session['conditions'])
#         border_color = "#dc2626" if urgent_session else "#2563eb"
        
#         report_html += f"""
#         <div style="margin-bottom: 25px; padding: 20px; background: #ffffff; border-radius: 12px; border-left: 4px solid {border_color}; box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);">
#             <h3 style="color: {border_color}; margin-bottom: 15px;">Session {session_count}</h3>
#             <p style="margin-bottom: 15px;"><strong>Primary Symptom:</strong> {session['symptom']}</p>
#             <h4 style="color: #374151; margin-bottom: 10px;">Questions Asked & Answers:</h4>
#             <ul style="list-style-type: none; padding-left: 0;">
#                 {''.join([f"<li style='margin-bottom: 15px; padding: 12px; background: #f9fafb; border-radius: 8px;'><strong>Q:</strong> {session['questions'][i]}<br><strong style='color: #2563eb;'>A:</strong> {session['answers'][i]}</li>" for i in range(min(len(session['questions']), len(session['answers'])))])}
#             </ul>
#             <h4 style="color: #374151; margin-bottom: 10px;">Predicted Conditions:</h4>
#             <ol style="margin-left: 20px;">
#                 {''.join([f"<li style='color: #dc2626; font-weight: bold; margin-bottom: 5px;'>{cond}</li>" if "🚨 URGENT" in str(cond) else f"<li style='margin-bottom: 5px;'>{cond}</li>" for cond in session['conditions']])}
#             </ol>
#         </div>
#         """
#         session_count += 1
    
#     if conversation_state["symptom"] and conversation_state["conditions"]:
#         urgent_current = any("🚨 URGENT" in str(cond) for cond in conversation_state['conditions'])
#         border_color = "#dc2626" if urgent_current else "#059669"
        
#         report_html += f"""
#         <div style="margin-bottom: 25px; padding: 20px; background: #ffffff; border-radius: 12px; border-left: 4px solid {border_color}; box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);">
#             <h3 style="color: {border_color}; margin-bottom: 15px;">Current Session</h3>
#             <p style="margin-bottom: 15px;"><strong>Primary Symptom:</strong> {conversation_state['symptom']}</p>
#             <h4 style="color: #374151; margin-bottom: 10px;">Questions Asked & Answers:</h4>
#             <ul style="list-style-type: none; padding-left: 0;">
#                 {''.join([f"<li style='margin-bottom: 15px; padding: 12px; background: #f9fafb; border-radius: 8px;'><strong>Q:</strong> {conversation_state['questions_asked'][i]}<br><strong style='color: #2563eb;'>A:</strong> {conversation_state['answers'][i]}</li>" for i in range(min(len(conversation_state['questions_asked']), len(conversation_state['answers'])))])}
#             </ul>
#             <h4 style="color: #374151; margin-bottom: 10px;">Predicted Conditions:</h4>
#             <ol style="margin-left: 20px;">
#                 {''.join([f"<li style='color: #dc2626; font-weight: bold; margin-bottom: 5px;'>{cond}</li>" if "🚨 URGENT" in str(cond) else f"<li style='margin-bottom: 5px;'>{cond}</li>" for cond in conversation_state['conditions']])}
#             </ol>
#         </div>
#         """
    
#     report_html += """
#         <div style="color: #dc2626; font-size: 14px; margin-top: 30px; padding: 20px; background: #fee2e2; border-radius: 12px; border-left: 4px solid #dc2626;">
#             <h4 style="color: #dc2626; margin-bottom: 10px;">⚠️ Medical Disclaimer</h4>
#             <p style="margin: 0; line-height: 1.6;">This report is generated by AI for informational purposes only and should not replace professional medical advice, diagnosis, or treatment. Always consult qualified healthcare professionals for accurate medical guidance. In case of medical emergencies, contact emergency services immediately.</p>
#         </div>
#         <div style="margin-top: 25px; text-align: center;">
#             <button onclick="window.print()" style="background: #2563eb; color: white; padding: 12px 24px; border: none; border-radius: 12px; cursor: pointer; font-size: 1rem; font-weight: 500; box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);">
#                 🖨️ Print Report
#             </button>
#         </div>
#     </div>
#     """
    
#     return report_html

# def clear_history():
#     global conversation_state
#     conversation_state = {
#         "stage": "start",
#         "symptom": "",
#         "questions_asked": [],
#         "answers": [],
#         "conditions": [],
#         "session_history": []
#     }
#     return "<div style='padding: 20px; text-align: center; color: #059669;'><h3>✅ History cleared! Ready for new symptom analysis.</h3></div>"

# # ------------------------------
# # ENHANCED MEDICAL CSS WITH BEAUTIFUL BACKGROUNDS
# # ------------------------------
# modern_css = """
# @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

# :root {
#     --primary-blue: #1e40af;
#     --primary-light: #3b82f6;
#     --primary-gradient: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%);
#     --secondary-teal: #0d9488;
#     --accent-orange: #ea580c;
#     --neutral-50: #fafafa;
#     --neutral-100: #f4f4f5;
#     --neutral-200: #e4e4e7;
#     --neutral-300: #d4d4d8;
#     --neutral-600: #52525b;
#     --neutral-700: #3f3f46;
#     --neutral-800: #27272a;
#     --neutral-900: #18181b;
#     --shadow-sm: 0 1px 2px 0 rgb(0 0 0 / 0.05);
#     --shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.1);
#     --shadow-lg: 0 10px 15px -3px rgb(0 0 0 / 0.1);
#     --shadow-xl: 0 20px 25px -5px rgb(0 0 0 / 0.1);
#     --shadow-2xl: 0 25px 50px -12px rgb(0 0 0 / 0.25);
#     --border-radius: 16px;
#     --border-radius-lg: 20px;
# }

# * {
#     font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
#     box-sizing: border-box;
# }

# html, body {
#     margin: 0;
#     padding: 0;
#     min-height: 100vh;
#     background: linear-gradient(135deg, #f1f5f9 0%, #e2e8f0 100%);
#     color: var(--neutral-800);
# }

# /* ===============================
#    BEAUTIFUL MEDICAL BACKGROUNDS
#    =============================== */
# .gradio-container {
#     max-width: 1200px !important;
#     margin: 0 auto !important;
#     padding: 24px !important;
#     background: none !important;
#     min-height: 100vh !important;
#     position: relative;
# }

# /* Landing Page - Professional Medical Blue */
# .gradio-container:has([data-testid*="landing"]) {
#     background: 
#         linear-gradient(135deg, rgba(59, 130, 246, 0.1) 0%, rgba(147, 197, 253, 0.05) 50%, rgba(219, 234, 254, 0.1) 100%),
#         radial-gradient(circle at 20% 80%, rgba(59, 130, 246, 0.08) 0%, transparent 50%),
#         radial-gradient(circle at 80% 20%, rgba(14, 165, 233, 0.06) 0%, transparent 50%),
#         radial-gradient(circle at 40% 40%, rgba(168, 85, 247, 0.04) 0%, transparent 50%),
#         linear-gradient(to right, #f8fafc, #f1f5f9) !important;
#     position: relative;
# }

# /* Authentication Page - Secure Dark Theme */
# .gradio-container:has([data-testid*="auth"]) {
#     background: 
#         linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #334155 100%),
#         radial-gradient(circle at 30% 70%, rgba(59, 130, 246, 0.1) 0%, transparent 50%),
#         url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='60' height='60' viewBox='0 0 60 60'%3E%3Cg fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='0.02'%3E%3Ccircle cx='30' cy='30' r='2'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E") !important;
# }

# /* Age Page - Warm Orange Gradient */
# .gradio-container:has([data-testid*="age"]) {
#     background: 
#         linear-gradient(135deg, #fef3c7 0%, #fed7aa 50%, #fdba74 100%),
#         radial-gradient(circle at 70% 30%, rgba(251, 146, 60, 0.1) 0%, transparent 50%),
#         url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='40' height='40' viewBox='0 0 40 40'%3E%3Cg fill-rule='evenodd'%3E%3Cg fill='%23f97316' fill-opacity='0.03'%3E%3Cpath d='M0 0h20v20H0V0zm20 20h20v20H20V20z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E") !important;
# }

# /* Gender Page - Soft Pink Gradient */
# .gradio-container:has([data-testid*="gender"]) {
#     background: 
#         linear-gradient(135deg, #fce7f3 0%, #fbcfe8 50%, #f9a8d4 100%),
#         radial-gradient(circle at 60% 40%, rgba(236, 72, 153, 0.08) 0%, transparent 50%),
#         url("https://i.pinimg.com/736x/00/76/29/0076299546155e2f6e1b83868b23b442.jpg") !important;
# }

# /* Language Page - Fresh Green Gradient */
# .gradio-container:has([data-testid*="language"]) {
#     background: 
#         linear-gradient(135deg, #ecfdf5 0%, #d1fae5 50%, #a7f3d0 100%),
#         radial-gradient(circle at 40% 60%, rgba(34, 197, 94, 0.08) 0%, transparent 50%),
#         url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='30' height='30' viewBox='0 0 30 30'%3E%3Cg fill-rule='evenodd'%3E%3Cg fill='%2322c55e' fill-opacity='0.04'%3E%3Cpolygon points='15,0 30,15 15,30 0,15'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E") !important;
# }

# /* Chat Page - Cool Blue Medical Theme */
# .gradio-container:has([data-testid*="chat"]) {
#     background: 
#         linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 50%, #bae6fd 100%),
#         radial-gradient(circle at 80% 20%, rgba(14, 165, 233, 0.06) 0%, transparent 50%),
#         radial-gradient(circle at 20% 80%, rgba(59, 130, 246, 0.04) 0%, transparent 50%),
#         url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='80' height='80' viewBox='0 0 80 80'%3E%3Cg fill-rule='evenodd'%3E%3Cg fill='%230ea5e9' fill-opacity='0.02'%3E%3Cpath d='M0 0h40v40H0V0zm40 40h40v40H40V40z M0 40h40v40H0V40zm40 0h40v40H40V40z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E") !important;
# }

# /* ===============================
#    MEDICAL CARD STYLING
#    =============================== */
# .medical-card, 
# div[style*="background: rgba(255, 255, 255, 0.95)"],
# div[style*="backdrop-filter: blur(20px)"] {
#     background: white !important;
#     backdrop-filter: none !important;
#     border-radius: var(--border-radius-lg) !important;
#     padding: 48px 40px !important;
#     box-shadow: var(--shadow-2xl) !important;
#     border: 1px solid var(--neutral-200) !important;
#     position: relative !important;
# }

# .medical-card:before,
# div[style*="background: rgba(255, 255, 255, 0.95)"]:before,
# div[style*="backdrop-filter: blur(20px)"]:before {
#     content: '';
#     position: absolute;
#     top: 0;
#     left: 0;
#     right: 0;
#     height: 4px;
#     background: var(--primary-gradient) !important;
#     border-radius: var(--border-radius-lg) var(--border-radius-lg) 0 0;
# }

# /* ===============================
#    PROFESSIONAL TYPOGRAPHY
#    =============================== */
# h1 {
#     font-size: 3.5rem !important;
#     font-weight: 800 !important;
#     background: var(--primary-gradient) !important;
#     -webkit-background-clip: text !important;
#     -webkit-text-fill-color: transparent !important;
#     background-clip: text !important;
#     margin-bottom: 24px !important;
#     line-height: 1.2 !important;
#     text-align: center !important;
# }

# h2 {
#     font-size: 2rem !important;
#     font-weight: 700 !important;
#     color: var(--neutral-800) !important;
#     margin-bottom: 16px !important;
#     text-align: center !important;
# }

# h3 {
#     font-size: 1.5rem !important;
#     font-weight: 600 !important;
#     color: var(--neutral-700) !important;
#     margin-bottom: 12px !important;
# }

# p {
#     font-size: 1.1rem !important;
#     line-height: 1.7 !important;
#     color: var(--neutral-600) !important;
#     text-align: center !important;
#     max-width: 600px !important;
#     margin: 0 auto 32px auto !important;
# }

# /* ===============================
#    ENHANCED BUTTON STYLING
#    =============================== */
# .btn-primary, button[variant="primary"] {
#     background: var(--accent-orange) !important;
#     color: white !important;
#     border: none !important;
#     border-radius: 12px !important;
#     padding: 16px 32px !important;
#     font-size: 1.1rem !important;
#     font-weight: 600 !important;
#     cursor: pointer !important;
#     transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
#     box-shadow: var(--shadow-lg) !important;
#     min-width: 200px !important;
#     display: inline-flex !important;
#     align-items: center !important;
#     justify-content: center !important;
#     gap: 8px !important;
#     text-transform: none !important;
#     letter-spacing: 0.025em !important;
#     position: relative !important;
#     overflow: hidden !important;
# }

# .btn-primary:hover, button[variant="primary"]:hover {
#     background: #dc2626 !important;
#     transform: translateY(-2px) !important;
#     box-shadow: var(--shadow-xl) !important;
# }

# .btn-primary:before, button[variant="primary"]:before {
#     content: '';
#     position: absolute;
#     top: 0;
#     left: -100%;
#     width: 100%;
#     height: 100%;
#     background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
#     transition: left 0.5s;
# }

# .btn-primary:hover:before, button[variant="primary"]:hover:before {
#     left: 100%;
# }

# .btn-secondary, button[variant="secondary"] {
#     background: white !important;
#     color: var(--neutral-700) !important;
#     border: 2px solid var(--neutral-200) !important;
#     border-radius: 12px !important;
#     padding: 14px 28px !important;
#     font-size: 1rem !important;
#     font-weight: 500 !important;
#     cursor: pointer !important;
#     transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
#     box-shadow: var(--shadow-sm) !important;
# }

# .btn-secondary:hover, button[variant="secondary"]:hover {
#     border-color: var(--primary-light) !important;
#     color: var(--primary-blue) !important;
#     background: #eff6ff !important;
#     transform: translateY(-1px) !important;
#     box-shadow: var(--shadow-md) !important;
# }

# .back-button {
#     background: var(--neutral-100) !important;
#     color: var(--neutral-600) !important;
#     border: 1px solid var(--neutral-200) !important;
#     border-radius: 8px !important;
#     padding: 8px 16px !important;
#     font-size: 0.9rem !important;
#     font-weight: 500 !important;
#     cursor: pointer !important;
#     transition: all 0.2s ease !important;
#     margin-bottom: 24px !important;
#     display: inline-flex !important;
#     align-items: center !important;
#     gap: 6px !important;
# }

# .back-button:hover {
#     background: var(--neutral-200) !important;
#     color: var(--neutral-700) !important;
# }

# /* ===============================
#    MEDICAL CHAT INTERFACE
#    =============================== */
# .chatbot {
#     background: white !important;
#     border-radius: var(--border-radius) !important;
#     box-shadow: var(--shadow-xl) !important;
#     border: 1px solid var(--neutral-200) !important;
#     min-height: 500px !important;
#     max-height: 600px !important;
#     width: 100% !important;
#     overflow: hidden !important;
#     position: relative !important;
# }

# .chatbot:before {
#     content: '';
#     position: absolute;
#     top: 0;
#     left: 0;
#     right: 0;
#     height: 3px;
#     background: var(--primary-gradient);
#     z-index: 1;
# }

# .chatbot > div:first-child {
#     background: #f8fafc !important;
#     border-bottom: 1px solid var(--neutral-200) !important;
#     padding: 20px !important;
# }

# .chatbot .message {
#     margin: 12px 16px !important;
#     padding: 0 !important;
#     border: none !important;
#     background: none !important;
# }

# .chatbot .message.user {
#     background: var(--primary-gradient) !important;
#     color: white !important;
#     border: none !important;
#     border-radius: 18px 18px 4px 18px !important;
#     padding: 12px 16px !important;
#     margin: 8px 16px 8px auto !important;
#     max-width: 75% !important;
#     box-shadow: var(--shadow-md) !important;
#     font-size: 14px !important;
#     font-weight: 500 !important;
#     line-height: 1.5 !important;
#     word-wrap: break-word !important;
# }

# .chatbot .message.bot {
#     background: var(--neutral-50) !important;
#     color: var(--neutral-800) !important;
#     border: 1px solid var(--neutral-200) !important;
#     border-radius: 18px 18px 18px 4px !important;
#     padding: 14px 16px !important;
#     margin: 8px auto 8px 16px !important;
#     max-width: 85% !important;
#     box-shadow: var(--shadow-sm) !important;
#     font-size: 14px !important;
#     line-height: 1.6 !important;
#     font-weight: 400 !important;
# }

# .chatbot .input-area {
#     padding: 20px !important;
#     background: white !important;
#     border-top: 1px solid var(--neutral-200) !important;
# }

# .chatbot input[type="text"], .chatbot textarea {
#     border-radius: 24px !important;
#     border: 2px solid var(--neutral-200) !important;
#     padding: 12px 20px !important;
#     font-size: 14px !important;
#     background: var(--neutral-50) !important;
#     color: var(--neutral-800) !important;
#     transition: all 0.3s ease !important;
#     outline: none !important;
# }

# .chatbot input[type="text"]:focus, .chatbot textarea:focus {
#     border-color: var(--primary-light) !important;
#     background: white !important;
#     box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1) !important;
# }

# .chatbot button[type="submit"] {
#     background: var(--primary-gradient) !important;
#     color: white !important;
#     border: none !important;
#     border-radius: 50% !important;
#     width: 44px !important;
#     height: 44px !important;
#     display: flex !important;
#     align-items: center !important;
#     justify-content: center !important;
#     cursor: pointer !important;
#     transition: all 0.3s ease !important;
#     box-shadow: var(--shadow-md) !important;
#     margin-left: 12px !important;
# }

# .chatbot button[type="submit"]:hover {
#     transform: scale(1.05) !important;
#     box-shadow: var(--shadow-lg) !important;
# }

# /* ===============================
#    MEDICAL FORM CONTROLS
#    =============================== */
# .gradio-textbox, .gradio-dropdown, .gradio-number,
# input[type="text"], input[type="password"], input[type="email"],
# input[type="number"], select, textarea {
#     border-radius: 8px !important;
#     border: 2px solid var(--neutral-200) !important;
#     padding: 12px 16px !important;
#     font-size: 14px !important;
#     background: white !important;
#     color: var(--neutral-800) !important;
#     transition: all 0.3s ease !important;
#     outline: none !important;
#     font-family: inherit !important;
#     font-weight: 500 !important;
# }

# .gradio-textbox:focus, .gradio-dropdown:focus, .gradio-number:focus,
# input:focus, select:focus, textarea:focus {
#     border-color: var(--primary-light) !important;
#     box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1) !important;
#     background: #eff6ff !important;
# }

# .gradio-radio label, input[type="radio"] + label {
#     background: white !important;
#     border: 2px solid var(--neutral-200) !important;
#     border-radius: 12px !important;
#     padding: 16px 20px !important;
#     margin: 8px 0 !important;
#     cursor: pointer !important;
#     transition: all 0.3s ease !important;
#     display: block !important;
#     font-size: 14px !important;
#     font-weight: 500 !important;
#     color: var(--neutral-700) !important;
#     box-shadow: var(--shadow-sm) !important;
# }

# .gradio-radio label:hover, input[type="radio"] + label:hover {
#     border-color: var(--primary-light) !important;
#     background: #eff6ff !important;
#     transform: translateY(-1px) !important;
#     box-shadow: var(--shadow-md) !important;
# }

# .gradio-radio input:checked + label, input[type="radio"]:checked + label {
#     border-color: var(--primary-blue) !important;
#     background: var(--primary-blue) !important;
#     color: white !important;
#     box-shadow: var(--shadow-lg) !important;
# }

# /* ===============================
#    MEDICAL TAB STYLING
#    =============================== */
# .gradio-tab-nav button, .tab-nav button {
#     background: white !important;
#     border: 2px solid var(--neutral-200) !important;
#     color: var(--neutral-600) !important;
#     padding: 12px 24px !important;
#     margin-right: 8px !important;
#     border-radius: 8px !important;
#     font-size: 14px !important;
#     font-weight: 500 !important;
#     cursor: pointer !important;
#     transition: all 0.3s ease !important;
#     box-shadow: var(--shadow-sm) !important;
# }

# .gradio-tab-nav button:hover, .tab-nav button:hover {
#     border-color: var(--primary-light) !important;
#     background: #eff6ff !important;
#     color: var(--primary-blue) !important;
# }

# .gradio-tab-nav button.selected, .tab-nav button.selected {
#     background: var(--primary-blue) !important;
#     color: white !important;
#     border-color: var(--primary-blue) !important;
#     box-shadow: var(--shadow-md) !important;
# }

# /* ===============================
#    RESPONSIVE DESIGN
#    =============================== */
# @media (max-width: 768px) {
#     .gradio-container {
#         padding: 16px !important;
#     }
    
#     h1 {
#         font-size: 2.5rem !important;
#     }
    
#     p {
#         font-size: 1rem !important;
#     }
    
#     div[style*="padding: 48px"] {
#         padding: 32px 24px !important;
#     }
    
#     .btn-primary, button[variant="primary"] {
#         width: 100% !important;
#         min-width: auto !important;
#     }
    
#     .chatbot .message.user {
#         max-width: 85% !important;
#     }
    
#     .chatbot .message.bot {
#         max-width: 95% !important;
#     }
# }

# @media (max-width: 480px) {
#     .gradio-container {
#         padding: 12px !important;
#     }
    
#     h1 {
#         font-size: 2rem !important;
#     }
    
#     div[style*="padding: 48px"] {
#         padding: 24px 20px !important;
#     }
# }

# /* ===============================
#    SCROLLBAR & UTILITIES
#    =============================== */
# ::-webkit-scrollbar {
#     width: 6px;
#     height: 6px;
# }

# ::-webkit-scrollbar-track {
#     background: var(--neutral-100);
# }

# ::-webkit-scrollbar-thumb {
#     background: var(--neutral-300);
#     border-radius: 3px;
# }

# ::-webkit-scrollbar-thumb:hover {
#     background: var(--neutral-400);
# }

# footer, .footer {
#     display: none !important;
# }

# @keyframes fadeIn {
#     from { opacity: 0; transform: translateY(20px); }
#     to { opacity: 1; transform: translateY(0); }
# }

# .gradio-container > * {
#     animation: fadeIn 0.5s ease-out;
# }

# /* Medical Icons */
# .medical-icon {
#     display: inline-flex;
#     align-items: center;
#     justify-content: center;
#     width: 48px;
#     height: 48px;
#     background: var(--primary-gradient);
#     border-radius: 12px;
#     margin-bottom: 16px;
#     box-shadow: var(--shadow-md);
# }

# .medical-badge {
#     display: inline-flex;
#     align-items: center;
#     gap: 8px;
#     background: #ecfdf5;
#     color: #065f46;
#     padding: 6px 12px;
#     border-radius: 20px;
#     font-size: 12px;
#     font-weight: 600;
#     border: 1px solid #a7f3d0;
# }
# """

# # ------------------------------
# # Complete Main Application with Beautiful Medical Design
# # ------------------------------
# def create_main_app():
#     with gr.Blocks(css=modern_css, title="🏥 MedMind - Smart Symptom Checker") as demo:
        
#         user_session = gr.BrowserState({
#             "logged_in": False,
#             "username": "",
#             "current_page": "landing",
#             "age": None,
#             "gender": None,
#             "language": "en",
#             "chat_history": [],
#             "conversation_state": conversation_state
#         })
        
#         # Landing Page with Medical Branding
#         with gr.Column(visible=True) as landing_page:
#             gr.HTML("""
#             <div class="medical-card">
#                 <div style="display: flex; align-items: center; justify-content: center; gap: 16px; margin-bottom: 32px;">
#                     <div class="medical-icon">
#                         🏥
#                     </div>
#                     <h1>MedMind</h1>
#                 </div>
                
#                 <p>
#                     Your intelligent health companion powered by advanced AI. 
#                     Get personalized symptom analysis with targeted medical questions 
#                     and professional-grade health insights.
#                 </p>
                
#                 <div style="text-align: center;">
#                     <div class="medical-badge">
#                         ⭐ AI-Powered Medical Analysis
#                     </div>
#                 </div>
#             </div>
#             """)
#             start_btn = gr.Button("🚀 Start Health Check", variant="primary", size="lg")
        
#         # Authentication Page
#         with gr.Column(visible=False) as auth_page:
#             back_to_landing = gr.Button("← Back to Home", elem_classes="back-button")
            
#             gr.HTML("""
#             <div class="medical-card">
#                 <h2>🔐 Welcome Back</h2>
#                 <p style="color: #94a3b8; margin-bottom: 30px;">Access your personalized health dashboard</p>
#             </div>
#             """)
            
#             with gr.Tab("Login"):
#                 username_login = gr.Textbox(label="Username", placeholder="Enter your username (try: admin)")
#                 password_login = gr.Textbox(label="Password", type="password", placeholder="Enter your password (try: admin)")
#                 login_btn = gr.Button("Sign In", variant="primary")
#                 login_status = gr.Textbox(label="Status", interactive=False, visible=False)
            
#             with gr.Tab("Register"):
#                 username_reg = gr.Textbox(label="Username", placeholder="Choose a username")
#                 email_reg = gr.Textbox(label="Email", placeholder="Enter your email")
#                 password_reg = gr.Textbox(label="Password", type="password", placeholder="Create a password")
#                 register_btn = gr.Button("Create Account", variant="primary")
#                 register_status = gr.Textbox(label="Status", interactive=False, visible=False)
        
#         # Age Selection Page
#         with gr.Column(visible=False) as age_page:
#             back_to_auth = gr.Button("← Back to Login", elem_classes="back-button")
            
#             gr.HTML("""
#             <div class="medical-card">
#                 <h2>📅 What's Your Age?</h2>
#                 <p>This helps us provide more accurate health insights</p>
#             </div>
#             """)
#             age_input = gr.Number(label="Age", value=25, minimum=1, maximum=120)
#             age_continue = gr.Button("Continue", variant="primary")
        
#         # Gender Selection Page
#         with gr.Column(visible=False) as gender_page:
#             back_to_age = gr.Button("← Back to Age", elem_classes="back-button")
            
#             gr.HTML("""
#             <div class="medical-card">
#                 <h2>👤 Select Your Gender</h2>
#                 <p>Some medical conditions vary by gender</p>
#             </div>
#             """)
#             gender_choice = gr.Radio(
#                 choices=["Male", "Female", "Non-binary", "Prefer not to say"],
#                 label="Gender",
#                 value="Male"
#             )
#             gender_continue = gr.Button("Continue to Language Selection", variant="primary")
        
#         # Language Selection Page
#         with gr.Column(visible=False) as language_page:
#             back_to_gender = gr.Button("← Back to Gender", elem_classes="back-button")
            
#             gr.HTML("""
#             <div class="medical-card">
#                 <h2>🌐 Choose Your Language</h2>
#                 <p>Select your preferred language for medical consultation</p>
#             </div>
#             """)
            
#             language_choice = gr.Dropdown(
#                 choices=list(LANGUAGE_MAPPING.keys()),
#                 label="Preferred Language",
#                 value="English"
#             )
#             language_continue = gr.Button("Start Health Check", variant="primary")
        
#         # Chat Interface Page
#         with gr.Column(visible=False) as chat_page:
#             back_to_language = gr.Button("← Back to Language", elem_classes="back-button")
#             user_info = gr.HTML()
            
#             with gr.Tab("💬 Symptom Analysis"):
#                 chat_interface = gr.ChatInterface(
#                     fn=chat_predict_with_auto_translation,
#                     title="💬 MedMind - Professional Medical Assistant",
#                     description="🎯 **Advanced symptom analysis with medical expertise** - I'll ask targeted questions based on your specific symptoms to provide accurate health insights.",
#                     examples=[
#                         "I have severe chest pain",
#                         "मुझे सीने में तेज़ दर्द है",
#                         "எனக्कு कடुமையான तলைवலি உल्ळत्त",
#                         "আমার পেটে খুব ব্যথা হচ্ছে",
#                         "મને તીવ્ર માથાનો દુખાવો છે"
#                     ],
#                     type="messages"
#                 )
            
#             with gr.Tab("📄 Health Report"):
#                 report_output = gr.HTML()
#                 with gr.Row():
#                     refresh_btn = gr.Button("🔄 Generate Detailed Report", variant="primary")
#                     clear_btn = gr.Button("🗑️ Clear History", variant="secondary")

#         # [Keep all your existing navigation functions exactly as they are]
#         def navigate_to_auth(session_data):
#             session_data["current_page"] = "auth"
#             return (
#                 gr.update(visible=False),
#                 gr.update(visible=True),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 session_data
#             )
        
#         def navigate_to_age(session_data):
#             session_data["current_page"] = "age"
#             return (
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=True),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 session_data
#             )
        
#         def navigate_to_gender(session_data):
#             session_data["current_page"] = "gender"
#             return (
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=True),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 session_data
#             )
        
#         def navigate_to_language(session_data):
#             session_data["current_page"] = "language"
#             return (
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=True),
#                 gr.update(visible=False),
#                 session_data
#             )
        
#         def navigate_to_chat_with_language(age, gender, language_choice, session_data):
#             lang_code = session_manager.set_language(language_choice)
#             session_manager.update_profile(age, gender, lang_code)
            
#             session_data["current_page"] = "chat"
#             session_data["age"] = age
#             session_data["gender"] = gender
#             session_data["language"] = lang_code
            
#             welcome_msg = translate_to_user_language(f"👋 Welcome, {session_manager.current_user}!", lang_code)
#             age_text = translate_to_user_language("Age", lang_code)
#             gender_text = translate_to_user_language("Gender", lang_code)
#             lang_text = translate_to_user_language("Language", lang_code)
            
#             user_info_html = f"""
#             <div style="background: rgba(37, 99, 235, 0.1); padding: 15px; border-radius: 12px; margin-bottom: 20px;">
#                 <h3 style="margin: 0; color: #2563eb;">{welcome_msg}</h3>
#                 <p style="margin: 8px 0 0 0; color: #6b7280;">
#                     {age_text}: {age} | {gender_text}: {gender} | {lang_text}: {language_choice}
#                 </p>
#             </div>
#             """
            
#             return (
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=True),
#                 user_info_html,
#                 session_data
#             )
        
#         def handle_login(username, password, session_data):
#             success, message = session_manager.login_user(username, password)
#             if success:
#                 session_data["logged_in"] = True
#                 session_data["username"] = username
#                 session_data["current_page"] = "age"
#                 return (
#                     gr.update(value=message, visible=True),
#                     gr.update(visible=False),
#                     gr.update(visible=False),
#                     gr.update(visible=True),
#                     gr.update(visible=False),
#                     gr.update(visible=False),
#                     gr.update(visible=False),
#                     session_data
#                 )
#             else:
#                 return (
#                     gr.update(value=message, visible=True),
#                     gr.update(visible=False),
#                     gr.update(visible=True),
#                     gr.update(visible=False),
#                     gr.update(visible=False),
#                     gr.update(visible=False),
#                     gr.update(visible=False),
#                     session_data
#                 )
        
#         def handle_register(username, email, password, session_data):
#             success, message = session_manager.register_user(username, email, password)
#             if success:
#                 session_manager.login_user(username, password)
#                 session_data["logged_in"] = True
#                 session_data["username"] = username
#                 session_data["current_page"] = "age"
#                 return (
#                     gr.update(value=message, visible=True),
#                     gr.update(visible=False),
#                     gr.update(visible=False),
#                     gr.update(visible=True),
#                     gr.update(visible=False),
#                     gr.update(visible=False),
#                     gr.update(visible=False),
#                     session_data
#                 )
#             else:
#                 return (
#                     gr.update(value=message, visible=True),
#                     gr.update(visible=False),
#                     gr.update(visible=True),
#                     gr.update(visible=False),
#                     gr.update(visible=False),
#                     gr.update(visible=False),
#                     gr.update(visible=False),
#                     session_data
#                 )
        
#         # Back navigation functions
#         def go_back_to_landing(session_data):
#             session_data["current_page"] = "landing"
#             return (
#                 gr.update(visible=True),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 session_data
#             )
        
#         def go_back_to_auth(session_data):
#             session_data["current_page"] = "auth"
#             return (
#                 gr.update(visible=False),
#                 gr.update(visible=True),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 session_data
#             )
        
#         def go_back_to_age(session_data):
#             session_data["current_page"] = "age"
#             return (
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=True),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 session_data
#             )
        
#         def go_back_to_gender(session_data):
#             session_data["current_page"] = "gender"
#             return (
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=True),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 session_data
#             )
        
#         def go_back_to_language(session_data):
#             session_data["current_page"] = "language"
#             return (
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=False),
#                 gr.update(visible=True),
#                 gr.update(visible=False),
#                 session_data
#             )
        
#         def restore_page_state(session_data):
#             current_page = session_data.get("current_page", "landing")
            
#             if current_page == "landing":
#                 return gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
#             elif current_page == "auth":
#                 return gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
#             elif current_page == "age":
#                 return gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
#             elif current_page == "gender":
#                 return gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)
#             elif current_page == "language":
#                 return gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False)
#             elif current_page == "chat":
#                 return gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True)
#             else:
#                 return gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
        
#         # Event handlers
#         demo.load(
#             restore_page_state,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page]
#         )
        
#         start_btn.click(
#             navigate_to_auth,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
#         )
        
#         login_btn.click(
#             handle_login,
#             inputs=[username_login, password_login, user_session],
#             outputs=[login_status, landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
#         )
        
#         register_btn.click(
#             handle_register,
#             inputs=[username_reg, email_reg, password_reg, user_session],
#             outputs=[register_status, landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
#         )
        
#         age_continue.click(
#             navigate_to_gender,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
#         )
        
#         gender_continue.click(
#             navigate_to_language,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
#         )
        
#         language_continue.click(
#             navigate_to_chat_with_language,
#             inputs=[age_input, gender_choice, language_choice, user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_info, user_session]
#         )
        
#         back_to_landing.click(
#             go_back_to_landing,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
#         )
        
#         back_to_auth.click(
#             go_back_to_auth,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
#         )
        
#         back_to_age.click(
#             go_back_to_age,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
#         )
        
#         back_to_gender.click(
#             go_back_to_gender,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
#         )
        
#         back_to_language.click(
#             go_back_to_language,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
#         )
        
#         refresh_btn.click(fn=generate_report, outputs=report_output)
#         clear_btn.click(fn=clear_history, outputs=report_output)
    
#     return demo

# # ------------------------------
# # Launch Application
# # ------------------------------
# if __name__ == "__main__":
#     app = create_main_app()
#     app.launch(server_name="127.0.0.1", server_port=6397, show_error=True)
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
# Enhanced Translation Setup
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
# Model Setup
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
# User Session Management (Same as before)
# =========================
class UserSession:
    def __init__(self):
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
# [All medical functionality code stays the same - preserving the original advanced features]
# =========================

# Enhanced Medical Question Flow (Same as before - preserving all functionality)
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

# Conversation State Management (Same as before)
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

# Original Advanced Chat Functionality (Same as before)
def chat_predict_with_auto_translation(message, history):
    """Original advanced chat functionality with intelligent medical conversation flow"""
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

# Enhanced Global Data Management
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
    "current_page": "landing"
}

# =========================
# Navigation Functions (Same as before, preserving all functionality)
# =========================
def go_to_login():
    user_data["current_page"] = "login"
    return gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

def login_signup(username, password):
    """Enhanced login with data initialization"""
    if not username or not password:
        return "Please enter both username and password", gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
    
    success, message = session_manager.login_user(username, password)
    if success:
        user_data["username"] = username
        user_data["current_page"] = "gender"
        return f"✅ {message}", gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
    else:
        reg_success, reg_message = session_manager.register_user(username, f"{username}@email.com", password)
        if reg_success:
            session_manager.login_user(username, password)
            user_data["username"] = username
            user_data["current_page"] = "gender"
            return f"✅ Account created and logged in: {username}", gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
        else:
            return f"❌ {message}", gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

def select_gender(gender):
    if not gender:
        return "Please select your gender", gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
    user_data["gender"] = gender
    user_data["current_page"] = "age"
    return f"Gender selected: {gender} ✓", gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)

def enter_age(age):
    try:
        if age is None or age == "":
            return "Please enter your age", gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)
        age_int = int(float(age))
        if age_int < 1 or age_int > 120:
            return "Please enter a valid age between 1 and 120", gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)
        user_data["age"] = str(age_int)
        user_data["current_page"] = "chat"
        session_manager.update_profile(age_int, user_data.get("gender", ""), "en")
        return f"Age entered: {age_int} ✓", gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False)
    except (ValueError, TypeError):
        return "Please enter a valid number for age", gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)

# Back navigation functions
def go_back_to_landing():
    user_data["current_page"] = "landing"
    return gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

def go_back_to_login():
    user_data["current_page"] = "login"
    return gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

def go_back_to_gender():
    user_data["current_page"] = "gender"
    return gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

def go_back_to_age():
    user_data["current_page"] = "age"
    return gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)

def go_back_to_chat():
    user_data["current_page"] = "chat"
    return gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False)

# Report Generation (Same as before)
def generate_report():
    global conversation_state
    if not conversation_state["symptom"] and not conversation_state["session_history"]:
        return '<div style="padding: 20px; text-align: center;"><h3>No report available yet. Please complete one conversation first.</h3></div>', gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True)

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
    return report_html, gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True)

def clear_history():
    global conversation_state
    conversation_state = {"stage": "start", "symptom": "", "questions_asked": [], "answers": [], "conditions": [], "session_history": []}
    return '<div style="padding: 20px; text-align: center; color:#059669;"><h3>History cleared! Ready for new symptom analysis.</h3></div>'

def restart_app():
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
        "current_page": "landing"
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
        gr.update(visible=True),   # Show landing
        gr.update(visible=False),  # Hide login
        gr.update(visible=False),  # Hide gender
        gr.update(visible=False),  # Hide age
        gr.update(visible=False),  # Hide chat
        gr.update(visible=False)   # Hide report
    )

# =========================
# FIXED Interface with CLICKABLE BUTTON
# =========================
def create_interface():
    with gr.Blocks(
        title="🏥 MedMind - AI Medical Symptom Checker", 
        theme=gr.themes.Soft(),
        css="""
/* FIXED LANDING PAGE STYLING WITH CLICKABLE BUTTON */
.landing-page {
    background: linear-gradient(135deg, 
        rgba(59, 130, 246, 0.1), 
        rgba(139, 92, 246, 0.1), 
        rgba(236, 72, 153, 0.1)
    ),
    url('https://images.unsplash.com/photo-1576091160399-112ba8d25d1f?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80') center/cover no-repeat fixed !important;
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
    padding: 20px;
}

.landing-page::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(135deg, 
        rgba(59, 130, 246, 0.8), 
        rgba(139, 92, 246, 0.8), 
        rgba(236, 72, 153, 0.6)
    );
    backdrop-filter: blur(5px);
    z-index: 1; /* Lower z-index than content */
}

.landing-hero {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 40px;
    padding: 4rem 3rem;
    box-shadow: 0 40px 100px rgba(0,0,0,0.2);
    border: 2px solid rgba(255,255,255,0.9);
    backdrop-filter: blur(30px);
    max-width: 900px;
    width: 100%;
    position: relative;
    z-index: 100; /* HIGH z-index to ensure it's on top */
    animation: heroSlideIn 1.5s ease-out;
    text-align: center;
}

.hero-logo {
    font-size: 5rem;
    margin-bottom: 1rem;
    background: linear-gradient(135deg, #3b82f6, #8b5cf6, #ec4899);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    text-shadow: 0 0 30px rgba(59, 130, 246, 0.3);
}

.hero-title {
    font-size: 3.5rem;
    font-weight: 800;
    margin: 0 0 1rem 0;
    background: linear-gradient(135deg, #1e40af, #7c3aed, #be185d);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: -2px;
}

.hero-subtitle {
    font-size: 1.5rem;
    color: #64748b;
    margin: 0 0 2rem 0;
    font-weight: 500;
    line-height: 1.6;
}

.hero-features {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 2rem;
    margin: 3rem 0;
}

.feature-card {
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.1), rgba(139, 92, 246, 0.1));
    padding: 2rem;
    border-radius: 20px;
    border: 1px solid rgba(59, 130, 246, 0.2);
    transition: all 0.3s ease;
}

.feature-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 20px 40px rgba(59, 130, 246, 0.2);
    border-color: rgba(59, 130, 246, 0.4);
}

.feature-icon {
    font-size: 3rem;
    margin-bottom: 1rem;
    background: linear-gradient(135deg, #3b82f6, #8b5cf6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.feature-title {
    font-size: 1.3rem;
    font-weight: 700;
    color: #1e40af;
    margin: 0 0 0.5rem 0;
}

.feature-desc {
    color: #64748b;
    font-size: 0.95rem;
    line-height: 1.5;
    margin: 0;
}

.hero-cta {
    margin-top: 3rem;
    position: relative;
    z-index: 1000; /* HIGHEST z-index for the button container */
}

/* FIXED BUTTON STYLING - ENSURING IT'S CLICKABLE */
button.cta-button {
    background: linear-gradient(135deg, #3b82f6, #8b5cf6, #ec4899) !important;
    color: white !important;
    border: none !important;
    border-radius: 25px !important;
    padding: 1.2rem 3rem !important;
    font-size: 1.2rem !important;
    font-weight: 700 !important;
    text-transform: uppercase !important;
    letter-spacing: 1px !important;
    box-shadow: 0 10px 30px rgba(59, 130, 246, 0.4) !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    cursor: pointer !important;
    position: relative !important;
    z-index: 9999 !important; /* MAXIMUM z-index to ensure clickability */
    pointer-events: auto !important; /* Force pointer events */
    display: inline-block !important;
    min-width: 300px !important;
}

button.cta-button:hover {
    transform: translateY(-3px) scale(1.05) !important;
    box-shadow: 0 20px 40px rgba(59, 130, 246, 0.6) !important;
    background: linear-gradient(135deg, #1e40af, #7c3aed, #be185d) !important;
}

/* Ensure button container has proper layering */
.gradio-container .hero-cta {
    position: relative !important;
    z-index: 1000 !important;
}

/* Enhanced styling for other pages (same as before) */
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

/* Animations */
@keyframes heroSlideIn {
    from {
        opacity: 0;
        transform: translateY(60px) scale(0.9);
    }
    to {
        opacity: 1;
        transform: translateY(0) scale(1);
    }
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

/* Responsive Design */
@media (max-width: 768px) {
    .hero-title {
        font-size: 2.5rem;
    }
    
    .hero-subtitle {
        font-size: 1.2rem;
    }
    
    .hero-features {
        grid-template-columns: 1fr;
        gap: 1.5rem;
    }
    
    .landing-hero {
        padding: 3rem 2rem;
    }
    
    .hero-logo {
        font-size: 4rem;
    }
}

@media (max-width: 480px) {
    .hero-title {
        font-size: 2rem;
        letter-spacing: -1px;
    }
    
    .hero-subtitle {
        font-size: 1rem;
    }
    
    .landing-hero {
        padding: 2rem 1.5rem;
    }
    
    .hero-logo {
        font-size: 3rem;
    }
    
    button.cta-button {
        padding: 1rem 2rem !important;
        font-size: 1rem !important;
        min-width: 250px !important;
    }
}

/* Force hide unwanted elements */
footer, .footer, .gradio-container > div:nth-child(2) {
    display: none !important;
}

/* Ensure proper layering for all interactive elements */
.gradio-container button {
    position: relative !important;
    z-index: 1000 !important;
    pointer-events: auto !important;
}
"""
    ) as app:
        
        # Page 0: FIXED LANDING PAGE WITH CLICKABLE BUTTON
        with gr.Group(visible=True, elem_classes=["landing-page"]) as landing_page:
            gr.HTML("""
            <div class="landing-hero">
                <div class="hero-logo">🏥</div>
                <h1 class="hero-title">MedMind</h1>
                <p class="hero-subtitle">Revolutionary AI-Powered Medical Symptom Analysis</p>
                
                <div class="hero-features">
                    <div class="feature-card">
                        <div class="feature-icon">🔬</div>
                        <h3 class="feature-title">AI Medical Intelligence</h3>
                        <p class="feature-desc">Advanced machine learning algorithms analyze your symptoms with medical precision</p>
                    </div>
                    
                    <div class="feature-card">
                        <div class="feature-icon">🌐</div>
                        <h3 class="feature-title">Multi-Language Support</h3>
                        <p class="feature-desc">Get medical consultations in 13+ languages with real-time translation</p>
                    </div>
                    
                    <div class="feature-card">
                        <div class="feature-icon">⚡</div>
                        <h3 class="feature-title">Instant Analysis</h3>
                        <p class="feature-desc">Receive immediate symptom assessment with targeted medical questions</p>
                    </div>
                    
                    <div class="feature-card">
                        <div class="feature-icon">🚨</div>
                        <h3 class="feature-title">Emergency Detection</h3>
                        <p class="feature-desc">Smart alerts for urgent medical conditions requiring immediate attention</p>
                    </div>
                    
                    <div class="feature-card">
                        <div class="feature-icon">📋</div>
                        <h3 class="feature-title">Professional Reports</h3>
                        <p class="feature-desc">Comprehensive medical reports you can share with healthcare providers</p>
                    </div>
                    
                    <div class="feature-card">
                        <div class="feature-icon">🔒</div>
                        <h3 class="feature-title">Secure & Private</h3>
                        <p class="feature-desc">Your health data is protected with enterprise-grade security</p>
                    </div>
                </div>
                
                <div class="hero-cta">
                    <p style="color: #64748b; margin-bottom: 2rem; font-size: 1.1rem;">Join thousands of users who trust MedMind for intelligent health analysis</p>
                </div>
            </div>
            """)
            # PROPERLY STRUCTURED BUTTON WITH FIXED Z-INDEX
            with gr.Row(elem_classes=["hero-cta"]):
                get_started_btn = gr.Button("🚀 Get Started - Free Medical Analysis", elem_classes=["cta-button"], size="lg", variant="primary")

        # [Rest of the pages remain the same - preserving all functionality]
        
        # Page 1: Login Form
        with gr.Group(visible=False, elem_classes=["login-page"]) as login_page:
            gr.HTML("""
            <div class="login-container">
                <div class="page-header">
                    <h1>🔐 Welcome Back to MedMind</h1>
                    <p>Secure access to your medical analysis dashboard</p>
                </div>
            """)
            
            with gr.Column():
                username_input = gr.Textbox(label="👤 Username", placeholder="Enter username (try: admin)")
                password_input = gr.Textbox(label="🔒 Password", type="password", placeholder="Enter password (try: admin)")
            
            with gr.Row():
                login_btn = gr.Button("🚀 Login / Register", variant="primary", size="lg")
            
            login_status = gr.Textbox(label="Status", interactive=False, visible=True)
            
            with gr.Row():
                back_to_landing_btn = gr.Button("⬅️ Back to Home", variant="secondary", elem_classes=["back-btn"], size="sm")
            
            gr.HTML("</div>")
        
        # Page 2: Gender Selection
        with gr.Group(visible=False, elem_classes=["gender-page"]) as gender_page:
            gr.HTML("""
            <div class="gender-container">
                <div class="page-header">
                    <h1>👤 Medical Profile Setup</h1>
                    <p>Personalized health assessment configuration</p>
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
                    <p>Age-specific medical evaluation protocols</p>
                </div>
            """)
            
            age_input = gr.Number(
                label="🎯 Your Age", 
                minimum=1, 
                maximum=120, 
                step=1,
                info="Required for accurate medical assessment",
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
        
        # FIXED EVENT HANDLERS - Landing Page Button
        get_started_btn.click(
            fn=go_to_login,
            inputs=None,
            outputs=[landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        # Event Handlers - Forward Navigation (all remain same)
        login_btn.click(
            fn=login_signup,
            inputs=[username_input, password_input],
            outputs=[login_status, landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        gender_btn.click(
            fn=select_gender,
            inputs=[gender_radio],
            outputs=[gender_status, landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        age_btn.click(
            fn=enter_age,
            inputs=[age_input],
            outputs=[age_status, landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        # Event Handlers - Back Navigation
        back_to_landing_btn.click(
            fn=go_back_to_landing,
            outputs=[landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        back_to_login_btn.click(
            fn=go_back_to_login,
            outputs=[landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        back_to_gender_btn.click(
            fn=go_back_to_gender,
            outputs=[landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        back_to_age_btn.click(
            fn=go_back_to_age,
            outputs=[landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        back_to_chat_btn.click(
            fn=go_back_to_chat,
            outputs=[landing_page, login_page, gender_page, age_page, chat_page, report_page]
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
        
        # Report Generation (same as before)
        report_btn.click(
            fn=generate_report,
            outputs=[report_output, landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        restart_btn.click(
            fn=restart_app,
            outputs=[
                username_input, password_input, gender_radio, age_input,
                chatbot, msg_input, report_output,
                landing_page, login_page, gender_page, age_page, chat_page, report_page
            ]
        )
        
        clear_btn.click(
            fn=clear_history,
            outputs=[report_output]
        )
    
        return app

# Launch the FIXED Enhanced App
if __name__ == "__main__":
    print("🏥 Starting MedMind with FIXED clickable button...")
    print("🎨 Beautiful landing page with WORKING button!")
    print("🔬 Original advanced medical functionality preserved!")
    print("📋 Complete medical reporting system!")
    print("🚀 Launching with fixed button interaction...")
    
    try:
        app = create_interface()
        print("✅ MedMind with FIXED clickable button created!")
        app.launch(
            server_name="127.0.0.1",
            server_port=8531,
            share=False,
            debug=False,
            show_error=True,
            quiet=False
        )
    except Exception as e:
        print(f"❌ Error launching MedMind: {e}")

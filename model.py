import os
import ssl
import sys
import re
import json
import hashlib
from datetime import datetime
import base64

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
# Base64 Image Function
# =========================
def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

# Load the image
image_base64 = get_base64_image("static/images/medmind.jpg")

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
# User Session Management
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

# Enhanced Medical Question Flow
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

# Conversation State Management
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

# Original Advanced Chat Functionality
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
    "current_page": "welcome"
}

# =========================
# Navigation Functions
# =========================
def go_to_landing():
    user_data["current_page"] = "landing"
    return gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

def go_to_login():
    user_data["current_page"] = "login"
    return gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

def login_signup(username, password):
    """Enhanced login with data initialization"""
    if not username or not password:
        return "Please enter both username and password", gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
    
    success, message = session_manager.login_user(username, password)
    if success:
        user_data["username"] = username
        user_data["current_page"] = "gender"
        return f"✅ {message}", gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
    else:
        reg_success, reg_message = session_manager.register_user(username, f"{username}@email.com", password)
        if reg_success:
            session_manager.login_user(username, password)
            user_data["username"] = username
            user_data["current_page"] = "gender"
            return f"✅ Account created and logged in: {username}", gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
        else:
            return f"❌ {message}", gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

def select_gender(gender):
    if not gender:
        return "Please select your gender", gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
    user_data["gender"] = gender
    user_data["current_page"] = "age"
    return f"Gender selected: {gender} ✓", gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)

def enter_age(age):
    try:
        if age is None or age == "":
            return "Please enter your age", gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)
        age_int = int(float(age))
        if age_int < 1 or age_int > 120:
            return "Please enter a valid age between 1 and 120", gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)
        user_data["age"] = str(age_int)
        user_data["current_page"] = "chat"
        session_manager.update_profile(age_int, user_data.get("gender", ""), "en")
        return f"Age entered: {age_int} ✓", gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False)
    except (ValueError, TypeError):
        return "Please enter a valid number for age", gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)

# Back navigation functions
def go_back_to_welcome():
    user_data["current_page"] = "welcome"
    return gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

def go_back_to_landing():
    user_data["current_page"] = "landing"
    return gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

def go_back_to_login():
    user_data["current_page"] = "login"
    return gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

def go_back_to_gender():
    user_data["current_page"] = "gender"
    return gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)

def go_back_to_age():
    user_data["current_page"] = "age"
    return gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)

def go_back_to_chat():
    user_data["current_page"] = "chat"
    return gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False)

# Report Generation
def generate_report():
    global conversation_state
    if not conversation_state["symptom"] and not conversation_state["session_history"]:
        return '<div style="padding: 20px; text-align: center;"><h3>No report available yet. Please complete one conversation first.</h3></div>', gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True)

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
    return report_html, gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True)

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
        "current_page": "welcome"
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
        gr.update(visible=True),   # Show welcome
        gr.update(visible=False),  # Hide landing
        gr.update(visible=False),  # Hide login
        gr.update(visible=False),  # Hide gender
        gr.update(visible=False),  # Hide age
        gr.update(visible=False),  # Hide chat
        gr.update(visible=False)   # Hide report
    )

# =========================
# INTERFACE WITH BEAUTIFUL WELCOME PAGE
# =========================
def create_interface():
    with gr.Blocks(
        title="🏥 MedMind - AI Medical Symptom Checker", 
        theme=gr.themes.Soft(),
        css="""
/* Fullscreen Welcome Image */
.welcome-image-fullscreen {
    width: 100vw !important;
    height: 100vh !important;
    object-fit: cover !important;
    object-position: center !important;
    margin: 0 !important;
    padding: 0 !important;
    border: none !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    display: block !important;
}

.welcome-content-overlay {
    position: absolute !important;
    top: 0 !important;
    left: 0 !important;
    width: 100% !important;
    height: 100% !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    background: rgba(0, 0, 0, 0.4) !important;
}

.welcome-text {
    text-align: center !important;
    color: white !important;
    padding: 2rem !important;
    max-width: 600px !important;
}

.welcome-text h1 {
    font-size: 4rem !important;
    font-weight: bold !important;
    margin-bottom: 1rem !important;
    text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.8) !important;
}

.welcome-text p {
    font-size: 1.2rem !important;
    margin-bottom: 2rem !important;
    line-height: 1.6 !important;
    text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.8) !important;
}
/* Teal Button Styling - Moved even further down */
button.explore-btn-red {
    position: fixed !important;
    bottom: 8% !important;
    right: 12% !important;
    background: #20b2aa !important;
    color: white !important;
    border: none !important;
    padding: 15px 40px !important;
    font-size: 1.1rem !important;
    font-weight: bold !important;
    border-radius: 25px !important;
    cursor: pointer !important;
    transition: all 0.3s ease !important;
    text-transform: uppercase !important;
    letter-spacing: 1px !important;
    box-shadow: 0 4px 15px rgba(32, 178, 170, 0.4) !important;
    z-index: 9999 !important;
    pointer-events: auto !important;
    min-width: 280px !important;
}

button.explore-btn-red:hover {
    background: #1a9e96 !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(32, 178, 170, 0.6) !important;
}

/* BEAUTIFUL WELCOME PAGE STYLING */
.welcome-page {
    position: fixed !important;
    top: 0 !important;
    left: 0 !important;
    width: 100vw !important;
    height: 100vh !important;
    margin: 0 !important;
    padding: 0 !important;
    overflow: hidden !important;
    background: transparent !important;
}

.welcome-page * {
    scrollbar-width: none !important;
    -ms-overflow-style: none !important;
}

.welcome-page *::-webkit-scrollbar {
    display: none !important;
}

.welcome-page .gradio-container,
.welcome-page .gradio-container > div,
.welcome-page .block,
.welcome-page > div,
.welcome-page .gr-group,
.welcome-page .gr-column {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    backdrop-filter: none !important;
    width: 100% !important;
    height: 100% !important;
    padding: 0 !important;
    margin: 0 !important;
    position: relative !important;
    overflow: hidden !important;
    max-height: unset !important;
}

.welcome-image-container {
    position: relative !important;
    width: 100vw !important;
    height: 100vh !important;
    margin: 0 !important;
    padding: 0 !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    overflow: hidden !important;
}

/* ALL OTHER PAGES */
.landing-page, 
.login-page, 
.gender-page, 
.age-page, 
.chat-page, 
.report-page {
    overflow: auto !important;
    height: auto !important;
    min-height: 100vh !important;
    position: relative !important;
}

/* LANDING PAGE STYLING */
.landing-page {
    background: linear-gradient(135deg, 
        rgba(59, 130, 246, 0.1), 
        rgba(139, 92, 246, 0.1), 
        rgba(236, 72, 153, 0.1)
    ),
    url('https://i.pinimg.com/736x/29/c1/34/29c134c36709334248d24061163381dc.jpg') center/cover no-repeat fixed !important;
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
    z-index: 1;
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
    z-index: 100;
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
    z-index: 1000;
}

/* BUTTON STYLING */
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
    z-index: 9999 !important;
    pointer-events: auto !important;
    display: inline-block !important;
    min-width: 300px !important;
}

button.cta-button:hover {
    transform: translateY(-3px) scale(1.05) !important;
    box-shadow: 0 20px 40px rgba(59, 130, 246, 0.6) !important;
    background: linear-gradient(135deg, #1e40af, #7c3aed, #be185d) !important;
}

/* Enhanced styling for other pages */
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
    background: linear-gradient(135deg, rgba(39, 132, 80, 0.95), rgba(39, 132, 80, 0.95));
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
        
        # Page 0: BEAUTIFUL WELCOME PAGE WITH FULLSCREEN IMAGE AND RED BUTTON
        with gr.Group(visible=True, elem_classes=["welcome-page"]) as welcome_page:
            gr.HTML(f"""
            <div class="welcome-image-container">
                <img src="data:image/jpeg;base64,{image_base64}" 
                     alt="Healthcare & Medical" class="welcome-image-fullscreen">
                <div class="welcome-content-overlay">
                    <div class="welcome-text">
                       
                    </div>
                </div>
            </div>
            """)
            
            # Red button positioned with CSS
            welcome_start_btn = gr.Button("🚀 EXPLORE HEALTH SOLUTIONS", 
                                        elem_classes=["explore-btn-red"], 
                                        size="lg", 
                                        variant="primary")

        # Page 1: LANDING PAGE
        with gr.Group(visible=False, elem_classes=["landing-page"]) as landing_page:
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
            
            with gr.Row(elem_classes=["hero-cta"]):
                get_started_btn = gr.Button("🚀 Get Started - Free Medical Analysis", elem_classes=["cta-button"], size="lg", variant="primary")

        # Page 2: Login Form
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
        
        # Page 3: Gender Selection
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
        
        # Page 4: Age Entry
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
        
        # Page 5: Chat Interface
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
        
        # Page 6: Report Page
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
        
        # EVENT HANDLERS
        # Red button navigation
        welcome_start_btn.click(
            fn=go_to_landing,
            inputs=None,
            outputs=[welcome_page, landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        # Landing Page Button
        get_started_btn.click(
            fn=go_to_login,
            inputs=None,
            outputs=[welcome_page, landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        # Forward Navigation
        login_btn.click(
            fn=login_signup,
            inputs=[username_input, password_input],
            outputs=[login_status, welcome_page, landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        gender_btn.click(
            fn=select_gender,
            inputs=[gender_radio],
            outputs=[gender_status, welcome_page, landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        age_btn.click(
            fn=enter_age,
            inputs=[age_input],
            outputs=[age_status, welcome_page, landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        # Back Navigation
        back_to_landing_btn.click(
            fn=go_back_to_landing,
            outputs=[welcome_page, landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        back_to_login_btn.click(
            fn=go_back_to_login,
            outputs=[welcome_page, landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        back_to_gender_btn.click(
            fn=go_back_to_gender,
            outputs=[welcome_page, landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        back_to_age_btn.click(
            fn=go_back_to_age,
            outputs=[welcome_page, landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        back_to_chat_btn.click(
            fn=go_back_to_chat,
            outputs=[welcome_page, landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        # Chat Functionality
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
            outputs=[report_output, welcome_page, landing_page, login_page, gender_page, age_page, chat_page, report_page]
        )
        
        restart_btn.click(
            fn=restart_app,
            outputs=[
                username_input, password_input, gender_radio, age_input,
                chatbot, msg_input, report_output,
                welcome_page, landing_page, login_page, gender_page, age_page, chat_page, report_page
            ]
        )
        
        clear_btn.click(
            fn=clear_history,
            outputs=[report_output]
        )

        return app

# Launch the Enhanced App
if __name__ == "__main__":
    print("🏥 Starting MedMind with BEAUTIFUL WELCOME PAGE...")
    print("✨ NEW: Stunning fullscreen welcome page with medical image!")
    print("🎨 Beautiful landing page with all original features!")
    print("🔬 ALL original advanced medical functionality preserved!")
    print("📋 Complete medical reporting system!")
    print("🚀 Launching with enhanced user experience...")
    
    try:
        app = create_interface()
        print("✅ MedMind with BEAUTIFUL WELCOME PAGE created!")
        app.launch(
            server_name="127.0.0.1",
            server_port=8532,
            share=False,
            debug=False,
            show_error=True,
            quiet=False
        )
    except Exception as e:
        print(f"❌ Error launching MedMind: {e}")



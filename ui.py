
# # import os, certifi, re
# # os.environ["SSL_CERT_FILE"] = certifi.where()

# # import gradio as gr
# # from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

# # # ------------------------------
# # # Load the fine-tuned model
# # # ------------------------------
# # model_path = "medical_symptom_checker_v1"
# # model = AutoModelForCausalLM.from_pretrained(model_path)
# # tokenizer = AutoTokenizer.from_pretrained(model_path)
# # symptom_checker = pipeline("text-generation", model=model, tokenizer=tokenizer)

# # # ------------------------------
# # # Dynamic Symptom-Specific Questions Database
# # # ------------------------------
# # SYMPTOM_QUESTIONS = {
# #     # Chest/Cardiac Symptoms
# #     "chest": [
# #         "💓 Is the chest pain sharp, stabbing, crushing, or like pressure?",
# #         "⏰ Does the pain occur at rest or only with activity/exercise?",
# #         "📍 Does the pain spread to your arms, jaw, neck, or back?",
# #         "🫁 Do you have any shortness of breath with the chest pain?",
# #         "💊 Does the pain improve with rest or specific medications?"
# #     ],
    
# #     # Headache Symptoms  
# #     "headache": [
# #         "🎯 Where exactly is the headache located (front, back, sides, all over)?",
# #         "⚡ Is it a throbbing, pounding, sharp, or dull ache?",
# #         "🌟 Do you see flashing lights, zigzag lines, or have vision changes?",
# #         "🤢 Do you feel nauseous or have you vomited?",
# #         "📺 Does light or noise make the headache worse?"
# #     ],
    
# #     # Abdominal/Stomach Symptoms
# #     "stomach": [
# #         "📍 Where exactly is the stomach pain (upper, lower, right, left side)?",
# #         "🔥 Is it a burning, cramping, sharp, or dull pain?",
# #         "🍽️ Does eating make it better or worse?",
# #         "💩 Have you had any changes in bowel movements or color?",
# #         "🤮 Have you been nauseous, vomiting, or lost your appetite?"
# #     ],
    
# #     # Respiratory Symptoms
# #     "cough": [
# #         "🫁 Are you coughing up any mucus or phlegm? What color?",
# #         "🌙 Is the cough worse at night or during the day?",
# #         "🔥 Do you have any fever or chills with the cough?",
# #         "💨 Are you experiencing any wheezing or whistling sounds?",
# #         "🏃 Does the cough get worse with activity or lying down?"
# #     ],
    
# #     # Fever/Infection Symptoms
# #     "fever": [
# #         "🌡️ What is your current temperature if you've measured it?",
# #         "🥶 Are you having chills, sweats, or feeling very cold?",
# #         "💧 Are you drinking enough fluids and staying hydrated?",
# #         "😴 Are you feeling unusually tired or weak?",
# #         "🤧 Do you have other symptoms like sore throat, runny nose, or body aches?"
# #     ],
    
# #     # Pain Symptoms (General)
# #     "pain": [
# #         "📊 On a scale of 1-10, how severe is your pain right now?",
# #         "⚡ Is the pain constant, or does it come and go in waves?",
# #         "🎯 Can you point to exactly where it hurts the most?",
# #         "💊 Have you taken any pain medications? Did they help?",
# #         "🏃 What makes the pain better or worse (movement, rest, heat, cold)?"
# #     ],
    
# #     # Digestive Symptoms
# #     "nausea": [
# #         "🤮 Have you actually vomited or just feel like you might?",
# #         "🍽️ When did you last eat, and what did you have?",
# #         "💧 Are you able to keep fluids down?",
# #         "😵 Do you feel dizzy or lightheaded along with the nausea?",
# #         "💩 Have you had diarrhea or any other stomach symptoms?"
# #     ],
    
# #     # Respiratory Distress
# #     "breath": [
# #         "🫁 Are you having trouble breathing in, out, or both?",
# #         "🏃 Does the shortness of breath happen with activity or even at rest?",
# #         "🛏️ Do you need extra pillows to sleep or feel breathless lying flat?",
# #         "🫀 Do you have any chest pain with the breathing difficulty?",
# #         "🦵 Have you noticed any swelling in your legs or ankles?"
# #     ],
    
# #     # Neurological Symptoms
# #     "dizzy": [
# #         "🌀 Do you feel like you're spinning, or like the room is spinning?",
# #         "⚖️ Do you feel unsteady or like you might fall?",
# #         "🤢 Do you feel nauseous or have you vomited with the dizziness?",
# #         "👂 Do you have any ringing in your ears or hearing changes?",
# #         "🚶 Does the dizziness happen when you stand up quickly?"
# #     ],
    
# #     # Skin/Dermatological  
# #     "rash": [
# #         "🎨 What does the rash look like (red bumps, flat spots, blisters)?",
# #         "📍 Where on your body did the rash first appear?",
# #         "🔥 Is the rash itchy, painful, or burning?",
# #         "🧴 Have you used any new soaps, detergents, or skincare products?",
# #         "💊 Have you started any new medications recently?"
# #     ],
    
# #     # Throat Symptoms
# #     "throat": [
# #         "😣 Is your throat more sore on one side or both sides equally?",
# #         "🍯 Does swallowing liquids or solids make it worse?",
# #         "🔥 Do you have a fever along with the sore throat?",
# #         "👄 Are your glands/lymph nodes in your neck swollen or tender?",
# #         "🗣️ Is your voice hoarse or have you lost your voice?"
# #     ],
    
# #     # Fatigue/Energy
# #     "tired": [
# #         "😴 How long have you been feeling this tired?",
# #         "🛏️ Are you getting your usual amount of sleep at night?",
# #         "⚡ Is this a sudden tiredness or gradual over time?",
# #         "🏃 Are you tired even after resting or sleeping?",
# #         "🧠 Are you having trouble concentrating or thinking clearly?"
# #     ],
    
# #     # Urinary Symptoms
# #     "urinary": [
# #         "🔥 Do you have burning or pain when urinating?",
# #         "⏰ Are you urinating more frequently than usual?",
# #         "🚨 Is there any urgency (sudden strong need to urinate)?",
# #         "🎨 Have you noticed any change in urine color or smell?",
# #         "🤒 Do you have any lower back or pelvic pain?"
# #     ]
# # }

# # # General follow-up questions for any symptom
# # GENERAL_QUESTIONS = [
# #     "⏳ How long have you been experiencing these symptoms?",
# #     "📈 On a scale of 1–10, how severe would you rate your symptoms?",  
# #     "⚡ Does anything make the symptoms better or worse?",
# #     "🕐 Do the symptoms happen at specific times (morning, night, after eating)?",
# #     "💊 Have you taken any medications or tried any remedies?",
# #     "🏥 Have you ever had these symptoms before?"
# # ]

# # # ------------------------------
# # # Smart Question Selection
# # # ------------------------------
# # def get_symptom_specific_questions(symptom_text):
# #     """Get relevant questions based on the main symptom described"""
# #     symptom_lower = symptom_text.lower()
    
# #     # Priority mapping - check most specific symptoms first
# #     symptom_keywords = {
# #         "chest pain": "chest",
# #         "chest": "chest", 
# #         "heart": "chest",
# #         "headache": "headache",
# #         "head": "headache",
# #         "migraine": "headache",
# #         "stomach": "stomach",
# #         "abdominal": "stomach", 
# #         "belly": "stomach",
# #         "nausea": "nausea",
# #         "vomit": "nausea",
# #         "cough": "cough",
# #         "fever": "fever",
# #         "temperature": "fever",
# #         "pain": "pain",
# #         "ache": "pain",
# #         "hurt": "pain",
# #         "breath": "breath",
# #         "breathing": "breath",
# #         "shortness": "breath",
# #         "dizzy": "dizzy",
# #         "dizziness": "dizzy",
# #         "lightheaded": "dizzy",
# #         "rash": "rash",
# #         "skin": "rash",
# #         "throat": "throat",
# #         "sore throat": "throat",
# #         "tired": "tired",
# #         "fatigue": "tired",
# #         "exhausted": "tired",
# #         "urinary": "urinary",
# #         "urine": "urinary",
# #         "bathroom": "urinary"
# #     }
    
# #     # Find the most specific match
# #     for keyword, category in symptom_keywords.items():
# #         if keyword in symptom_lower:
# #             return SYMPTOM_QUESTIONS.get(category, GENERAL_QUESTIONS)
    
# #     # If no specific match, return general questions
# #     return GENERAL_QUESTIONS

# # def select_question_set(symptom, answers_so_far):  
# #     """Intelligently select next question based on previous answers"""
# #     specific_questions = get_symptom_specific_questions(symptom)
    
# #     # For the first 3 questions, use symptom-specific ones
# #     if len(answers_so_far) <= 2:
# #         if len(answers_so_far) < len(specific_questions):
# #             return specific_questions[len(answers_so_far)]
    
# #     # After specific questions, ask general follow-ups  
# #     general_index = len(answers_so_far) - len(specific_questions[:3])
# #     if general_index < len(GENERAL_QUESTIONS):
# #         return GENERAL_QUESTIONS[general_index]
    
# #     # If we've asked all questions, move to prediction
# #     return None

# # # ------------------------------
# # # Enhanced Medical Condition Filtering (keeping your existing logic)
# # # ------------------------------
# # def clean_text(text: str):
# #     """Smart filtering for relevant medical conditions only."""
# #     # Remove technical codes and jargon
# #     text = re.sub(r'###.*?###', '', text)
# #     text = re.sub(r'User:.*?[A-Z0-9]+', '', text)
# #     text = re.sub(r'##+', '', text)
# #     text = text.strip().replace("\n", " ")
# #     text = re.sub(r'\s+', ' ', text)
    
# #     # FILTER OUT irrelevant medical terms that make no sense
# #     irrelevant_terms = [
# #         "lactating mother", "fetus", "pregnancy", "trimester", "delivery",
# #         "muscle.*tendon", "without bleeding", "with bleeding", "abscess",
# #         "right hand", "left hand", "during surgery", "post-operative",
# #         "unspecified", "stage", "complications", "third trimester", "second trimester"
# #     ]
    
# #     text_lower = text.lower()
    
# #     # Skip completely irrelevant conditions
# #     for irrelevant in irrelevant_terms:
# #         if re.search(irrelevant, text_lower):
# #             return None  # Return None to skip this condition
    
# #     # Clean up the text - remove unnecessary details
# #     text = re.sub(r',.*', '', text)  # Remove everything after first comma
# #     text = re.sub(r'\bof\b.*', '', text)  # Remove "of ..." parts
# #     text = re.sub(r'\bwith(out)?\b.*', '', text)  # Remove "with/without ..." parts
# #     text = re.sub(r'\bin\b.*', '', text)  # Remove "in ..." parts
    
# #     # Extract the main medical condition (first 1-3 words)
# #     words = text.split()[:3]
    
# #     # Medical condition synonyms for clarity
# #     condition_map = {
# #         "indigestion": "Indigestion",
# #         "gastritis": "Stomach inflammation", 
# #         "dyspepsia": "Indigestion",
# #         "abdominal": "Abdominal pain",
# #         "gastroenteritis": "Stomach infection",
# #         "peptic": "Stomach ulcer",
# #         "acid": "Acid reflux",
# #         "heartburn": "Heartburn",
# #         "nausea": "Nausea",
# #         "cardiac": "Heart condition",
# #         "myocardial": "Heart attack",
# #         "pneumonia": "Pneumonia",
# #         "respiratory": "Breathing problems",
# #         "bronchitis": "Bronchitis",
# #         "asthma": "Asthma",
# #         "hypertension": "High blood pressure",
# #         "diabetes": "Diabetes",
# #         "migraine": "Migraine",
# #         "arthritis": "Joint pain",
# #         "dermatitis": "Skin rash",
# #         "sinusitis": "Sinus infection",
# #         "urinary": "Urinary infection",
# #         "oral": "Mouth condition",
# #         "dental": "Tooth problem"
# #     }
    
# #     result = " ".join(words).strip()
# #     result_lower = result.lower()
    
# #     # Apply condition mapping
# #     for medical_term, simple_name in condition_map.items():
# #         if medical_term in result_lower:
# #             return simple_name
    
# #     # If it's a reasonable medical term, capitalize and return
# #     if len(result.split()) <= 3 and any(char.isalpha() for char in result):
# #         return result.capitalize()
    
# #     return None  # Skip if not a clear medical condition

# # def get_fallback_conditions(symptom, additional_symptoms=""):
# #     """Provide sensible medical conditions based on symptom keywords."""
# #     symptom_lower = f"{symptom} {additional_symptoms}".lower()
    
# #     fallback_conditions = {
# #         # Stomach/Digestive
# #         "stomach": ["Indigestion", "Gastritis", "Acid reflux"],
# #         "nausea": ["Stomach upset", "Food poisoning", "Gastritis"],
# #         "vomit": ["Stomach infection", "Food poisoning", "Gastritis"],
# #         "diarrhea": ["Stomach infection", "Food poisoning", "Intestinal infection"],
        
# #         # Chest/Heart
# #         "chest": ["Chest pain", "Heart condition", "Muscle strain"],
# #         "heart": ["Heart condition", "Cardiac issue", "Chest pain"],
# #         "breathe": ["Breathing problems", "Asthma", "Respiratory infection"],
        
# #         # Head
# #         "headache": ["Tension headache", "Migraine", "Sinus headache"],
# #         "head": ["Headache", "Migraine", "Tension headache"],
# #         "dizzy": ["Dizziness", "Low blood pressure", "Inner ear problem"],
        
# #         # General Pain
# #         "pain": ["Pain condition", "Inflammation", "Muscle strain"],
# #         "ache": ["Body aches", "Muscle pain", "Inflammation"],
# #         "fever": ["Infection", "Viral illness", "Bacterial infection"],
        
# #         # Throat/Respiratory
# #         "throat": ["Sore throat", "Throat infection", "Strep throat"],
# #         "cough": ["Cough", "Respiratory infection", "Bronchitis"],
        
# #         # Other
# #         "tired": ["Fatigue", "Exhaustion", "Sleep disorder"],
# #         "rash": ["Skin rash", "Allergic reaction", "Dermatitis"]
# #     }
    
# #     # Find matching conditions
# #     for keyword, conditions in fallback_conditions.items():
# #         if keyword in symptom_lower:
# #             return conditions
    
# #     # Default fallback
# #     return ["Medical condition", "Health issue", "Symptoms requiring evaluation"]

# # def predict_condition(symptom: str, additional_info=None):
# #     """Enhanced prediction with smart filtering and fallbacks."""
    
# #     # Check for high-priority symptom combinations
# #     urgent_combinations = [
# #         ["chest pain", "left arm", "shortness"],
# #         ["chest pain", "jaw pain", "nausea"], 
# #         ["chest pain", "left hand", "breathe"],
# #         ["severe headache", "vision", "nausea"],
# #         ["difficulty breathing", "chest pain", "arm pain"]
# #     ]
    
# #     full_symptoms = f"{symptom} {additional_info or ''}".lower()
# #     is_urgent = any(all(keyword in full_symptoms for keyword in combo) 
# #                    for combo in urgent_combinations)
    
# #     # Enhanced prompt with better context
# #     if additional_info:
# #         prompt = f"""### System:
# # You are a medical diagnostic AI. Provide clear, simple medical condition names only.

# # ### User:
# # Primary symptom: {symptom}
# # Additional symptoms: {additional_info}

# # ### Assistant:
# # Medical condition:"""
# #     else:
# #         prompt = f"""### System:
# # You are a medical diagnostic AI. Provide clear, simple medical condition names only.

# # ### User:
# # Symptom: {symptom}

# # ### Assistant:
# # Medical condition:"""

# #     try:
# #         outputs = symptom_checker(
# #             prompt,
# #             max_length=60,  # Shorter to avoid long irrelevant text
# #             num_return_sequences=5,  # More attempts to get good conditions
# #             do_sample=True,
# #             temperature=0.3,  # Lower temperature for more focused responses
# #             top_p=0.7,
# #             pad_token_id=tokenizer.eos_token_id
# #         )

# #         conditions = []
# #         for output in outputs:
# #             generated = output["generated_text"].replace(prompt, "").strip()
# #             cleaned = clean_text(generated)
            
# #             # Only add if cleaned is not None and makes sense
# #             if cleaned and cleaned not in conditions:
# #                 conditions.append(cleaned)
                
# #             # Stop when we have enough good conditions
# #             if len(conditions) >= 3:
# #                 break
        
# #         # If no reasonable conditions found, use fallback
# #         if not conditions:
# #             conditions = get_fallback_conditions(symptom, additional_info)
        
# #         # Add urgency warning for high-priority cases
# #         if is_urgent and conditions:
# #             conditions[0] = f"🚨 URGENT: {conditions[0]} - Seek immediate medical attention"
        
# #         return conditions[:3]
        
# #     except Exception as e:
# #         # Fallback on error
# #         return get_fallback_conditions(symptom, additional_info)

# # def format_condition_display(conditions, symptom, additional_symptoms="", severity=""):
# #     """Format conditions with better medical presentation."""
    
# #     # Check symptom severity for presentation
# #     full_symptoms = f"{symptom} {additional_symptoms}".lower()
    
# #     urgent_keywords = ["chest pain", "difficulty breathing", "severe", "sudden", "crushing"]
# #     is_concerning = any(keyword in full_symptoms for keyword in urgent_keywords)
    
# #     # Check if severity is high (7+ out of 10)
# #     high_severity = False
# #     try:
# #         if severity and any(char.isdigit() for char in severity):
# #             severity_num = int(re.search(r'\d+', severity).group())
# #             high_severity = severity_num >= 7
# #     except:
# #         pass
    
# #     formatted_reply = "🩺 **Medical Assessment:**\n\n"
    
# #     if is_concerning or high_severity:
# #         formatted_reply += "⚠️ **Important:** Your symptoms may require immediate medical attention.\n\n"
    
# #     formatted_reply += "**Possible conditions based on your symptoms:**\n"
    
# #     for i, condition in enumerate(conditions, 1):
# #         if "🚨 URGENT" in condition:
# #             formatted_reply += f"{i}. {condition}\n"
# #         else:
# #             formatted_reply += f"{i}. {condition}\n"
    
# #     formatted_reply += "\n📋 **Next Steps:**\n"
# #     if is_concerning or high_severity or any("🚨 URGENT" in cond for cond in conditions):
# #         formatted_reply += "• **Seek immediate medical attention** or call emergency services\n"
# #         formatted_reply += "• Do not delay medical evaluation\n"
# #         formatted_reply += "• If symptoms worsen, call 911 immediately\n"
# #     else:
# #         formatted_reply += "• Schedule an appointment with your doctor\n"
# #         formatted_reply += "• Monitor your symptoms closely\n"
# #         formatted_reply += "• Keep a symptom diary\n"
    
# #     formatted_reply += "\n⚠️ **Disclaimer:** This is for informational purposes only. Always consult qualified healthcare professionals for accurate medical advice."
    
# #     return formatted_reply

# # # ------------------------------
# # # Enhanced Conversation State Management
# # # ------------------------------
# # conversation_state = {
# #     "stage": "start",
# #     "symptom": "",
# #     "questions_asked": [],
# #     "answers": [],
# #     "conditions": [],
# #     "session_history": []
# # }

# # def reset_conversation():
# #     """Reset conversation for new symptom input"""
# #     global conversation_state
# #     if conversation_state["symptom"] and conversation_state["conditions"]:
# #         conversation_state["session_history"].append({
# #             "symptom": conversation_state["symptom"],
# #             "questions": conversation_state["questions_asked"].copy(),
# #             "answers": conversation_state["answers"].copy(),
# #             "conditions": conversation_state["conditions"].copy()
# #         })
    
# #     conversation_state["stage"] = "start"
# #     conversation_state["symptom"] = ""
# #     conversation_state["questions_asked"] = []
# #     conversation_state["answers"] = []
# #     conversation_state["conditions"] = []

# # def is_new_symptom_request(message):
# #     """Check if user is describing new symptoms"""
# #     symptom_keywords = [
# #         "i have", "i'm experiencing", "i feel", "my symptoms are", 
# #         "i'm having", "new symptom", "another symptom", "different symptom",
# #         "pain", "ache", "hurt", "fever", "cough", "nausea", "dizzy", "headache"
# #     ]
# #     return any(keyword in message.lower() for keyword in symptom_keywords)

# # # ------------------------------
# # # Enhanced Chat Function with Dynamic Questions
# # # ------------------------------
# # def chat_predict(message, history):
# #     global conversation_state
# #     user_msg = message.strip()

# #     # Check if user wants to start over or report new symptoms after completion
# #     if conversation_state["stage"] == "predict":
# #         restart_keywords = ["new", "another", "different", "start over", "reset"]
        
# #         if is_new_symptom_request(user_msg) or any(keyword in user_msg.lower() for keyword in restart_keywords):
# #             reset_conversation()
# #             conversation_state["stage"] = "followup"
# #             conversation_state["symptom"] = user_msg
# #             conversation_state["questions_asked"] = []
# #             conversation_state["answers"] = []
            
# #             # Get first dynamic question
# #             next_question = select_question_set(user_msg, [])
# #             conversation_state["questions_asked"].append(next_question)
# #             return f"✅ I understand your new symptoms. Let me ask some specific questions.\n\n❓ {next_question}"
# #         else:
# #             return "💬 Would you like to check new symptoms? Just describe them, or type 'new symptoms' to start over."

# #     # Stage 1: Greeting or initial symptom
# #     greetings = ["hi", "hii", "hello", "hey", "good morning", "good evening", "good afternoon"]
# #     if conversation_state["stage"] == "start":
# #         if any(g in user_msg.lower() for g in greetings):
# #             return "👋 Hello! I'm your Smart Symptom Checker bot. Please describe your symptoms in detail."
# #         else:
# #             conversation_state["stage"] = "followup"
# #             conversation_state["symptom"] = user_msg
# #             conversation_state["questions_asked"] = []
# #             conversation_state["answers"] = []
            
# #             # Get first symptom-specific question
# #             next_question = select_question_set(user_msg, [])
# #             conversation_state["questions_asked"].append(next_question)
# #             return f"✅ I understand you're experiencing: **{user_msg}**\n\nLet me ask some targeted questions to better understand your condition.\n\n❓ {next_question}"

# #     # Stage 2: Dynamic follow-up questions
# #     elif conversation_state["stage"] == "followup":
# #         conversation_state["answers"].append(user_msg)
        
# #         # Get next question based on symptom and answers so far
# #         next_question = select_question_set(conversation_state["symptom"], conversation_state["answers"])
        
# #         if next_question and len(conversation_state["questions_asked"]) < 6:  # Limit to 6 questions max
# #             conversation_state["questions_asked"].append(next_question)
# #             return f"❓ {next_question}"
# #         else:
# #             # Move to prediction stage
# #             conversation_state["stage"] = "predict"
            
# #             # Combine all additional symptoms from answers
# #             additional_symptoms = " ".join(conversation_state["answers"])
            
# #             # Get severity if asked  
# #             severity_answer = ""
# #             for i, q in enumerate(conversation_state["questions_asked"]):
# #                 if "scale of 1" in q.lower() and i < len(conversation_state["answers"]):
# #                     severity_answer = conversation_state["answers"][i]
# #                     break
            
# #             conditions = predict_condition(conversation_state["symptom"], additional_symptoms)
# #             conversation_state["conditions"] = conditions
            
# #             reply = format_condition_display(
# #                 conditions, 
# #                 conversation_state["symptom"], 
# #                 additional_symptoms,
# #                 severity_answer
# #             )
# #             reply += "\n\n💬 **Want to check different symptoms? Just describe them!**"
# #             return reply

# #     return "Something went wrong. Please try again by describing your symptoms."

# # # ------------------------------
# # # Enhanced Report Generator
# # # ------------------------------
# # def generate_report():
# #     global conversation_state
    
# #     if not conversation_state["symptom"] and not conversation_state["session_history"]:
# #         return "<h3>No report available yet. Please complete one conversation first.</h3>"

# #     report_html = """
# #     <div style="font-family:Segoe UI, sans-serif; padding:20px; background:#f8fafc; border-radius:12px;">
# #         <h2 style="color:#1e40af;">📝 Comprehensive Symptom Analysis Report</h2>
# #         <hr>
# #     """
    
# #     session_count = 1
    
# #     # Add completed sessions from history
# #     for session in conversation_state["session_history"]:
# #         urgent_session = any("🚨 URGENT" in str(cond) for cond in session['conditions'])
# #         border_color = "#dc2626" if urgent_session else "#1e40af"
        
# #         report_html += f"""
# #         <div style="margin-bottom:20px; padding:15px; background:#ffffff; border-radius:8px; border-left:4px solid {border_color};">
# #             <h3 style="color:{border_color};">Session {session_count}</h3>
# #             <p><b>Primary Symptom:</b> {session['symptom']}</p>
# #             <h4>Questions Asked & Answers:</h4>
# #             <ul>
# #                 {''.join([f"<li><b>Q:</b> {session['questions'][i]}<br><b>A:</b> {session['answers'][i]}</li>" for i in range(min(len(session['questions']), len(session['answers'])))])}
# #             </ul>
# #             <h4>Predicted Conditions:</h4>
# #             <ol>
# #                 {''.join([f"<li style='color: #dc2626; font-weight: bold;'>{cond}</li>" if "🚨 URGENT" in str(cond) else f"<li>{cond}</li>" for cond in session['conditions']])}
# #             </ol>
# #         </div>
# #         """
# #         session_count += 1
    
# #     # Add current session if it's complete
# #     if conversation_state["symptom"] and conversation_state["conditions"]:
# #         urgent_current = any("🚨 URGENT" in str(cond) for cond in conversation_state['conditions'])
# #         border_color = "#dc2626" if urgent_current else "#059669"
        
# #         report_html += f"""
# #         <div style="margin-bottom:20px; padding:15px; background:#ffffff; border-radius:8px; border-left:4px solid {border_color};">
# #             <h3 style="color:{border_color};">Current Session</h3>
# #             <p><b>Primary Symptom:</b> {conversation_state['symptom']}</p>
# #             <h4>Questions Asked & Answers:</h4>
# #             <ul>
# #                 {''.join([f"<li><b>Q:</b> {conversation_state['questions_asked'][i]}<br><b>A:</b> {conversation_state['answers'][i]}</li>" for i in range(min(len(conversation_state['questions_asked']), len(conversation_state['answers'])))])}
# #             </ul>
# #             <h4>Predicted Conditions:</h4>
# #             <ol>
# #                 {''.join([f"<li style='color: #dc2626; font-weight: bold;'>{cond}</li>" if "🚨 URGENT" in str(cond) else f"<li>{cond}</li>" for cond in conversation_state['conditions']])}
# #             </ol>
# #         </div>
# #         """
    
# #     report_html += """
# #         <p style="color:#dc2626; font-size:14px; margin-top:15px; padding:10px; background:#fee2e2; border-radius:6px;">
# #             ⚠️ This is for informational purposes only. Please consult a licensed doctor for accurate medical advice.
# #         </p>
# #         <div style="margin-top:15px; text-align:center;">
# #             <button onclick="window.print()" style="background:#1e40af; color:white; padding:10px 20px; border:none; border-radius:6px; cursor:pointer;">
# #                 🖨️ Print Report
# #             </button>
# #         </div>
# #     </div>
# #     """
    
# #     return report_html

# # def clear_history():
# #     """Clear all conversation history"""
# #     global conversation_state
# #     conversation_state = {
# #         "stage": "start",
# #         "symptom": "",
# #         "questions_asked": [],
# #         "answers": [],
# #         "conditions": [],
# #         "session_history": []
# #     }
# #     return "<h3>History cleared! Ready for new symptom analysis.</h3>"

# # # ------------------------------
# # # Custom CSS Styling  
# # # ------------------------------
# # custom_css = """
# # body {
# #   background: linear-gradient(135deg, #dbeafe, #f0f9ff);
# #   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
# # }
# # .gradio-container {
# #   max-width: 900px !important;
# #   margin: auto !important;
# #   border-radius: 20px;
# #   overflow: hidden;
# #   box-shadow: 0px 8px 20px rgba(0,0,0,0.15);
# # }
# # .chatbot { 
# #   background: #ffffff; 
# #   border-radius: 16px; 
# #   min-height: 400px !important; 
# # }
# # .message.user { 
# #   background: #e0f2fe !important; 
# #   border-radius: 12px !important; 
# #   padding: 10px 14px !important; 
# # }
# # .message.bot { 
# #   background: #fef9c3 !important; 
# #   border-radius: 12px !important; 
# #   padding: 10px 14px !important; 
# # }
# # footer { display: none !important; }
# # """

# # # ------------------------------
# # # Enhanced Gradio App
# # # ------------------------------
# # with gr.Blocks(css=custom_css, title="💬 Smart Symptom Checker") as demo:
# #     gr.Markdown("# 💬 Smart Symptom Checker with Dynamic Questions")
# #     gr.Markdown("*Intelligent medical symptom analysis with specialized, symptom-specific follow-up questions*")
    
# #     with gr.Tab("💬 Chat"):
# #         gr.ChatInterface(
# #             fn=chat_predict,
# #             title="💬 Smart Symptom Checker",
# #             description="🎯 **Advanced symptom analysis** - I'll ask targeted questions based on your specific symptoms (chest pain, headache, stomach issues, etc.) to provide the most accurate health insights.",
# #             examples=[
# #                 "I have severe chest pain",
# #                 "I've been having terrible headaches",
# #                 "My stomach really hurts",
# #                 "I can't stop coughing",
# #                 "I feel dizzy and nauseous"
# #             ],
# #             type="messages"
# #         )
    
# #     with gr.Tab("📄 Report"):
# #         report_output = gr.HTML()
# #         with gr.Row():
# #             refresh_btn = gr.Button("🔄 Generate Detailed Report", variant="primary")
# #             clear_btn = gr.Button("🗑️ Clear History", variant="secondary")
        
# #         refresh_btn.click(fn=generate_report, outputs=report_output)
# #         clear_btn.click(fn=clear_history, outputs=report_output)

# # if __name__ == "__main__":
# #     demo.launch(server_name="127.0.0.1", server_port=6397)


# import os, certifi, re, json
# os.environ["SSL_CERT_FILE"] = certifi.where()

# import gradio as gr
# from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
# import hashlib
# from datetime import datetime

# # ------------------------------
# # Load the fine-tuned model
# # ------------------------------
# model_path = "medical_symptom_checker_v1"
# model = AutoModelForCausalLM.from_pretrained(model_path)
# tokenizer = AutoTokenizer.from_pretrained(model_path)
# symptom_checker = pipeline("text-generation", model=model, tokenizer=tokenizer)

# # ------------------------------
# # Enhanced User Management with Session Persistence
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
#                 "profile_complete": True
#             }
#         }
#         self.current_user = None
        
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
    
#     def update_profile(self, age, gender):
#         if self.current_user:
#             self.users_db[self.current_user]["age"] = age
#             self.users_db[self.current_user]["gender"] = gender
#             self.users_db[self.current_user]["profile_complete"] = True
#             return True
#         return False

# session_manager = UserSession()

# # ------------------------------
# # Complete Dynamic Symptom Questions Database (ALL 12 categories)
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

# # ------------------------------
# # Complete Medical Analysis Functions
# # ------------------------------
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

# def chat_predict(message, history):
#     global conversation_state
#     user_msg = message.strip()

#     if conversation_state["stage"] == "predict":
#         restart_keywords = ["new", "another", "different", "start over", "reset"]
        
#         if is_new_symptom_request(user_msg) or any(keyword in user_msg.lower() for keyword in restart_keywords):
#             reset_conversation()
#             conversation_state["stage"] = "followup"
#             conversation_state["symptom"] = user_msg
#             conversation_state["questions_asked"] = []
#             conversation_state["answers"] = []
            
#             next_question = select_question_set(user_msg, [])
#             conversation_state["questions_asked"].append(next_question)
#             return f"✅ I understand your new symptoms. Let me ask some specific questions.\n\n❓ {next_question}"
#         else:
#             return "💬 Would you like to check new symptoms? Just describe them, or type 'new symptoms' to start over."

#     greetings = ["hi", "hii", "hello", "hey", "good morning", "good evening", "good afternoon"]
#     if conversation_state["stage"] == "start":
#         if any(g in user_msg.lower() for g in greetings):
#             return f"👋 Hello **{session_manager.current_user}**! I'm your Smart Symptom Checker. Please describe your symptoms in detail."
#         else:
#             conversation_state["stage"] = "followup"
#             conversation_state["symptom"] = user_msg
#             conversation_state["questions_asked"] = []
#             conversation_state["answers"] = []
            
#             next_question = select_question_set(user_msg, [])
#             conversation_state["questions_asked"].append(next_question)
#             return f"✅ I understand you're experiencing: **{user_msg}**\n\nLet me ask some targeted questions to better understand your condition.\n\n❓ {next_question}"

#     elif conversation_state["stage"] == "followup":
#         conversation_state["answers"].append(user_msg)
        
#         next_question = select_question_set(conversation_state["symptom"], conversation_state["answers"])
        
#         if next_question and len(conversation_state["questions_asked"]) < 6:
#             conversation_state["questions_asked"].append(next_question)
#             return f"❓ {next_question}"
#         else:
#             conversation_state["stage"] = "predict"
            
#             additional_symptoms = " ".join(conversation_state["answers"])
            
#             severity_answer = ""
#             for i, q in enumerate(conversation_state["questions_asked"]):
#                 if "scale of 1" in q.lower() and i < len(conversation_state["answers"]):
#                     severity_answer = conversation_state["answers"][i]
#                     break
            
#             conditions = predict_condition(conversation_state["symptom"], additional_symptoms)
#             conversation_state["conditions"] = conditions
            
#             reply = format_condition_display(
#                 conditions, 
#                 conversation_state["symptom"], 
#                 additional_symptoms,
#                 severity_answer
#             )
#             reply += "\n\n💬 **Want to check different symptoms? Just describe them!**"
#             return reply

#     return "Something went wrong. Please try again by describing your symptoms."

# # ------------------------------
# # Complete Report Generation with Enhanced HTML
# # ------------------------------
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
#             <p style="margin: 5px 0;"><strong>Report Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
#         </div>
#     """
    
#     session_count = 1
    
#     # Add completed sessions from history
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
    
#     # Add current session if it's complete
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
# # Complete CSS with WhatsApp Chat & Back Button Styling
# # ------------------------------
# modern_css = """
# @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

# :root {
#     --primary-color: #25d366;
#     --primary-hover: #20b858;
#     --secondary-color: #10b981;
#     --background-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
#     --card-bg: rgba(255, 255, 255, 0.95);
#     --text-primary: #1f2937;
#     --border-radius: 16px;
# }

# * {
#     font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
# }

# body {
#     background: var(--background-gradient);
#     margin: 0;
#     padding: 0;
#     min-height: 100vh;
# }

# .gradio-container {
#     max-width: 1200px !important;
#     margin: 0 auto !important;
#     padding: 20px;
#     background: none !important;
# }

# /* WhatsApp-style Chat Interface */
# .chatbot {
#     background: white !important;
#     border-radius: 16px !important;
#     box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12) !important;
#     border: 1px solid #e5e7eb !important;
#     min-height: 500px !important;
#     max-height: 600px !important;
#     width: 100% !important;
# }

# .message.user {
#     background: #e3f2fd !important;
#     color: #1f2937 !important;
#     border: none !important;
#     border-radius: 18px 18px 4px 18px !important;
#     padding: 8px 12px !important;
#     margin: 4px 0 !important;
#     max-width: fit-content !important;
#     margin-left: auto !important;
#     margin-right: 12px !important;
#     box-shadow: none !important;
#     font-size: 14px !important;
#     line-height: 1.3 !important;
#     float: right !important;
#     clear: both !important;
# }

# .message.bot {
#     background: #fff8e1 !important;
#     color: #1f2937 !important;
#     border: none !important;
#     border-radius: 18px 18px 18px 4px !important;
#     padding: 8px 12px !important;
#     margin: 4px 0 !important;
#     max-width: 85% !important;
#     margin-left: 12px !important;
#     margin-right: auto !important;
#     box-shadow: none !important;
#     font-size: 14px !important;
#     line-height: 1.4 !important;
#     float: left !important;
#     clear: both !important;
# }

# .chatbot .overflow-y-auto {
#     padding: 16px 8px !important;
#     background: white !important;
#     overflow-x: hidden !important;
# }

# /* Hide action buttons */
# .chatbot button[title="Refresh"], 
# .chatbot button[title="Undo"], 
# .chatbot button[aria-label="Refresh"], 
# .chatbot button[aria-label="Undo"],
# .chatbot .message ~ div:not(.message),
# .chatbot button:not([type="submit"]):not(.example) {
#     display: none !important;
# }

# .chatbot button[type="submit"] {
#     background: var(--primary-color) !important;
#     color: white !important;
#     border: none !important;
#     border-radius: 50% !important;
#     width: 38px !important;
#     height: 38px !important;
#     display: flex !important;
#     align-items: center !important;
#     justify-content: center !important;
#     cursor: pointer !important;
#     transition: all 0.2s ease !important;
#     box-shadow: none !important;
# }

# .chatbot button[type="submit"]:hover {
#     background: var(--primary-hover) !important;
# }

# /* Buttons */
# .btn-primary {
#     background: linear-gradient(135deg, var(--primary-color), var(--primary-hover)) !important;
#     color: white !important;
#     border: none !important;
#     border-radius: 12px !important;
#     padding: 14px 28px !important;
#     font-size: 1rem !important;
#     font-weight: 600 !important;
#     cursor: pointer !important;
#     transition: all 0.3s ease !important;
#     box-shadow: 0 4px 15px rgba(37, 211, 102, 0.3) !important;
#     min-width: 120px !important;
# }

# .btn-primary:hover {
#     transform: translateY(-1px) !important;
#     box-shadow: 0 6px 20px rgba(37, 211, 102, 0.4) !important;
# }

# .btn-secondary {
#     background: #f8fafc !important;
#     color: #475569 !important;
#     border: 2px solid #e2e8f0 !important;
#     border-radius: 12px !important;
#     padding: 12px 24px !important;
#     font-size: 1rem !important;
#     font-weight: 500 !important;
#     cursor: pointer !important;
#     transition: all 0.3s ease !important;
# }

# .btn-secondary:hover {
#     border-color: var(--primary-color) !important;
#     color: var(--primary-hover) !important;
#     background: #f0fdf4 !important;
# }

# /* Back button specific styling */
# .back-button {
#     background: linear-gradient(135deg, #6b7280, #4b5563) !important;
#     color: white !important;
#     border: none !important;
#     border-radius: 12px !important;
#     padding: 10px 20px !important;
#     font-size: 0.9rem !important;
#     font-weight: 500 !important;
#     cursor: pointer !important;
#     transition: all 0.3s ease !important;
#     margin-bottom: 20px !important;
#     box-shadow: 0 2px 10px rgba(107, 114, 128, 0.3) !important;
# }

# .back-button:hover {
#     background: linear-gradient(135deg, #4b5563, #374151) !important;
#     transform: translateY(-1px) !important;
# }

# /* Form elements */
# .gradio-textbox, .gradio-dropdown, .gradio-number {
#     border-radius: 10px !important;
#     border: 2px solid #e5e7eb !important;
#     padding: 12px 14px !important;
#     font-size: 14px !important;
#     transition: border-color 0.3s ease !important;
#     background: white !important;
#     color: #1f2937 !important;
# }

# .gradio-textbox:focus, .gradio-dropdown:focus, .gradio-number:focus {
#     border-color: var(--primary-color) !important;
#     box-shadow: 0 0 0 3px rgba(37, 211, 102, 0.1) !important;
#     outline: none !important;
# }

# .gradio-radio label {
#     background: #f8fafc !important;
#     border: 2px solid #e2e8f0 !important;
#     border-radius: 10px !important;
#     padding: 14px 18px !important;
#     margin: 6px !important;
#     cursor: pointer !important;
#     transition: all 0.2s ease !important;
#     display: block !important;
#     font-size: 14px !important;
#     color: #475569 !important;
# }

# .gradio-radio label:hover {
#     border-color: var(--primary-color) !important;
#     background: #f0fdf4 !important;
# }

# .gradio-radio input:checked + label {
#     border-color: var(--primary-color) !important;
#     background: #dcfce7 !important;
#     color: #166534 !important;
# }

# /* Clean tabs */
# .gradio-tab-nav button {
#     background: #f8fafc !important;
#     border: 2px solid #e2e8f0 !important;
#     color: #64748b !important;
#     padding: 10px 20px !important;
#     margin-right: 6px !important;
#     border-radius: 10px !important;
#     font-size: 14px !important;
#     font-weight: 500 !important;
#     transition: all 0.2s ease !important;
# }

# .gradio-tab-nav button.selected {
#     background: #dcfce7 !important;
#     color: #166534 !important;
#     border-color: var(--primary-color) !important;
# }

# /* Responsive design */
# @media (max-width: 768px) {
#     .gradio-container {
#         max-width: 100% !important;
#         padding: 15px !important;
#     }
    
#     .chatbot {
#         min-height: 450px !important;
#     }
    
#     .message.user {
#         max-width: 60% !important;
#     }
    
#     .message.bot {
#         max-width: 90% !important;
#         font-size: 13px !important;
#     }
# }

# footer {
#     display: none !important;
# }

# ::-webkit-scrollbar {
#     width: 4px;
# }

# ::-webkit-scrollbar-track {
#     background: transparent;
# }

# ::-webkit-scrollbar-thumb {
#     background: #cbd5e1;
#     border-radius: 10px;
# }
# """

# # ------------------------------
# # Complete Main Application with BrowserState and Back Navigation
# # ------------------------------
# def create_main_app():
#     with gr.Blocks(css=modern_css, title="🏥 MedMind - Smart Symptom Checker") as demo:
        
#         # Browser State for session persistence
#         user_session = gr.BrowserState({
#             "logged_in": False,
#             "username": "",
#             "current_page": "landing",
#             "age": None,
#             "gender": None,
#             "chat_history": [],
#             "conversation_state": conversation_state
#         })
        
#         # Landing Page
#         with gr.Column(visible=True) as landing_page:
#             gr.HTML("""
#             <div style="background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(20px); border-radius: 16px; box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12); padding: 60px 40px; text-align: center; margin: 40px 0;">
#                 <h1 style="font-size: 3.5rem; font-weight: 700; color: #2563eb; margin-bottom: 20px; line-height: 1.2;">🏥 MedMind</h1>
#                 <p style="font-size: 1.3rem; color: #6b7280; margin-bottom: 40px; line-height: 1.6; max-width: 600px; margin-left: auto; margin-right: auto;">
#                     Your intelligent health companion powered by advanced AI. 
#                     Get personalized symptom analysis with targeted medical questions 
#                     and professional-grade health insights.
#                 </p>
#             </div>
#             """)
#             start_btn = gr.Button("🚀 Start Health Check", variant="primary", size="lg")
        
#         # Authentication Page
#         with gr.Column(visible=False) as auth_page:
#             back_to_landing = gr.Button("← Back to Home", elem_classes="back-button")
            
#             gr.HTML("""
#             <div style="background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(20px); border-radius: 16px; box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12); padding: 40px; margin: 40px auto; max-width: 450px;">
#                 <h2 style="font-size: 2rem; font-weight: 600; color: #2563eb; margin-bottom: 30px; text-align: center;">🔐 Welcome Back</h2>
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
#             <div style="background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(20px); border-radius: 16px; box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12); padding: 40px; margin: 40px auto; max-width: 600px;">
#                 <h2 style="font-size: 2rem; font-weight: 600; color: #2563eb; margin-bottom: 30px; text-align: center;">📅 What's Your Age?</h2>
#                 <p style="text-align: center; color: #6b7280; margin-bottom: 30px;">
#                     This helps us provide more accurate health insights
#                 </p>
#             </div>
#             """)
#             age_input = gr.Number(label="Age", value=25, minimum=1, maximum=120)
#             age_continue = gr.Button("Continue", variant="primary")
        
#         # Gender Selection Page
#         with gr.Column(visible=False) as gender_page:
#             back_to_age = gr.Button("← Back to Age", elem_classes="back-button")
            
#             gr.HTML("""
#             <div style="background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(20px); border-radius: 16px; box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12); padding: 40px; margin: 40px auto; max-width: 600px;">
#                 <h2 style="font-size: 2rem; font-weight: 600; color: #2563eb; margin-bottom: 30px; text-align: center;">👤 Select Your Gender</h2>
#                 <p style="text-align: center; color: #6b7280; margin-bottom: 30px;">
#                     Some medical conditions vary by gender
#                 </p>
#             </div>
#             """)
#             gender_choice = gr.Radio(
#                 choices=["Male", "Female", "Non-binary", "Prefer not to say"],
#                 label="Gender",
#                 value="Male"
#             )
#             gender_continue = gr.Button("Start Health Check", variant="primary")
        
#         # Chat Interface Page
#         with gr.Column(visible=False) as chat_page:
#             back_to_gender = gr.Button("← Back to Gender", elem_classes="back-button")
#             user_info = gr.HTML()
            
#             with gr.Tab("💬 Symptom Analysis"):
#                 chat_interface = gr.ChatInterface(
#                     fn=chat_predict,
#                     title="💬 MedMind - AI Health Assistant",
#                     description="🎯 **Advanced symptom analysis** - I'll ask targeted questions based on your specific symptoms to provide accurate health insights.",
#                     examples=[
#                         "I have severe chest pain",
#                         "I've been having terrible headaches", 
#                         "My stomach really hurts",
#                         "I can't stop coughing",
#                         "I feel dizzy and nauseous"
#                     ],
#                     type="messages"
#                 )
            
#             with gr.Tab("📄 Health Report"):
#                 report_output = gr.HTML()
#                 with gr.Row():
#                     refresh_btn = gr.Button("🔄 Generate Detailed Report", variant="primary")
#                     clear_btn = gr.Button("🗑️ Clear History", variant="secondary")
        
#         # Enhanced Navigation Functions with State Persistence
#         def navigate_to_auth(session_data):
#             session_data["current_page"] = "auth"
#             return (
#                 gr.update(visible=False),  # landing_page
#                 gr.update(visible=True),   # auth_page
#                 gr.update(visible=False),  # age_page
#                 gr.update(visible=False),  # gender_page
#                 gr.update(visible=False),  # chat_page
#                 session_data
#             )
        
#         def navigate_to_age(session_data):
#             session_data["current_page"] = "age"
#             return (
#                 gr.update(visible=False),  # landing_page
#                 gr.update(visible=False),  # auth_page
#                 gr.update(visible=True),   # age_page
#                 gr.update(visible=False),  # gender_page
#                 gr.update(visible=False),  # chat_page
#                 session_data
#             )
        
#         def navigate_to_gender(session_data):
#             session_data["current_page"] = "gender"
#             return (
#                 gr.update(visible=False),  # landing_page
#                 gr.update(visible=False),  # auth_page
#                 gr.update(visible=False),  # age_page
#                 gr.update(visible=True),   # gender_page
#                 gr.update(visible=False),  # chat_page
#                 session_data
#             )
        
#         def navigate_to_chat(age, gender, session_data):
#             session_manager.update_profile(age, gender)
#             session_data["current_page"] = "chat"
#             session_data["age"] = age
#             session_data["gender"] = gender
            
#             user_info_html = f"""
#             <div style="background: rgba(37, 99, 235, 0.1); padding: 15px; border-radius: 12px; margin-bottom: 20px;">
#                 <h3 style="margin: 0; color: #2563eb;">👋 Welcome, {session_manager.current_user}!</h3>
#                 <p style="margin: 8px 0 0 0; color: #6b7280;">
#                     Age: {age} | Gender: {gender}
#                 </p>
#             </div>
#             """
            
#             return (
#                 gr.update(visible=False),  # landing_page
#                 gr.update(visible=False),  # auth_page
#                 gr.update(visible=False),  # age_page
#                 gr.update(visible=False),  # gender_page
#                 gr.update(visible=True),   # chat_page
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
#                     session_data
#                 )
        
#         # Back button navigation functions
#         def go_back_to_landing(session_data):
#             session_data["current_page"] = "landing"
#             return (
#                 gr.update(visible=True),   # landing_page
#                 gr.update(visible=False),  # auth_page
#                 gr.update(visible=False),  # age_page
#                 gr.update(visible=False),  # gender_page
#                 gr.update(visible=False),  # chat_page
#                 session_data
#             )
        
#         def go_back_to_auth(session_data):
#             session_data["current_page"] = "auth"
#             return (
#                 gr.update(visible=False),  # landing_page
#                 gr.update(visible=True),   # auth_page
#                 gr.update(visible=False),  # age_page
#                 gr.update(visible=False),  # gender_page
#                 gr.update(visible=False),  # chat_page
#                 session_data
#             )
        
#         def go_back_to_age(session_data):
#             session_data["current_page"] = "age"
#             return (
#                 gr.update(visible=False),  # landing_page
#                 gr.update(visible=False),  # auth_page
#                 gr.update(visible=True),   # age_page
#                 gr.update(visible=False),  # gender_page
#                 gr.update(visible=False),  # chat_page
#                 session_data
#             )
        
#         def go_back_to_gender(session_data):
#             session_data["current_page"] = "gender"
#             return (
#                 gr.update(visible=False),  # landing_page
#                 gr.update(visible=False),  # auth_page
#                 gr.update(visible=False),  # age_page
#                 gr.update(visible=True),   # gender_page
#                 gr.update(visible=False),  # chat_page
#                 session_data
#             )
        
#         # Page restoration function
#         def restore_page_state(session_data):
#             current_page = session_data.get("current_page", "landing")
            
#             if current_page == "landing":
#                 return gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
#             elif current_page == "auth":
#                 return gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
#             elif current_page == "age":
#                 return gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)
#             elif current_page == "gender":
#                 return gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False)
#             elif current_page == "chat":
#                 return gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True)
#             else:
#                 return gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
        
#         # Load page state on startup
#         demo.load(
#             restore_page_state,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, chat_page]
#         )
        
#         # Forward navigation event handlers
#         start_btn.click(
#             navigate_to_auth,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, chat_page, user_session]
#         )
        
#         login_btn.click(
#             handle_login,
#             inputs=[username_login, password_login, user_session],
#             outputs=[login_status, landing_page, auth_page, age_page, gender_page, chat_page, user_session]
#         )
        
#         register_btn.click(
#             handle_register,
#             inputs=[username_reg, email_reg, password_reg, user_session],
#             outputs=[register_status, landing_page, auth_page, age_page, gender_page, chat_page, user_session]
#         )
        
#         age_continue.click(
#             navigate_to_gender,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, chat_page, user_session]
#         )
        
#         gender_continue.click(
#             navigate_to_chat,
#             inputs=[age_input, gender_choice, user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, chat_page, user_info, user_session]
#         )
        
#         # Back button event handlers
#         back_to_landing.click(
#             go_back_to_landing,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, chat_page, user_session]
#         )
        
#         back_to_auth.click(
#             go_back_to_auth,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, chat_page, user_session]
#         )
        
#         back_to_age.click(
#             go_back_to_age,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, chat_page, user_session]
#         )
        
#         back_to_gender.click(
#             go_back_to_gender,
#             inputs=[user_session],
#             outputs=[landing_page, auth_page, age_page, gender_page, chat_page, user_session]
#         )
        
#         # Report event handlers
#         refresh_btn.click(fn=generate_report, outputs=report_output)
#         clear_btn.click(fn=clear_history, outputs=report_output)
    
#     return demo

# # ------------------------------
# # Launch Application
# # ------------------------------
# if __name__ == "__main__":
#     app = create_main_app()
#     app.launch(server_name="127.0.0.1", server_port=6397, show_error=True)

import os, certifi, re, json
os.environ["SSL_CERT_FILE"] = certifi.where()

import gradio as gr
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
import hashlib
from datetime import datetime

# Enhanced translation setup using deep-translator (no httpx conflicts)
try:
    from deep_translator import GoogleTranslator
    import langdetect
    TRANSLATION_AVAILABLE = True
    print("✅ Translation libraries loaded successfully")
except ImportError:
    print("⚠️ Installing deep-translator and langdetect...")
    import subprocess
    import sys
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'deep-translator', 'langdetect'])
    try:
        from deep_translator import GoogleTranslator
        import langdetect
        TRANSLATION_AVAILABLE = True
        print("✅ Translation libraries installed and loaded")
    except ImportError:
        print("❌ Could not install translation libraries. Running without translation.")
        TRANSLATION_AVAILABLE = False

# ------------------------------
# Load the fine-tuned model
# ------------------------------
model_path = "medical_symptom_checker_v1"
model = AutoModelForCausalLM.from_pretrained(model_path)
tokenizer = AutoTokenizer.from_pretrained(model_path)
symptom_checker = pipeline("text-generation", model=model, tokenizer=tokenizer)

# ------------------------------
# Multilingual Translation Setup with deep-translator
# ------------------------------
# Language mapping (dropdown value to language code)
LANGUAGE_MAPPING = {
    'English': 'en',
    'हिंदी (Hindi)': 'hi',
    'தமிழ் (Tamil)': 'ta', 
    'తెలుగు (Telugu)': 'te',
    'বাংলা (Bengali)': 'bn',
    'मराठी (Marathi)': 'mr',
    'ગુજરાતી (Gujarati)': 'gu',
    'ಕನ್ನಡ (Kannada)': 'kn',
    'മലയാളം (Malayalam)': 'ml',
    'ਪੰਜਾਬੀ (Punjabi)': 'pa',
    'اردو (Urdu)': 'ur',
    'ଓଡ଼ିଆ (Odia)': 'or',
    'অসমীয়া (Assamese)': 'as'
}

# Global variable to track user's preferred language
USER_PREFERRED_LANGUAGE = 'en'

def translate_to_user_language(text, target_language='en'):
    """Translate text to user's preferred language using deep-translator"""
    if not TRANSLATION_AVAILABLE or target_language == 'en' or not target_language:
        return text
    
    try:
        translator = GoogleTranslator(source='en', target=target_language)
        return translator.translate(text)
    except Exception as e:
        print(f"Translation error: {e}")
        return text

def translate_from_user_language(text, source_language='en'):
    """Translate user input to English for processing using deep-translator"""
    if not TRANSLATION_AVAILABLE or source_language == 'en' or not source_language:
        return text
    
    try:
        translator = GoogleTranslator(source=source_language, target='en')
        return translator.translate(text)
    except Exception as e:
        print(f"Translation error: {e}")
        return text

def detect_language(text):
    """Detect the language of input text"""
    if not TRANSLATION_AVAILABLE:
        return 'en'
    
    try:
        detected = langdetect.detect(text)
        if detected in SUPPORTED_LANGUAGES:
            return detected
        return 'en'  # Default to English if unsupported language
    except:
        return 'en'

def get_translated_question(symptom, answers_so_far, target_language='en'):
    """Get next question translated to target language"""
    # Use existing English question selection logic
    next_question_en = select_question_set(symptom, answers_so_far)
    
    if not next_question_en:
        return None
    
    # Translate to target language
    if target_language != 'en':
        return translate_to_user_language(next_question_en, target_language)
    
    return next_question_en

# ------------------------------
# Enhanced User Management with Language Support
# ------------------------------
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
        
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_user(self, username, email, password):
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
    
    def login_user(self, username, password):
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
    
    def set_language(self, language_name):
        """Set user's preferred language from dropdown selection"""
        lang_code = LANGUAGE_MAPPING.get(language_name, 'en')
        self.current_language = lang_code
        if self.current_user:
            self.users_db[self.current_user]["preferred_language"] = lang_code
        global USER_PREFERRED_LANGUAGE
        USER_PREFERRED_LANGUAGE = lang_code
        return lang_code

session_manager = UserSession()

# ------------------------------
# Complete Dynamic Symptom Questions Database (ALL 13 categories)
# ------------------------------
SYMPTOM_QUESTIONS = {
    "chest": [
        "💓 Is the chest pain sharp, stabbing, crushing, or like pressure?",
        "⏰ Does the pain occur at rest or only with activity/exercise?",
        "📍 Does the pain spread to your arms, jaw, neck, or back?",
        "🫁 Do you have any shortness of breath with the chest pain?",
        "💊 Does the pain improve with rest or specific medications?"
    ],
    "headache": [
        "🎯 Where exactly is the headache located (front, back, sides, all over)?",
        "⚡ Is it a throbbing, pounding, sharp, or dull ache?",
        "🌟 Do you see flashing lights, zigzag lines, or have vision changes?",
        "🤢 Do you feel nauseous or have you vomited?",
        "📺 Does light or noise make the headache worse?"
    ],
    "stomach": [
        "📍 Where exactly is the stomach pain (upper, lower, right, left side)?",
        "🔥 Is it a burning, cramping, sharp, or dull pain?",
        "🍽️ Does eating make it better or worse?",
        "💩 Have you had any changes in bowel movements or color?",
        "🤮 Have you been nauseous, vomiting, or lost your appetite?"
    ],
    "cough": [
        "🫁 Are you coughing up any mucus or phlegm? What color?",
        "🌙 Is the cough worse at night or during the day?",
        "🔥 Do you have any fever or chills with the cough?",
        "💨 Are you experiencing any wheezing or whistling sounds?",
        "🏃 Does the cough get worse with activity or lying down?"
    ],
    "fever": [
        "🌡️ What is your current temperature if you've measured it?",
        "🥶 Are you having chills, sweats, or feeling very cold?",
        "💧 Are you drinking enough fluids and staying hydrated?",
        "😴 Are you feeling unusually tired or weak?",
        "🤧 Do you have other symptoms like sore throat, runny nose, or body aches?"
    ],
    "pain": [
        "📊 On a scale of 1-10, how severe is your pain right now?",
        "⚡ Is the pain constant, or does it come and go in waves?",
        "🎯 Can you point to exactly where it hurts the most?",
        "💊 Have you taken any pain medications? Did they help?",
        "🏃 What makes the pain better or worse (movement, rest, heat, cold)?"
    ],
    "nausea": [
        "🤮 Have you actually vomited or just feel like you might?",
        "🍽️ When did you last eat, and what did you have?",
        "💧 Are you able to keep fluids down?",
        "😵 Do you feel dizzy or lightheaded along with the nausea?",
        "💩 Have you had diarrhea or any other stomach symptoms?"
    ],
    "breath": [
        "🫁 Are you having trouble breathing in, out, or both?",
        "🏃 Does the shortness of breath happen with activity or even at rest?",
        "🛏️ Do you need extra pillows to sleep or feel breathless lying flat?",
        "🫀 Do you have any chest pain with the breathing difficulty?",
        "🦵 Have you noticed any swelling in your legs or ankles?"
    ],
    "dizzy": [
        "🌀 Do you feel like you're spinning, or like the room is spinning?",
        "⚖️ Do you feel unsteady or like you might fall?",
        "🤢 Do you feel nauseous or have you vomited with the dizziness?",
        "👂 Do you have any ringing in your ears or hearing changes?",
        "🚶 Does the dizziness happen when you stand up quickly?"
    ],
    "rash": [
        "🎨 What does the rash look like (red bumps, flat spots, blisters)?",
        "📍 Where on your body did the rash first appear?",
        "🔥 Is the rash itchy, painful, or burning?",
        "🧴 Have you used any new soaps, detergents, or skincare products?",
        "💊 Have you started any new medications recently?"
    ],
    "throat": [
        "😣 Is your throat more sore on one side or both sides equally?",
        "🍯 Does swallowing liquids or solids make it worse?",
        "🔥 Do you have a fever along with the sore throat?",
        "👄 Are your glands/lymph nodes in your neck swollen or tender?",
        "🗣️ Is your voice hoarse or have you lost your voice?"
    ],
    "tired": [
        "😴 How long have you been feeling this tired?",
        "🛏️ Are you getting your usual amount of sleep at night?",
        "⚡ Is this a sudden tiredness or gradual over time?",
        "🏃 Are you tired even after resting or sleeping?",
        "🧠 Are you having trouble concentrating or thinking clearly?"
    ],
    "urinary": [
        "🔥 Do you have burning or pain when urinating?",
        "⏰ Are you urinating more frequently than usual?",
        "🚨 Is there any urgency (sudden strong need to urinate)?",
        "🎨 Have you noticed any change in urine color or smell?",
        "🤒 Do you have any lower back or pelvic pain?"
    ]
}

GENERAL_QUESTIONS = [
    "⏳ How long have you been experiencing these symptoms?",
    "📈 On a scale of 1–10, how severe would you rate your symptoms?",
    "⚡ Does anything make the symptoms better or worse?",
    "🕐 Do the symptoms happen at specific times (morning, night, after eating)?",
    "💊 Have you taken any medications or tried any remedies?",
    "🏥 Have you ever had these symptoms before?"
]

# ------------------------------
# Complete Medical Analysis Functions
# (Keep all your existing functions exactly as they are)
# ------------------------------
def get_symptom_specific_questions(symptom_text):
    symptom_lower = symptom_text.lower()
    
    symptom_keywords = {
        "chest pain": "chest", "chest": "chest", "heart": "chest",
        "headache": "headache", "head": "headache", "migraine": "headache",
        "stomach": "stomach", "abdominal": "stomach", "belly": "stomach",
        "nausea": "nausea", "vomit": "nausea", "cough": "cough",
        "fever": "fever", "temperature": "fever", "pain": "pain", "ache": "pain", "hurt": "pain",
        "breath": "breath", "breathing": "breath", "shortness": "breath",
        "dizzy": "dizzy", "dizziness": "dizzy", "lightheaded": "dizzy",
        "rash": "rash", "skin": "rash", "throat": "throat", "sore throat": "throat",
        "tired": "tired", "fatigue": "tired", "exhausted": "tired",
        "urinary": "urinary", "urine": "urinary", "bathroom": "urinary"
    }
    
    for keyword, category in symptom_keywords.items():
        if keyword in symptom_lower:
            return SYMPTOM_QUESTIONS.get(category, GENERAL_QUESTIONS)
    
    return GENERAL_QUESTIONS

def select_question_set(symptom, answers_so_far):
    specific_questions = get_symptom_specific_questions(symptom)
    
    if len(answers_so_far) <= 2:
        if len(answers_so_far) < len(specific_questions):
            return specific_questions[len(answers_so_far)]
    
    general_index = len(answers_so_far) - len(specific_questions[:3])
    if general_index < len(GENERAL_QUESTIONS):
        return GENERAL_QUESTIONS[general_index]
    
    return None

def clean_text(text: str):
    text = re.sub(r'###.*?###', '', text)
    text = re.sub(r'User:.*?[A-Z0-9]+', '', text)
    text = re.sub(r'##+', '', text)
    text = text.strip().replace("\n", " ")
    text = re.sub(r'\s+', ' ', text)
    
    irrelevant_terms = [
        "lactating mother", "fetus", "pregnancy", "trimester", "delivery",
        "muscle.*tendon", "without bleeding", "with bleeding", "abscess",
        "right hand", "left hand", "during surgery", "post-operative",
        "unspecified", "stage", "complications", "third trimester", "second trimester"
    ]
    
    text_lower = text.lower()
    
    for irrelevant in irrelevant_terms:
        if re.search(irrelevant, text_lower):
            return None
    
    text = re.sub(r',.*', '', text)
    text = re.sub(r'\bof\b.*', '', text)
    text = re.sub(r'\bwith(out)?\b.*', '', text)
    text = re.sub(r'\bin\b.*', '', text)
    
    words = text.split()[:3]
    
    condition_map = {
        "indigestion": "Indigestion", "gastritis": "Stomach inflammation", 
        "dyspepsia": "Indigestion", "abdominal": "Abdominal pain",
        "gastroenteritis": "Stomach infection", "peptic": "Stomach ulcer",
        "acid": "Acid reflux", "heartburn": "Heartburn", "nausea": "Nausea",
        "cardiac": "Heart condition", "myocardial": "Heart attack",
        "pneumonia": "Pneumonia", "respiratory": "Breathing problems",
        "bronchitis": "Bronchitis", "asthma": "Asthma",
        "hypertension": "High blood pressure", "diabetes": "Diabetes",
        "migraine": "Migraine", "arthritis": "Joint pain",
        "dermatitis": "Skin rash", "sinusitis": "Sinus infection",
        "urinary": "Urinary infection", "oral": "Mouth condition",
        "dental": "Tooth problem"
    }
    
    result = " ".join(words).strip()
    result_lower = result.lower()
    
    for medical_term, simple_name in condition_map.items():
        if medical_term in result_lower:
            return simple_name
    
    if len(result.split()) <= 3 and any(char.isalpha() for char in result):
        return result.capitalize()
    
    return None

def get_fallback_conditions(symptom, additional_symptoms=""):
    symptom_lower = f"{symptom} {additional_symptoms}".lower()
    
    fallback_conditions = {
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
        "rash": ["Skin rash", "Allergic reaction", "Dermatitis"]
    }
    
    for keyword, conditions in fallback_conditions.items():
        if keyword in symptom_lower:
            return conditions
    
    return ["Medical condition", "Health issue", "Symptoms requiring evaluation"]

def predict_condition(symptom: str, additional_info=None):
    urgent_combinations = [
        ["chest pain", "left arm", "shortness"],
        ["chest pain", "jaw pain", "nausea"], 
        ["chest pain", "left hand", "breathe"],
        ["severe headache", "vision", "nausea"],
        ["difficulty breathing", "chest pain", "arm pain"]
    ]
    
    full_symptoms = f"{symptom} {additional_info or ''}".lower()
    is_urgent = any(all(keyword in full_symptoms for keyword in combo) 
                   for combo in urgent_combinations)
    
    if additional_info:
        prompt = f"""### System:
You are a medical diagnostic AI. Provide clear, simple medical condition names only.

### User:
Primary symptom: {symptom}
Additional symptoms: {additional_info}

### Assistant:
Medical condition:"""
    else:
        prompt = f"""### System:
You are a medical diagnostic AI. Provide clear, simple medical condition names only.

### User:
Symptom: {symptom}

### Assistant:
Medical condition:"""

    try:
        outputs = symptom_checker(
            prompt, max_length=60, num_return_sequences=5, do_sample=True,
            temperature=0.3, top_p=0.7, pad_token_id=tokenizer.eos_token_id
        )

        conditions = []
        for output in outputs:
            generated = output["generated_text"].replace(prompt, "").strip()
            cleaned = clean_text(generated)
            
            if cleaned and cleaned not in conditions:
                conditions.append(cleaned)
                
            if len(conditions) >= 3:
                break
        
        if not conditions:
            conditions = get_fallback_conditions(symptom, additional_info)
        
        if is_urgent and conditions:
            conditions[0] = f"🚨 URGENT: {conditions[0]} - Seek immediate medical attention"
        
        return conditions[:3]
        
    except Exception as e:
        return get_fallback_conditions(symptom, additional_info)

def format_condition_display(conditions, symptom, additional_symptoms="", severity=""):
    full_symptoms = f"{symptom} {additional_symptoms}".lower()
    
    urgent_keywords = ["chest pain", "difficulty breathing", "severe", "sudden", "crushing"]
    is_concerning = any(keyword in full_symptoms for keyword in urgent_keywords)
    
    high_severity = False
    try:
        if severity and any(char.isdigit() for char in severity):
            severity_num = int(re.search(r'\d+', severity).group())
            high_severity = severity_num >= 7
    except:
        pass
    
    formatted_reply = "🩺 **Medical Assessment:**\n\n"
    
    if is_concerning or high_severity:
        formatted_reply += "⚠️ **Important:** Your symptoms may require immediate medical attention.\n\n"
    
    formatted_reply += "**Possible conditions based on your symptoms:**\n"
    
    for i, condition in enumerate(conditions, 1):
        if "🚨 URGENT" in condition:
            formatted_reply += f"{i}. {condition}\n"
        else:
            formatted_reply += f"{i}. {condition}\n"
    
    formatted_reply += "\n📋 **Next Steps:**\n"
    if is_concerning or high_severity or any("🚨 URGENT" in cond for cond in conditions):
        formatted_reply += "• **Seek immediate medical attention** or call emergency services\n"
        formatted_reply += "• Do not delay medical evaluation\n"
        formatted_reply += "• If symptoms worsen, call 911 immediately\n"
    else:
        formatted_reply += "• Schedule an appointment with your doctor\n"
        formatted_reply += "• Monitor your symptoms closely\n"
        formatted_reply += "• Keep a symptom diary\n"
    
    formatted_reply += "\n⚠️ **Disclaimer:** This is for informational purposes only. Always consult qualified healthcare professionals for accurate medical advice."
    
    return formatted_reply

# ------------------------------
# Complete Conversation State Management
# ------------------------------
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

def is_new_symptom_request(message):
    symptom_keywords = [
        "i have", "i'm experiencing", "i feel", "my symptoms are", 
        "i'm having", "new symptom", "another symptom", "different symptom",
        "pain", "ache", "hurt", "fever", "cough", "nausea", "dizzy", "headache"
    ]
    return any(keyword in message.lower() for keyword in symptom_keywords)

# ------------------------------
# Enhanced Chat Function with Auto-Translation using deep-translator
# ------------------------------
def chat_predict_with_auto_translation(message, history):
    global conversation_state, USER_PREFERRED_LANGUAGE
    user_msg = message.strip()
    
    # Translate user input to English for processing
    english_message = translate_from_user_language(user_msg, USER_PREFERRED_LANGUAGE)
    
    # Process logic in English (keep your existing logic)
    if conversation_state["stage"] == "predict":
        restart_keywords = ["new", "another", "different", "start over", "reset"]
        
        if is_new_symptom_request(english_message) or any(keyword in english_message.lower() for keyword in restart_keywords):
            reset_conversation()
            conversation_state["stage"] = "followup"
            conversation_state["symptom"] = english_message
            conversation_state["questions_asked"] = []
            conversation_state["answers"] = []
            
            # Get translated question
            next_question = get_translated_question(english_message, [], USER_PREFERRED_LANGUAGE)
            if next_question:
                conversation_state["questions_asked"].append(next_question)
                response_en = f"✅ I understand your new symptoms. Let me ask some specific questions.\n\n❓ {next_question}"
                return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)
        else:
            response_en = "💬 Would you like to check new symptoms? Just describe them, or type 'new symptoms' to start over."
            return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)

    greetings = ["hi", "hello", "hey", "good morning", "good evening", "good afternoon"]
    if conversation_state["stage"] == "start":
        if any(g in english_message.lower() for g in greetings):
            response_en = f"👋 Hello **{session_manager.current_user}**! I'm your Smart Symptom Checker. Please describe your symptoms in detail."
            return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)
        else:
            conversation_state["stage"] = "followup"
            conversation_state["symptom"] = english_message
            conversation_state["questions_asked"] = []
            conversation_state["answers"] = []
            
            # Get translated first question
            next_question = get_translated_question(english_message, [], USER_PREFERRED_LANGUAGE)
            if next_question:
                conversation_state["questions_asked"].append(next_question)
                response_en = f"✅ I understand you're experiencing: **{user_msg}**\n\nLet me ask some targeted questions to better understand your condition.\n\n❓ {next_question}"
                return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)

    elif conversation_state["stage"] == "followup":
        # Store English translation of answer
        conversation_state["answers"].append(english_message)
        
        # Get next translated question
        next_question = get_translated_question(conversation_state["symptom"], conversation_state["answers"], USER_PREFERRED_LANGUAGE)
        
        if next_question and len(conversation_state["questions_asked"]) < 6:
            conversation_state["questions_asked"].append(next_question)
            return f"❓ {next_question}"
        else:
            conversation_state["stage"] = "predict"
            
            additional_symptoms = " ".join(conversation_state["answers"])
            
            # Extract severity
            severity_answer = ""
            for i, q in enumerate(conversation_state["questions_asked"]):
                if "scale of 1" in translate_from_user_language(q, USER_PREFERRED_LANGUAGE).lower() and i < len(conversation_state["answers"]):
                    severity_answer = conversation_state["answers"][i]
                    break
            
            # Predict conditions
            conditions = predict_condition(conversation_state["symptom"], additional_symptoms)
            conversation_state["conditions"] = conditions
            
            # Format and translate response
            reply_en = format_condition_display(
                conditions, 
                conversation_state["symptom"], 
                additional_symptoms,
                severity_answer
            )
            reply_en += "\n\n💬 **Want to check different symptoms? Just describe them!**"
            
            return translate_to_user_language(reply_en, USER_PREFERRED_LANGUAGE)

    response_en = "Something went wrong. Please try again by describing your symptoms."
    return translate_to_user_language(response_en, USER_PREFERRED_LANGUAGE)

# ------------------------------
# Complete Report Generation with Enhanced HTML
# ------------------------------
def generate_report():
    global conversation_state
    
    if not conversation_state["symptom"] and not conversation_state["session_history"]:
        return "<div style='padding: 20px; text-align: center;'><h3>No report available yet. Please complete one conversation first.</h3></div>"

    current_user = session_manager.current_user or "Anonymous"
    user_data = session_manager.users_db.get(current_user, {})
    
    report_html = f"""
    <div style="font-family: 'Inter', sans-serif; padding: 20px; background: rgba(255, 255, 255, 0.95); border-radius: 16px; box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);">
        <h2 style="color: #2563eb; text-align: center; margin-bottom: 20px;">📝 MedMind Health Report</h2>
        <div style="text-align: center; color: #6b7280; margin-bottom: 30px; padding: 15px; background: #f8fafc; border-radius: 12px;">
            <p style="margin: 5px 0;"><strong>Patient:</strong> {current_user} | <strong>Age:</strong> {user_data.get('age', 'N/A')} | <strong>Gender:</strong> {user_data.get('gender', 'N/A')}</p>
            <p style="margin: 5px 0;"><strong>Language:</strong> {user_data.get('preferred_language', 'en')} | <strong>Report Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
    """
    
    session_count = 1
    
    # Add completed sessions from history
    for session in conversation_state["session_history"]:
        urgent_session = any("🚨 URGENT" in str(cond) for cond in session['conditions'])
        border_color = "#dc2626" if urgent_session else "#2563eb"
        
        report_html += f"""
        <div style="margin-bottom: 25px; padding: 20px; background: #ffffff; border-radius: 12px; border-left: 4px solid {border_color}; box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);">
            <h3 style="color: {border_color}; margin-bottom: 15px;">Session {session_count}</h3>
            <p style="margin-bottom: 15px;"><strong>Primary Symptom:</strong> {session['symptom']}</p>
            <h4 style="color: #374151; margin-bottom: 10px;">Questions Asked & Answers:</h4>
            <ul style="list-style-type: none; padding-left: 0;">
                {''.join([f"<li style='margin-bottom: 15px; padding: 12px; background: #f9fafb; border-radius: 8px;'><strong>Q:</strong> {session['questions'][i]}<br><strong style='color: #2563eb;'>A:</strong> {session['answers'][i]}</li>" for i in range(min(len(session['questions']), len(session['answers'])))])}
            </ul>
            <h4 style="color: #374151; margin-bottom: 10px;">Predicted Conditions:</h4>
            <ol style="margin-left: 20px;">
                {''.join([f"<li style='color: #dc2626; font-weight: bold; margin-bottom: 5px;'>{cond}</li>" if "🚨 URGENT" in str(cond) else f"<li style='margin-bottom: 5px;'>{cond}</li>" for cond in session['conditions']])}
            </ol>
        </div>
        """
        session_count += 1
    
    # Add current session if it's complete
    if conversation_state["symptom"] and conversation_state["conditions"]:
        urgent_current = any("🚨 URGENT" in str(cond) for cond in conversation_state['conditions'])
        border_color = "#dc2626" if urgent_current else "#059669"
        
        report_html += f"""
        <div style="margin-bottom: 25px; padding: 20px; background: #ffffff; border-radius: 12px; border-left: 4px solid {border_color}; box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);">
            <h3 style="color: {border_color}; margin-bottom: 15px;">Current Session</h3>
            <p style="margin-bottom: 15px;"><strong>Primary Symptom:</strong> {conversation_state['symptom']}</p>
            <h4 style="color: #374151; margin-bottom: 10px;">Questions Asked & Answers:</h4>
            <ul style="list-style-type: none; padding-left: 0;">
                {''.join([f"<li style='margin-bottom: 15px; padding: 12px; background: #f9fafb; border-radius: 8px;'><strong>Q:</strong> {conversation_state['questions_asked'][i]}<br><strong style='color: #2563eb;'>A:</strong> {conversation_state['answers'][i]}</li>" for i in range(min(len(conversation_state['questions_asked']), len(conversation_state['answers'])))])}
            </ul>
            <h4 style="color: #374151; margin-bottom: 10px;">Predicted Conditions:</h4>
            <ol style="margin-left: 20px;">
                {''.join([f"<li style='color: #dc2626; font-weight: bold; margin-bottom: 5px;'>{cond}</li>" if "🚨 URGENT" in str(cond) else f"<li style='margin-bottom: 5px;'>{cond}</li>" for cond in conversation_state['conditions']])}
            </ol>
        </div>
        """
    
    report_html += """
        <div style="color: #dc2626; font-size: 14px; margin-top: 30px; padding: 20px; background: #fee2e2; border-radius: 12px; border-left: 4px solid #dc2626;">
            <h4 style="color: #dc2626; margin-bottom: 10px;">⚠️ Medical Disclaimer</h4>
            <p style="margin: 0; line-height: 1.6;">This report is generated by AI for informational purposes only and should not replace professional medical advice, diagnosis, or treatment. Always consult qualified healthcare professionals for accurate medical guidance. In case of medical emergencies, contact emergency services immediately.</p>
        </div>
        <div style="margin-top: 25px; text-align: center;">
            <button onclick="window.print()" style="background: #2563eb; color: white; padding: 12px 24px; border: none; border-radius: 12px; cursor: pointer; font-size: 1rem; font-weight: 500; box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);">
                🖨️ Print Report
            </button>
        </div>
    </div>
    """
    
    return report_html

def clear_history():
    global conversation_state
    conversation_state = {
        "stage": "start",
        "symptom": "",
        "questions_asked": [],
        "answers": [],
        "conditions": [],
        "session_history": []
    }
    return "<div style='padding: 20px; text-align: center; color: #059669;'><h3>✅ History cleared! Ready for new symptom analysis.</h3></div>"

# ------------------------------
# Complete CSS with WhatsApp Chat & Back Button Styling
# ------------------------------
modern_css = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

:root {
    --primary-color: #25d366;
    --primary-hover: #20b858;
    --secondary-color: #10b981;
    --background-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    --card-bg: rgba(255, 255, 255, 0.95);
    --text-primary: #1f2937;
    --border-radius: 16px;
}

* {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* Base body styling */
body {
    margin: 0;
    padding: 0;
    min-height: 100vh;
    background: var(--background-gradient);
}

/* Landing Page Background */
.gradio-container:has([data-testid*="landing"]) {
    background: linear-gradient(135deg, rgba(16, 185, 129, 0.9) 0%, rgba(59, 130, 246, 0.9) 100%),
                url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><defs><radialGradient id="a" cx="50%" cy="50%"><stop offset="0%" stop-color="%23ffffff" stop-opacity="0.1"/><stop offset="100%" stop-color="%23ffffff" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="200" r="150" fill="url(%23a)"/><circle cx="800" cy="300" r="120" fill="url(%23a)"/><circle cx="300" cy="700" r="180" fill="url(%23a)"/><circle cx="700" cy="800" r="100" fill="url(%23a)"/></svg>') !important;
    background-size: cover !important;
    background-attachment: fixed !important;
}

/* Authentication Page Background */
.gradio-container:has([data-testid*="auth"]) {
    background: linear-gradient(135deg, rgba(139, 69, 19, 0.8) 0%, rgba(75, 85, 99, 0.8) 100%),
                url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><defs><pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse"><path d="M 50 0 L 0 0 0 50" fill="none" stroke="%23ffffff" stroke-width="0.5" opacity="0.1"/></pattern></defs><rect width="100%" height="100%" fill="url(%23grid)"/></svg>') !important;
    background-size: cover !important;
}

/* Age Selection Page Background */
.gradio-container:has([data-testid*="age"]) {
    background: linear-gradient(135deg, rgba(168, 85, 247, 0.8) 0%, rgba(236, 72, 153, 0.8) 100%),
                url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><defs><linearGradient id="wave" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="%23ffffff" stop-opacity="0.1"/><stop offset="100%" stop-color="%23ffffff" stop-opacity="0"/></linearGradient></defs><path d="M0,300 Q250,200 500,300 T1000,300 L1000,0 L0,0 Z" fill="url(%23wave)"/><path d="M0,600 Q250,500 500,600 T1000,600 L1000,1000 L0,1000 Z" fill="url(%23wave)"/></svg>') !important;
    background-size: cover !important;
}

/* Gender Selection Page Background */
.gradio-container:has([data-testid*="gender"]) {
    background: linear-gradient(135deg, rgba(245, 101, 101, 0.8) 0%, rgba(251, 146, 60, 0.8) 100%),
                url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><defs><radialGradient id="bloom" cx="50%" cy="50%"><stop offset="0%" stop-color="%23ffffff" stop-opacity="0.2"/><stop offset="100%" stop-color="%23ffffff" stop-opacity="0"/></radialGradient></defs><ellipse cx="150" cy="150" rx="100" ry="80" fill="url(%23bloom)"/><ellipse cx="850" cy="200" rx="120" ry="90" fill="url(%23bloom)"/><ellipse cx="200" cy="800" rx="90" ry="110" fill="url(%23bloom)"/><ellipse cx="750" cy="750" rx="110" ry="85" fill="url(%23bloom)"/></svg>') !important;
    background-size: cover !important;
}

/* Language Selection Page Background */
.gradio-container:has([data-testid*="language"]) {
    background: linear-gradient(135deg, rgba(34, 197, 94, 0.8) 0%, rgba(59, 130, 246, 0.8) 100%),
                url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><defs><pattern id="dots" width="100" height="100" patternUnits="userSpaceOnUse"><circle cx="50" cy="50" r="3" fill="%23ffffff" opacity="0.1"/></pattern></defs><rect width="100%" height="100%" fill="url(%23dots)"/><path d="M0,500 Q250,400 500,500 T1000,500" stroke="%23ffffff" stroke-width="2" opacity="0.1" fill="none"/></svg>') !important;
    background-size: cover !important;
}

/* Chat Interface - Keep Original Styling */
.gradio-container:has([data-testid*="chat"]) {
    background: var(--background-gradient) !important;
}

/* Enhanced Card Styling for All Pages */
.gradio-container div[style*="background: rgba(255, 255, 255, 0.95)"] {
    background: rgba(255, 255, 255, 0.95) !important;
    backdrop-filter: blur(20px) saturate(180%) !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.15), 0 10px 20px rgba(0, 0, 0, 0.1) !important;
}

/* Glassmorphism Effect for Cards */
.gradio-container div[style*="backdrop-filter: blur(20px)"] {
    backdrop-filter: blur(25px) saturate(180%) !important;
    -webkit-backdrop-filter: blur(25px) saturate(180%) !important;
    border: 1px solid rgba(255, 255, 255, 0.25) !important;
    box-shadow: 0 25px 50px rgba(0, 0, 0, 0.15) !important;
}

.gradio-container {
    max-width: 1200px !important;
    margin: 0 auto !important;
    padding: 20px;
    background: none !important;
    min-height: 100vh !important;
}

/* WhatsApp-style Chat Interface (Unchanged) */
.chatbot {
    background: white !important;
    border-radius: 16px !important;
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12) !important;
    border: 1px solid #e5e7eb !important;
    min-height: 500px !important;
    max-height: 600px !important;
    width: 100% !important;
}

.message.user {
    background: #e3f2fd !important;
    color: #1f2937 !important;
    border: none !important;
    border-radius: 18px 18px 4px 18px !important;
    padding: 8px 12px !important;
    margin: 4px 0 !important;
    max-width: fit-content !important;
    margin-left: auto !important;
    margin-right: 12px !important;
    box-shadow: none !important;
    font-size: 14px !important;
    line-height: 1.3 !important;
    float: right !important;
    clear: both !important;
}

.message.bot {
    background: #fff8e1 !important;
    color: #1f2937 !important;
    border: none !important;
    border-radius: 18px 18px 18px 4px !important;
    padding: 8px 12px !important;
    margin: 4px 0 !important;
    max-width: 85% !important;
    margin-left: 12px !important;
    margin-right: auto !important;
    box-shadow: none !important;
    font-size: 14px !important;
    line-height: 1.4 !important;
    float: left !important;
    clear: both !important;
}

.chatbot .overflow-y-auto {
    padding: 16px 8px !important;
    background: white !important;
    overflow-x: hidden !important;
}

/* Hide action buttons */
.chatbot button[title="Refresh"], 
.chatbot button[title="Undo"], 
.chatbot button[aria-label="Refresh"], 
.chatbot button[aria-label="Undo"],
.chatbot .message ~ div:not(.message),
.chatbot button:not([type="submit"]):not(.example) {
    display: none !important;
}

.chatbot button[type="submit"] {
    background: var(--primary-color) !important;
    color: white !important;
    border: none !important;
    border-radius: 50% !important;
    width: 38px !important;
    height: 38px !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    box-shadow: none !important;
}

.chatbot button[type="submit"]:hover {
    background: var(--primary-hover) !important;
}

/* Enhanced Buttons with Glow Effects */
.btn-primary {
    background: linear-gradient(135deg, var(--primary-color), var(--primary-hover)) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 14px 28px !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
    cursor: pointer !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 15px rgba(37, 211, 102, 0.3), 0 0 20px rgba(37, 211, 102, 0.1) !important;
    min-width: 120px !important;
    position: relative !important;
    overflow: hidden !important;
}

.btn-primary:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(37, 211, 102, 0.4), 0 0 30px rgba(37, 211, 102, 0.2) !important;
}

.btn-primary:before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
    transition: left 0.5s;
}

.btn-primary:hover:before {
    left: 100%;
}

.btn-secondary {
    background: rgba(248, 250, 252, 0.9) !important;
    color: #475569 !important;
    border: 2px solid rgba(226, 232, 240, 0.8) !important;
    border-radius: 12px !important;
    padding: 12px 24px !important;
    font-size: 1rem !important;
    font-weight: 500 !important;
    cursor: pointer !important;
    transition: all 0.3s ease !important;
    backdrop-filter: blur(10px) !important;
}

.btn-secondary:hover {
    border-color: var(--primary-color) !important;
    color: var(--primary-hover) !important;
    background: rgba(240, 253, 244, 0.9) !important;
    transform: translateY(-1px) !important;
}

/* Enhanced Back Button */
.back-button {
    background: linear-gradient(135deg, rgba(107, 114, 128, 0.9), rgba(75, 85, 99, 0.9)) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 10px 20px !important;
    font-size: 0.9rem !important;
    font-weight: 500 !important;
    cursor: pointer !important;
    transition: all 0.3s ease !important;
    margin-bottom: 20px !important;
    box-shadow: 0 4px 15px rgba(107, 114, 128, 0.3) !important;
    backdrop-filter: blur(10px) !important;
}

.back-button:hover {
    background: linear-gradient(135deg, rgba(75, 85, 99, 0.9), rgba(55, 65, 81, 0.9)) !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(107, 114, 128, 0.4) !important;
}

/* Enhanced Form Elements */
.gradio-textbox, .gradio-dropdown, .gradio-number {
    border-radius: 12px !important;
    border: 2px solid rgba(229, 231, 235, 0.6) !important;
    padding: 14px 16px !important;
    font-size: 14px !important;
    transition: all 0.3s ease !important;
    background: rgba(255, 255, 255, 0.9) !important;
    color: #1f2937 !important;
    backdrop-filter: blur(10px) !important;
}

.gradio-textbox:focus, .gradio-dropdown:focus, .gradio-number:focus {
    border-color: var(--primary-color) !important;
    box-shadow: 0 0 0 3px rgba(37, 211, 102, 0.1), 0 0 20px rgba(37, 211, 102, 0.1) !important;
    outline: none !important;
    background: rgba(255, 255, 255, 0.95) !important;
}

/* Enhanced Radio Buttons */
.gradio-radio label {
    background: rgba(248, 250, 252, 0.9) !important;
    border: 2px solid rgba(226, 232, 240, 0.6) !important;
    border-radius: 12px !important;
    padding: 16px 20px !important;
    margin: 8px !important;
    cursor: pointer !important;
    transition: all 0.3s ease !important;
    display: block !important;
    font-size: 14px !important;
    color: #475569 !important;
    backdrop-filter: blur(10px) !important;
}

.gradio-radio label:hover {
    border-color: var(--primary-color) !important;
    background: rgba(240, 253, 244, 0.9) !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 12px rgba(37, 211, 102, 0.1) !important;
}

.gradio-radio input:checked + label {
    border-color: var(--primary-color) !important;
    background: rgba(220, 252, 231, 0.9) !important;
    color: #166534 !important;
    box-shadow: 0 4px 15px rgba(37, 211, 102, 0.2) !important;
}

/* Enhanced Tabs */
.gradio-tab-nav button {
    background: rgba(248, 250, 252, 0.9) !important;
    border: 2px solid rgba(226, 232, 240, 0.6) !important;
    color: #64748b !important;
    padding: 12px 24px !important;
    margin-right: 8px !important;
    border-radius: 12px !important;
    font-size: 14px !important;
    font-weight: 500 !important;
    transition: all 0.3s ease !important;
    backdrop-filter: blur(10px) !important;
}

.gradio-tab-nav button.selected {
    background: rgba(220, 252, 231, 0.9) !important;
    color: #166534 !important;
    border-color: var(--primary-color) !important;
    box-shadow: 0 4px 15px rgba(37, 211, 102, 0.2) !important;
}

/* Floating Animation for Cards */
@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-5px); }
}

.gradio-container div[style*="backdrop-filter: blur(20px)"] {
    animation: float 6s ease-in-out infinite;
}

/* Responsive Design */
@media (max-width: 768px) {
    .gradio-container {
        max-width: 100% !important;
        padding: 15px !important;
    }
    
    .chatbot {
        min-height: 450px !important;
    }
    
    .message.user {
        max-width: 60% !important;
    }
    
    .message.bot {
        max-width: 90% !important;
        font-size: 13px !important;
    }

    /* Disable animations on mobile for performance */
    .gradio-container div[style*="backdrop-filter: blur(20px)"] {
        animation: none;
    }
}

/* Scrollbar Styling */
::-webkit-scrollbar {
    width: 6px;
}

::-webkit-scrollbar-track {
    background: transparent;
}

::-webkit-scrollbar-thumb {
    background: rgba(203, 213, 225, 0.8);
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: rgba(156, 163, 175, 0.9);
}

/* Hide Footer */
footer {
    display: none !important;
}

/* Loading Animation */
@keyframes shimmer {
    0% { background-position: -200px 0; }
    100% { background-position: calc(200px + 100%) 0; }
}

.loading {
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.4), transparent);
    background-size: 200px 100%;
    animation: shimmer 1.5s infinite;
}
"""

# ------------------------------
# Complete Main Application with Multilingual Support and Navigation
# ------------------------------
def create_main_app():
    with gr.Blocks(css=modern_css, title="🏥 MedMind - Smart Symptom Checker") as demo:
        
        # Browser State for session persistence
        user_session = gr.BrowserState({
            "logged_in": False,
            "username": "",
            "current_page": "landing",
            "age": None,
            "gender": None,
            "language": "en",
            "chat_history": [],
            "conversation_state": conversation_state
        })
        
        # Landing Page
        with gr.Column(visible=True) as landing_page:
            gr.HTML("""
            <div style="background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(20px); border-radius: 16px; box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12); padding: 60px 40px; text-align: center; margin: 40px 0;">
                <h1 style="font-size: 3.5rem; font-weight: 700; color: #2563eb; margin-bottom: 20px; line-height: 1.2;">🏥 MedMind</h1>
                <p style="font-size: 1.3rem; color: #6b7280; margin-bottom: 40px; line-height: 1.6; max-width: 600px; margin-left: auto; margin-right: auto;">
                    Your intelligent health companion powered by advanced AI. 
                    Get personalized symptom analysis with targeted medical questions 
                    and professional-grade health insights.
                </p>
            </div>
            """)
            start_btn = gr.Button("🚀 Start Health Check", variant="primary", size="lg")
        
        # Authentication Page
        with gr.Column(visible=False) as auth_page:
            back_to_landing = gr.Button("← Back to Home", elem_classes="back-button")
            
            gr.HTML("""
            <div style="background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(20px); border-radius: 16px; box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12); padding: 40px; margin: 40px auto; max-width: 450px;">
                <h2 style="font-size: 2rem; font-weight: 600; color: #2563eb; margin-bottom: 30px; text-align: center;">🔐 Welcome Back</h2>
            </div>
            """)
            
            with gr.Tab("Login"):
                username_login = gr.Textbox(label="Username", placeholder="Enter your username (try: admin)")
                password_login = gr.Textbox(label="Password", type="password", placeholder="Enter your password (try: admin)")
                login_btn = gr.Button("Sign In", variant="primary")
                login_status = gr.Textbox(label="Status", interactive=False, visible=False)
            
            with gr.Tab("Register"):
                username_reg = gr.Textbox(label="Username", placeholder="Choose a username")
                email_reg = gr.Textbox(label="Email", placeholder="Enter your email")
                password_reg = gr.Textbox(label="Password", type="password", placeholder="Create a password")
                register_btn = gr.Button("Create Account", variant="primary")
                register_status = gr.Textbox(label="Status", interactive=False, visible=False)
        
        # Age Selection Page
        with gr.Column(visible=False) as age_page:
            back_to_auth = gr.Button("← Back to Login", elem_classes="back-button")
            
            gr.HTML("""
            <div style="background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(20px); border-radius: 16px; box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12); padding: 40px; margin: 40px auto; max-width: 600px;">
                <h2 style="font-size: 2rem; font-weight: 600; color: #2563eb; margin-bottom: 30px; text-align: center;">📅 What's Your Age?</h2>
                <p style="text-align: center; color: #6b7280; margin-bottom: 30px;">
                    This helps us provide more accurate health insights
                </p>
            </div>
            """)
            age_input = gr.Number(label="Age", value=25, minimum=1, maximum=120)
            age_continue = gr.Button("Continue", variant="primary")
        
        # Gender Selection Page
        with gr.Column(visible=False) as gender_page:
            back_to_age = gr.Button("← Back to Age", elem_classes="back-button")
            
            gr.HTML("""
            <div style="background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(20px); border-radius: 16px; box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12); padding: 40px; margin: 40px auto; max-width: 600px;">
                <h2 style="font-size: 2rem; font-weight: 600; color: #2563eb; margin-bottom: 30px; text-align: center;">👤 Select Your Gender</h2>
                <p style="text-align: center; color: #6b7280; margin-bottom: 30px;">
                    Some medical conditions vary by gender
                </p>
            </div>
            """)
            gender_choice = gr.Radio(
                choices=["Male", "Female", "Non-binary", "Prefer not to say"],
                label="Gender",
                value="Male"
            )
            gender_continue = gr.Button("Continue to Language Selection", variant="primary")
        
        # Language Selection Page
        with gr.Column(visible=False) as language_page:
            back_to_gender = gr.Button("← Back to Gender", elem_classes="back-button")
            
            gr.HTML("""
            <div style="background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(20px); border-radius: 16px; box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12); padding: 40px; margin: 40px auto; max-width: 600px;">
                <h2 style="font-size: 2rem; font-weight: 600; color: #2563eb; margin-bottom: 30px; text-align: center;">🌐 Choose Your Language</h2>
                <p style="text-align: center; color: #6b7280; margin-bottom: 30px;">
                    Select your preferred language for medical consultation
                </p>
            </div>
            """)
            
            language_choice = gr.Dropdown(
                choices=list(LANGUAGE_MAPPING.keys()),
                label="Preferred Language",
                value="English"
            )
            language_continue = gr.Button("Start Health Check", variant="primary")
        
        # Chat Interface Page
        with gr.Column(visible=False) as chat_page:
            back_to_language = gr.Button("← Back to Language", elem_classes="back-button")
            user_info = gr.HTML()
            
            with gr.Tab("💬 Symptom Analysis"):
                chat_interface = gr.ChatInterface(
                    fn=chat_predict_with_auto_translation,  # Use multilingual function
                    title="💬 MedMind - Multilingual Health Assistant",
                    description="🎯 **Advanced symptom analysis in your language** - I'll ask targeted questions based on your specific symptoms to provide accurate health insights.",
                    examples=[
                        "I have severe chest pain",
                        "मुझे सीने में तेज़ दर्द है",
                        "எனক्कு कடুமையான தलைவলि उল्ळत्त",
                        "আমার পেটে খুব ব্যথা হচ্ছে",
                        "મને તીવ્ર માથાનો દુખાવો છે"
                    ],
                    type="messages"
                )
            
            with gr.Tab("📄 Health Report"):
                report_output = gr.HTML()
                with gr.Row():
                    refresh_btn = gr.Button("🔄 Generate Detailed Report", variant="primary")
                    clear_btn = gr.Button("🗑️ Clear History", variant="secondary")
        
        # Navigation and Event Handler Functions (same as before but updated for language page)
        def navigate_to_auth(session_data):
            session_data["current_page"] = "auth"
            return (
                gr.update(visible=False),  # landing_page
                gr.update(visible=True),   # auth_page
                gr.update(visible=False),  # age_page
                gr.update(visible=False),  # gender_page
                gr.update(visible=False),  # language_page
                gr.update(visible=False),  # chat_page
                session_data
            )
        
        def navigate_to_age(session_data):
            session_data["current_page"] = "age"
            return (
                gr.update(visible=False),  # landing_page
                gr.update(visible=False),  # auth_page
                gr.update(visible=True),   # age_page
                gr.update(visible=False),  # gender_page
                gr.update(visible=False),  # language_page
                gr.update(visible=False),  # chat_page
                session_data
            )
        
        def navigate_to_gender(session_data):
            session_data["current_page"] = "gender"
            return (
                gr.update(visible=False),  # landing_page
                gr.update(visible=False),  # auth_page
                gr.update(visible=False),  # age_page
                gr.update(visible=True),   # gender_page
                gr.update(visible=False),  # language_page
                gr.update(visible=False),  # chat_page
                session_data
            )
        
        def navigate_to_language(session_data):
            session_data["current_page"] = "language"
            return (
                gr.update(visible=False),  # landing_page
                gr.update(visible=False),  # auth_page
                gr.update(visible=False),  # age_page
                gr.update(visible=False),  # gender_page
                gr.update(visible=True),   # language_page
                gr.update(visible=False),  # chat_page
                session_data
            )
        
        def navigate_to_chat_with_language(age, gender, language_choice, session_data):
            # Set language preference
            lang_code = session_manager.set_language(language_choice)
            session_manager.update_profile(age, gender, lang_code)
            
            session_data["current_page"] = "chat"
            session_data["age"] = age
            session_data["gender"] = gender
            session_data["language"] = lang_code
            
            # Create user info in selected language
            welcome_msg = translate_to_user_language(f"👋 Welcome, {session_manager.current_user}!", lang_code)
            age_text = translate_to_user_language("Age", lang_code)
            gender_text = translate_to_user_language("Gender", lang_code)
            lang_text = translate_to_user_language("Language", lang_code)
            
            user_info_html = f"""
            <div style="background: rgba(37, 99, 235, 0.1); padding: 15px; border-radius: 12px; margin-bottom: 20px;">
                <h3 style="margin: 0; color: #2563eb;">{welcome_msg}</h3>
                <p style="margin: 8px 0 0 0; color: #6b7280;">
                    {age_text}: {age} | {gender_text}: {gender} | {lang_text}: {language_choice}
                </p>
            </div>
            """
            
            return (
                gr.update(visible=False),  # landing_page
                gr.update(visible=False),  # auth_page
                gr.update(visible=False),  # age_page
                gr.update(visible=False),  # gender_page
                gr.update(visible=False),  # language_page
                gr.update(visible=True),   # chat_page
                user_info_html,
                session_data
            )
        
        def handle_login(username, password, session_data):
            success, message = session_manager.login_user(username, password)
            if success:
                session_data["logged_in"] = True
                session_data["username"] = username
                session_data["current_page"] = "age"
                return (
                    gr.update(value=message, visible=True),
                    gr.update(visible=False),
                    gr.update(visible=False),
                    gr.update(visible=True),
                    gr.update(visible=False),
                    gr.update(visible=False),
                    gr.update(visible=False),
                    session_data
                )
            else:
                return (
                    gr.update(value=message, visible=True),
                    gr.update(visible=False),
                    gr.update(visible=True),
                    gr.update(visible=False),
                    gr.update(visible=False),
                    gr.update(visible=False),
                    gr.update(visible=False),
                    session_data
                )
        
        def handle_register(username, email, password, session_data):
            success, message = session_manager.register_user(username, email, password)
            if success:
                session_manager.login_user(username, password)
                session_data["logged_in"] = True
                session_data["username"] = username
                session_data["current_page"] = "age"
                return (
                    gr.update(value=message, visible=True),
                    gr.update(visible=False),
                    gr.update(visible=False),
                    gr.update(visible=True),
                    gr.update(visible=False),
                    gr.update(visible=False),
                    gr.update(visible=False),
                    session_data
                )
            else:
                return (
                    gr.update(value=message, visible=True),
                    gr.update(visible=False),
                    gr.update(visible=True),
                    gr.update(visible=False),
                    gr.update(visible=False),
                    gr.update(visible=False),
                    gr.update(visible=False),
                    session_data
                )
        
        # Back button navigation functions
        def go_back_to_landing(session_data):
            session_data["current_page"] = "landing"
            return (
                gr.update(visible=True),   # landing_page
                gr.update(visible=False),  # auth_page
                gr.update(visible=False),  # age_page
                gr.update(visible=False),  # gender_page
                gr.update(visible=False),  # language_page
                gr.update(visible=False),  # chat_page
                session_data
            )
        
        def go_back_to_auth(session_data):
            session_data["current_page"] = "auth"
            return (
                gr.update(visible=False),  # landing_page
                gr.update(visible=True),   # auth_page
                gr.update(visible=False),  # age_page
                gr.update(visible=False),  # gender_page
                gr.update(visible=False),  # language_page
                gr.update(visible=False),  # chat_page
                session_data
            )
        
        def go_back_to_age(session_data):
            session_data["current_page"] = "age"
            return (
                gr.update(visible=False),  # landing_page
                gr.update(visible=False),  # auth_page
                gr.update(visible=True),   # age_page
                gr.update(visible=False),  # gender_page
                gr.update(visible=False),  # language_page
                gr.update(visible=False),  # chat_page
                session_data
            )
        
        def go_back_to_gender(session_data):
            session_data["current_page"] = "gender"
            return (
                gr.update(visible=False),  # landing_page
                gr.update(visible=False),  # auth_page
                gr.update(visible=False),  # age_page
                gr.update(visible=True),   # gender_page
                gr.update(visible=False),  # language_page
                gr.update(visible=False),  # chat_page
                session_data
            )
        
        def go_back_to_language(session_data):
            session_data["current_page"] = "language"
            return (
                gr.update(visible=False),  # landing_page
                gr.update(visible=False),  # auth_page
                gr.update(visible=False),  # age_page
                gr.update(visible=False),  # gender_page
                gr.update(visible=True),   # language_page
                gr.update(visible=False),  # chat_page
                session_data
            )
        
        # Page restoration function
        def restore_page_state(session_data):
            current_page = session_data.get("current_page", "landing")
            
            if current_page == "landing":
                return gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
            elif current_page == "auth":
                return gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
            elif current_page == "age":
                return gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
            elif current_page == "gender":
                return gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)
            elif current_page == "language":
                return gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True), gr.update(visible=False)
            elif current_page == "chat":
                return gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=True)
            else:
                return gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False)
        
        # Load page state on startup
        demo.load(
            restore_page_state,
            inputs=[user_session],
            outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page]
        )
        
        # Forward navigation event handlers
        start_btn.click(
            navigate_to_auth,
            inputs=[user_session],
            outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
        )
        
        login_btn.click(
            handle_login,
            inputs=[username_login, password_login, user_session],
            outputs=[login_status, landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
        )
        
        register_btn.click(
            handle_register,
            inputs=[username_reg, email_reg, password_reg, user_session],
            outputs=[register_status, landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
        )
        
        age_continue.click(
            navigate_to_gender,
            inputs=[user_session],
            outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
        )
        
        gender_continue.click(
            navigate_to_language,
            inputs=[user_session],
            outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
        )
        
        language_continue.click(
            navigate_to_chat_with_language,
            inputs=[age_input, gender_choice, language_choice, user_session],
            outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_info, user_session]
        )
        
        # Back button event handlers
        back_to_landing.click(
            go_back_to_landing,
            inputs=[user_session],
            outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
        )
        
        back_to_auth.click(
            go_back_to_auth,
            inputs=[user_session],
            outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
        )
        
        back_to_age.click(
            go_back_to_age,
            inputs=[user_session],
            outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
        )
        
        back_to_gender.click(
            go_back_to_gender,
            inputs=[user_session],
            outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
        )
        
        back_to_language.click(
            go_back_to_language,
            inputs=[user_session],
            outputs=[landing_page, auth_page, age_page, gender_page, language_page, chat_page, user_session]
        )
        
        # Report event handlers
        refresh_btn.click(fn=generate_report, outputs=report_output)
        clear_btn.click(fn=clear_history, outputs=report_output)
    
    return demo

# ------------------------------
# Launch Application
# ------------------------------
if __name__ == "__main__":
    app = create_main_app()
    app.launch(server_name="127.0.0.1", server_port=6397, show_error=True)

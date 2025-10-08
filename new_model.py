import os
import re
import certifi
os.environ["SSL_CERT_FILE"] = certifi.where()

import gradio as gr
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer, pipeline

# ---------------------------
# Load FLAN-T5 Model
# ---------------------------
print("🔹 Loading model... Please wait (only first time)")
model_name = "google/flan-t5-base"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
generator = pipeline("text2text-generation", model=model, tokenizer=tokenizer)

# ---------------------------
# Follow-up Questions
# ---------------------------
FOLLOW_UP_QUESTIONS = [
    "⏳ How long have you been feeling this way?",
    "📈 On a scale of 1–10, how severe are your symptoms?",
    "⚡ Does anything make your symptoms better or worse?",
    "➕ Are there any other symptoms you’re noticing?",
]

# ---------------------------
# Helper Functions
# ---------------------------
def clean_output(text):
    """Simplify and clean model output to extract conditions."""
    text = re.sub(r'[\n\*\#\:\-]+', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    text = text.split(".")[0]
    return text.capitalize()

def predict_condition(symptom, details=""):
    """Use FLAN-T5 to infer possible medical conditions."""
    prompt = f"""
    A patient reports the following symptoms: {symptom}.
    Additional details: {details}.
    Suggest 3 possible medical conditions that might match these symptoms.
    Provide short, clear, medically relevant names.
    """
    outputs = generator(prompt, max_new_tokens=64, num_return_sequences=1, temperature=0.7)
    response = clean_output(outputs[0]["generated_text"])
    return response

# ---------------------------
# Chat Logic
# ---------------------------
conversation_state = {
    "stage": "start",
    "symptom": "",
    "answers": [],
    "q_index": 0
}

def chat_with_model(message, history):
    """Main chat logic with follow-up handling."""
    global conversation_state
    msg = message.strip().lower()

    # Start over
    if msg in ["reset", "restart", "new symptom"]:
        conversation_state.update({"stage": "start", "symptom": "", "answers": [], "q_index": 0})
        return "🔁 Let's start over. Please describe your symptoms."

    # Stage 1: Greeting or initial symptom
    if conversation_state["stage"] == "start":
        conversation_state["symptom"] = message
        conversation_state["stage"] = "followup"
        conversation_state["q_index"] = 0
        return f"✅ Got it. Let's go step by step.\n\n❓ {FOLLOW_UP_QUESTIONS[0]}"

    # Stage 2: Ask follow-up questions
    elif conversation_state["stage"] == "followup":
        conversation_state["answers"].append(message)
        conversation_state["q_index"] += 1
        if conversation_state["q_index"] < len(FOLLOW_UP_QUESTIONS):
            return f"❓ {FOLLOW_UP_QUESTIONS[conversation_state['q_index']]}"
        else:
            conversation_state["stage"] = "predict"
            details = ", ".join(conversation_state["answers"])
            result = predict_condition(conversation_state["symptom"], details)
            conversation_state.update({"answers": [], "q_index": 0, "stage": "start"})
            return f"🩺 **Possible conditions based on your symptoms:**\n\n👉 {result}\n\n💬 You can type 'new symptom' to start again."

    return "💬 Please describe your symptoms to begin."

# ---------------------------
# Gradio UI Styling
# ---------------------------
custom_css = """
body {
  background: linear-gradient(135deg, #e0f7fa, #f1f8e9);
  font-family: 'Segoe UI', sans-serif;
}
.gradio-container {
  max-width: 850px !important;
  margin: auto !important;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.1);
}
.chatbot {
  background: #ffffff;
  min-height: 600px !important;
  border-radius: 16px;
}
.message.user {
  background: #c8e6c9 !important;
  border-radius: 12px;
  padding: 10px 14px;
}
.message.bot {
  background: #fff9c4 !important;
  border-radius: 12px;
  padding: 10px 14px;
}
"""

# ---------------------------
# Gradio App Interface
# ---------------------------
with gr.Blocks(css=custom_css, title="🩺 Symptom Checker (FLAN-T5)") as demo:
    gr.Markdown("<h2 style='text-align:center;'>🩺 Conversational Symptom Checker</h2><p style='text-align:center;'>Powered by Google FLAN-T5 (free & open-source)</p>")
    chatbot = gr.ChatInterface(
        fn=chat_with_model,
        title="💬 Symptom Chat",
        description="Chat with the AI to get possible conditions based on your symptoms.",
        type="messages"
    )

# ---------------------------
# Launch App
# ---------------------------
if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=6997)

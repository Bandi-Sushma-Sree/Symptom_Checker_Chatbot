import gradio as gr
from deep_translator import GoogleTranslator

# -------------------------
# Model Prediction Logic (Replace with your own)
# -------------------------
def chat_predict(message, history, lang):
    # 1. Translate user input into English if needed
    if lang != "en":
        try:
            message_en = GoogleTranslator(source=lang, target="en").translate(message)
        except Exception:
            message_en = message  # fallback
    else:
        message_en = message

    # 2. Your model logic (replace with real model inference)
    response_en = f"Based on your symptom: {message_en}, possible condition might be Flu or Common Cold."

    # 3. Translate back to selected language
    if lang != "en":
        try:
            response_out = GoogleTranslator(source="en", target=lang).translate(response_en)
        except Exception:
            response_out = response_en  # fallback
    else:
        response_out = response_en

    return response_out


# -------------------------
# Page Transition Functions
# -------------------------
def show_chatbot(lang_choice):
    """Show chatbot page, hide landing page, store selected language."""
    return gr.update(visible=False), gr.update(visible=True), lang_choice

def back_to_home():
    """Return to landing page."""
    return gr.update(visible=True), gr.update(visible=False)


# -------------------------
# Gradio App
# -------------------------
with gr.Blocks(css="body {background: linear-gradient(135deg, #dbeafe, #f0f9ff);} ") as app:
    # -------- Landing Page --------
    with gr.Group(visible=True) as landing_page:
        gr.HTML("""
        <div style="text-align:center; padding:60px;">
            <h1 style="font-size:42px; color:#1e3a8a;">💬 Symptom Checker</h1>
            <p style="font-size:20px; color:#334155; max-width:600px; margin:auto;">
                Choose your preferred language and click Get Started to begin.
            </p>
        </div>
        """)
        lang_dropdown = gr.Dropdown(
            choices=[("English","en"), ("Hindi","hi"), ("Telugu","te"), ("Spanish","es")],
            value="en",
            label="🌍 Select Language"
        )
        start_btn = gr.Button("🚀 Get Started")

    # -------- Chatbot Page --------
    with gr.Group(visible=False) as chatbot_page:
        chatbot = gr.ChatInterface(
            fn=lambda msg, hist, lang: chat_predict(msg, hist, lang),
            additional_inputs=[gr.State()],
            title="💬 Symptom Checker Chatbot",
            description="Describe your symptoms in your chosen language.",
            type="messages"
        )
        back_btn = gr.Button("⬅️ Back to Home")

    # -------- Button Logic --------
    start_btn.click(show_chatbot, [lang_dropdown], [landing_page, chatbot_page, chatbot.additional_inputs[0]])
    back_btn.click(back_to_home, [], [landing_page, chatbot_page])


# -------------------------
# Launch App
# -------------------------
if __name__ == "__main__":
    app.launch()

from fastapi import FastAPI
from pydantic import BaseModel
from langdetect import detect
from deep_translator import GoogleTranslator
from faq import get_faq_answer

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    user_msg = req.message

    # Detect language
    try:
        lang = detect(user_msg)
    except:
        lang = "en"

    translated_msg = user_msg

    # Marathi → English
    if lang == "mr":
        translated_msg = GoogleTranslator(source="mr", target="en").translate(user_msg)

    # Get response
    reply_en = get_faq_answer(translated_msg)

    # English → Marathi
    final_reply = reply_en
    if lang == "mr":
        final_reply = GoogleTranslator(source="en", target="mr").translate(reply_en)

    return {
        "language": lang,
        "reply": final_reply
    }



# commands
# uvicorn main:app --reload
# pip install fastapi uvicorn langdetect deep-translator
# venv\Scripts\activate
# python -m venv venv

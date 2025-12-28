FAQ = {
    "rent tool": "You can rent farming tools by selecting your area and date.",
    "book labor": "You can book laborers based on location and availability.",
    "price": "Tool prices depend on type and duration.",
    "login": "Use your registered mobile number to login.",
}

def get_faq_answer(message: str):
    msg = message.lower()
    for key in FAQ:
        if key in msg:
            return FAQ[key]
    return "Sorry, I could not understand. Please contact support."
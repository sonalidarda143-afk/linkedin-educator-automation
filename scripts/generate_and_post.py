python
import os
import requests
import google.generativeai as genai

# 1. Configure Gemini API
genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-1.5-flash")

# 2. System Prompt for K-12 Educator & Leader
SYSTEM_PROMPT = """
You are an expert personal branding strategist and content writer for a K-12 School Leader.
Create 1 post on one of these core pillars:
1. Teacher Growth & Mentorship
2. Educator & Student Emotional Wellbeing
3. Book Insights (pedagogy or leadership)
4. CBSE Initiatives (NEP 2020, SAFAL, NCF, holistic progress cards)

Follow this structure:
- HOOK (Line 1): Max 12 words, pattern interrupt or relatable struggle.
- CONTEXT & PROBLEM: 2-3 short sentences from school life.
- ACTIONABLE SOLUTION: 3-4 clear bullet points.
- CLOSING QUESTION: Ask one easy opinion question.
- HASHTAGS: 3-4 hashtags (e.g. #SchoolLeadership #TeacherGrowth #CBSE).

Tone: Empathetic, first-person ("In my years leading schools..."), reading time 20 seconds.
"""

def generate_content():
    response = model.generate_content(SYSTEM_PROMPT)
    return response.text

def send_telegram_approval(post_text):
    bot_token = os.environ["TELEGRAM_BOT_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]
    message = f"📌 *DAILY LINKEDIN DRAFT PREVIEW*\n\n{post_text}"
    
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {"chat_id": chat_id, "text": message, "parse_mode": "Markdown"}
    requests.post(url, json=payload)

if __name__ == "__main__":
    draft = generate_content()
    send_telegram_approval(draft)
    print("Draft successfully generated and sent to Telegram!")

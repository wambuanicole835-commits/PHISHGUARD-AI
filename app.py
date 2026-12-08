import os
import re
from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI

app = Flask(__name__)
CORS(app) 

def analyze_heuristics(content):
    flags = []
    if re.search(r"\b(send|share|confirm|provide)\b.{0,30}\b(password|otp|pin|card|bank)\b", content.lower()):
        flags.append("Requests sensitive personal or financial information")
    if re.search(r"\b(urgent|immediately|suspend|limited|24 hours)\b", content.lower()):
        flags.append("Uses urgent or threatening language")
    if re.search(r"http[s]?://(?!www\.)[a-zA-Z0-9.-]+", content.lower()):
        flags.append("Contains an external link")
    return flags

def get_ai_assessment(content, red_flags):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key.startswith("sk-your-"):
        if red_flags:
            return "OpenAI is not configured. Heuristic checks found possible warning signs, so verify the sender independently."
        return "OpenAI is not configured. No strong red flags were found by the heuristic checks, but always verify the sender."

    try:
        client = OpenAI(api_key=api_key)
        prompt = (
            "You are a cybersecurity assistant. Analyze the following message for phishing indicators. "
            "Do not claim certainty from one indicator alone. Be concise.\n\n"
            f"Heuristic red flags: {', '.join(red_flags) if red_flags else 'None'}\n\n"
            f"Message:\n{content}"
        )
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful cybersecurity assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"AI assessment failed: {str(e)}"

@app.route('/analyze', methods=['POST'])
def analyze():
    # force=True ensures it reads the JSON even if headers are weird
    data = request.get_json(force=True) 
    
    # This will print in your terminal so we can see what is arriving!
    print("--- NEW REQUEST RECEIVED ---")
    print("Data:", data)
    
    if not data:
        return jsonify({"error": "No JSON data received"}), 400
        
    user_text = data.get('text')
    
    if not user_text:
        return jsonify({"error": "Could not find the key 'text' in the data"}), 400

    red_flags = analyze_heuristics(user_text)

    if len(red_flags) >= 3:
        risk_level = "High"
    elif red_flags:
        risk_level = "Medium"
    else:
        risk_level = "Safe"

    explanation = get_ai_assessment(user_text, red_flags)

    return jsonify({
        "risk_level": risk_level,
        "red_flags": red_flags,
        "explanation": explanation
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
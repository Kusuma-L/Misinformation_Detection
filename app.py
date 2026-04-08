from flask import Flask, request, jsonify
from flask_cors import CORS
import re

app = Flask(__name__)
CORS(app)

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    text = data.get("text", "")
    lower = text.lower()

    panic = 0
    reasons = []

    # 🔴 1. ALL CAPS
    if text.isupper() and len(text) > 10:
        panic += 20
        reasons.append("Uses ALL CAPS (high emotion)")

    # 🔴 2. Exclamation marks
    exclamations = text.count("!")
    if exclamations > 2:
        panic += 15
        reasons.append("Too many exclamation marks")

    # 🔴 3. Urgency
    if re.search(r'urgent|immediately|hurry|right now', lower):
        panic += 20
        reasons.append("Urgent tone detected")

    # 🔴 4. Fear words
    if re.search(r'attack|virus|danger|death|threat|explosion', lower):
        panic += 25
        reasons.append("Fear-inducing words")

    # 🔴 5. Forwarding pressure
    if re.search(r'forward|share|send to everyone|circulate', lower):
        panic += 15
        reasons.append("Encourages forwarding")

    # 🔴 6. Emotional appeal
    if re.search(r'help|save|please|donate', lower):
        panic += 10
        reasons.append("Emotional manipulation")

    # 🔴 7. Scam signals
    if re.search(r'win|prize|₹|rs|money|offer|click', lower):
        panic += 20
        reasons.append("Possible scam")

    # 🎯 LIMIT PANIC
    panic = min(panic, 100)

    # 🔥 LINKED CREDIBILITY (IMPORTANT FIX)
    credibility = 100 - panic

    # 🧠 EXTRA REDUCTION
    if "forward" in lower:
        credibility -= 10
    if "money" in lower or "win" in lower:
        credibility -= 10
    if "not shown in media" in lower:
        credibility -= 10

    credibility = max(credibility, 0)

    # 🌍 Language Detection
    language = "English"
    if re.search(r'[\u0900-\u097F]', text):
        language = "Hindi"
    elif re.search(r'[\u0C80-\u0CFF]', text):
        language = "Kannada"

    # 🎭 Emotion
    emotion = "Neutral"
    if panic > 60:
        emotion = "Fear 😨"
    elif "hate" in lower:
        emotion = "Anger 😡"
    elif "help" in lower:
        emotion = "Sympathy 😢"

    # 🧠 Explanation
    explanation = (
        "This message may be misleading because: " + ". ".join(reasons)
        if reasons else "No strong signs of manipulation."
    )

    # 🚦 Status
    if credibility < 40:
        status = "Fake ❌"
    elif credibility < 70:
        status = "Suspicious ⚠️"
    else:
        status = "Unverified ⚠️"

    return jsonify({
        "panic": panic,
        "credibility": credibility,
        "emotion": emotion,
        "explanation": explanation,
        "status": status,
        "language": language
    })

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, request, jsonify
import re

app = Flask(__name__)

# Fake keywords list
fake_keywords = [
    "free",
    "win",
    "offer",
    "cheap",
    "discount",
    "fake",
    "bonus",
    "prize",
    "cashback"
]

# Function to check fake website
def detect_fake_website(url):

    score = 0

    # Check HTTPS
    if not url.startswith("https://"):
        score += 2

    # Check IP address in URL
    ip_pattern = r"(http[s]?://)?(\d{1,3}\.){3}\d{1,3}"
    if re.search(ip_pattern, url):
        score += 2

    # Check suspicious keywords
    for word in fake_keywords:
        if word in url.lower():
            score += 1

    # Check long URL
    if len(url) > 50:
        score += 1

    # Final prediction
    if score >= 3:
        return "Fake Website"
    else:
        return "Safe Website"


# API Route
@app.route('/check', methods=['POST'])
def check_website():

    data = request.get_json()

    url = data.get("url")

    if not url:
        return jsonify({
            "error": "Please enter a website URL"
        })

    result = detect_fake_website(url)

    return jsonify({
        "website": url,
        "prediction": result
    })


# Home Route
@app.route('/')
def home():
    return "Fake Shopping Website Detection Backend Running..."


# Run Server
if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, render_template, request, jsonify
import re
from urllib.parse import urlparse

app = Flask(__name__)

def analyze_url(url):
    score = 0
    reasons = []

    parsed = urlparse(url)
    domain = parsed.netloc

    # 1. No HTTPS
    if not url.startswith("https://"):
        score += 2
        reasons.append("Not using HTTPS")

    # 2. IP address instead of domain
    if re.match(r'\d+\.\d+\.\d+\.\d+', domain):
        score += 3
        reasons.append("Uses IP address instead of domain")

    # 3. Suspicious keywords
    keywords = ["login", "verify", "secure", "bank", "update"]
    if any(word in url.lower() for word in keywords):
        score += 2
        reasons.append("Contains suspicious keywords")

    # 4. Too many dots
    if domain.count('.') > 3:
        score += 1
        reasons.append("Too many subdomains")

    # 5. Long URL
    if len(url) > 75:
        score += 1
        reasons.append("URL is unusually long")

    # Final decision
    if score <= 2:
        verdict = "Safe"
    elif score <= 5:
        verdict = "Suspicious"
    else:
        verdict = "Phishing"

    return verdict, reasons, score

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    data = request.json
    url = data['url']

    verdict, reasons, score = analyze_url(url)

    return jsonify({
        "verdict": verdict,
        "reasons": reasons,
        "score": score
    })

if __name__ == '__main__':
    app.run(debug=True)
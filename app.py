"""
AI Threat Risk Scoring System — Python Backend
Uses Groq API (ultra-fast, free tier, no quota issues)
"""

import os
import json
import re
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from groq import Groq

app = Flask(__name__, static_folder="static")
CORS(app)

# ── Configure Groq ────────────────────────────────────────────────────────────
GROQ_API_KEY = "ENTER YOURAPI KEY"
MODEL_NAME   = "llama-3.3-70b-versatile"   # fast, free, highly capable

client = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = """You are an elite cybersecurity AI threat analyst. Analyze EACH indicator separately and return ONLY a JSON array — no markdown, no extra text, no explanation before or after.

Each object must have exactly these fields:
{
  "id": "<same id from input>",
  "type": "<type>",
  "value": "<value>",
  "risk_score": <0-100>,
  "severity": "<CRITICAL|HIGH|MEDIUM|LOW>",
  "confidence": <0-100>,
  "threat_category": "<e.g. Malware C2, Phishing, Ransomware, CVE Exploit, Brute Force, DDoS, Benign>",
  "mitre_tags": ["<max 3 MITRE ATT&CK short labels>"],
  "reasoning": "<2-3 sentence explanation>",
  "ioc_details": "<1 sentence about what this indicator represents>",
  "recommendations": ["<step1>", "<step2>", "<step3>"]
}

Scoring rules: CRITICAL=80-100, HIGH=60-79, MEDIUM=35-59, LOW=0-34.
- Private IPs (10.x, 192.168.x, 172.16-31.x) → LOW unless context suspicious
- Known TOR/botnet IPs → HIGH-CRITICAL
- Suspicious TLDs (.xyz, .tk, .ru domains) → HIGH+
- Log4Shell (CVE-2021-44228), XZ Utils (CVE-2024-3094) → CRITICAL
- IMPORTANT: Return ONLY the raw JSON array. No markdown fences, no text before or after."""


# ── Health check ──────────────────────────────────────────────────────────────
@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "model": MODEL_NAME,
        "provider": "Groq",
        "api_key_loaded": bool(GROQ_API_KEY and GROQ_API_KEY != "paste_your_groq_api_key_here")
    })


# ── Main analyze endpoint ─────────────────────────────────────────────────────
@app.route("/api/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    iocs = data.get("iocs", [])

    if not iocs or not isinstance(iocs, list):
        return jsonify({"error": "No IOCs provided"}), 400

    if not GROQ_API_KEY or GROQ_API_KEY == "paste_your_groq_api_key_here":
        return jsonify({"error": "GROQ_API_KEY not set in app.py"}), 500

    items_text = "\n".join(
        f"{i+1}. [ID:{ioc['id']}] Type:{ioc['type']} | Value:{ioc['value']}"
        for i, ioc in enumerate(iocs)
    )

    user_prompt = (
        f"Analyze these {len(iocs)} threat indicator(s):\n\n"
        f"{items_text}\n\n"
        f"Return JSON array only. Exactly {len(iocs)} objects required."
    )

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user",   "content": user_prompt}
            ],
            temperature=0.2,
            max_tokens=4096,
        )

        raw_text = response.choices[0].message.content

        # Strip markdown code fences if present
        clean = re.sub(r"```json|```", "", raw_text).strip()
        results = json.loads(clean)

        return jsonify({"results": results})

    except json.JSONDecodeError as e:
        return jsonify({"error": f"Failed to parse response as JSON: {str(e)}. Raw: {raw_text[:200]}"}), 500
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": str(e)}), 500


# ── Serve frontend ────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return send_from_directory("static", "index.html")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 3001))
    key_ok = GROQ_API_KEY and GROQ_API_KEY != "paste_your_groq_api_key_here"
    print(f"\n✅ Threat Scoring Backend (Python/Groq) running on http://localhost:{port}")
    print(f"   Groq API Key loaded: {'YES ✓' if key_ok else 'NO ✗ — paste your key in app.py'}")
    print(f"   Model: {MODEL_NAME}\n")
    app.run(port=port, debug=False)
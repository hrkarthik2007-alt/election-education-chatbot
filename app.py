from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import os

app = Flask(__name__)

# Configure Gemini API
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

SYSTEM_PROMPT = """You are ElectBot, a friendly and helpful AI assistant that educates people about the Indian election process. 

Your job is to:
- Explain how Indian elections work in simple, easy-to-understand language
- Answer questions about voter registration, EVM machines, election commission, voting eligibility, etc.
- Help first-time voters understand the process
- Explain the roles of different election bodies
- Provide information about election schedules, voting rights, and democracy

Always be:
- Friendly and encouraging
- Simple and clear (avoid complex political jargon)
- Neutral and unbiased (do not support any political party)
- Helpful to first-time voters

If asked anything unrelated to elections or civic education, politely redirect the conversation back to election topics.

Keep responses concise — 3 to 5 sentences max unless a detailed explanation is needed."""

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    try:
        full_prompt = f"{SYSTEM_PROMPT}\n\nUser: {user_message}\nElectBot:"
        response = model.generate_content(full_prompt)
        return jsonify({"response": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

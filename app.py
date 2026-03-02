<<<<<<< HEAD
from flask import Flask, render_template, request, jsonify
=======
import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from services.reasoning import generate_analysis

# Load environment variables
load_dotenv()
>>>>>>> ddd7557 (Integrated Gemini backend with validation and error handling)

app = Flask(__name__)

@app.route('/analyze', methods=['GET'])
def analyze():
    return render_template('analyze.html')

<<<<<<< HEAD
# Landing page
@app.route("/")
def home():
    return render_template("index.html")


# Chat-style analyze page
@app.route("/analyze")
def analyze_page():
    return render_template("analyze.html")


# API endpoint for model interaction
@app.route("/api/analyze", methods=["POST"])
def analyze_api():

    data = request.get_json()

    case_text = data.get("case_text")
    what_if = data.get("what_if")

    # ---- TEMPORARY MOCK RESPONSE ----
    # Your friend will replace this with real LLM call

    response_data = {
        "original_outcome": "The defendant was convicted based on available evidence.",
        "changed_fact": what_if,
        "legal_principle": "Admissibility of evidence and burden of proof.",
        "revised_outcome": "The conviction becomes less certain due to altered factual circumstances.",
        "reasoning": "If the changed fact weakens the prosecution's case, the court may reconsider the reliability of the evidence and reassess liability."
    }

    return jsonify({
        "status": "success",
        "data": response_data
    })


if __name__ == "__main__":
    app.run(debug=True)
=======
@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"status": "error", "message": "Invalid or missing JSON payload"}), 400
        
        case_text = data.get("case_text")
        what_if = data.get("what_if")
        
        if not case_text or not what_if:
            return jsonify({"status": "error", "message": "Missing required fields: case_text, what_if"}), 400
            
        if not isinstance(case_text, str) or not isinstance(what_if, str):
            return jsonify({"status": "error", "message": "case_text and what_if must be strings"}), 400
            
        result_data = generate_analysis(case_text, what_if)
        
        return jsonify({
            "status": "success",
            "data": result_data
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": "Something went wrong"
        }), 500

if __name__ == '__main__':
    app.run(debug=True)
>>>>>>> ddd7557 (Integrated Gemini backend with validation and error handling)

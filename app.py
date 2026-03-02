from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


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
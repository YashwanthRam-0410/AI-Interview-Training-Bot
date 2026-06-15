from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import os
from dotenv import load_dotenv


app = Flask(__name__)

load_dotenv()
api_key = os.getenv("GCP_API_KEY")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate_question", methods=["POST"])
def generate_question():

    role = request.json["role"]
    difficulty = request.json["difficulty"]

    prompt = f"""
    Act as a professional interviewer.

    Generate ONE interview question for:

    Job Role: {role}
    Difficulty: {difficulty}

    Only provide the question.
    """

    response = model.generate_content(prompt)

    return jsonify({
        "question": response.text
    })


@app.route("/analyze_answer", methods=["POST"])
def analyze_answer():

    role = request.json["role"]
    question = request.json["question"]
    answer = request.json["answer"]

    prompt = f"""
    You are an expert HR interviewer.

    Interview Role: {role}

    Question:
    {question}

    Candidate Answer:
    {answer}

    Analyze the answer and provide:

    1. Score out of 10
    2. Strengths
    3. Weaknesses
    4. Suggested Better Answer
    5. Final Feedback

    Format nicely.
    """

    response = model.generate_content(prompt)

    return jsonify({
        "feedback": response.text
    })


if __name__ == "__main__":
    app.run(debug=True)
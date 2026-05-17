from fastapi import FastAPI
from pydantic import BaseModel
import json
from openai import OpenAI
from dotenv import load_dotenv
import os
app = FastAPI()

# Load assessments
with open("assessments.json", "r") as f:
    assessments = json.load(f)

# Request model
class ChatRequest(BaseModel):
    message: str

# Health API
@app.get("/health")
def health():
    return {"status": "healthy"}

# Chat API
@app.post("/chat")
def chat(req: ChatRequest):

    query = req.message.lower()

    # Clarifying question
    if "developer" in query and "senior" not in query and "junior" not in query:
        return {
            "answer": "Are you hiring for junior or senior developers?"
        }

    results = []

    # Search matching assessments
    for assessment in assessments:

        for skill in assessment["skills"]:

            if skill.lower() in query:
                results.append(assessment)
                break

    # No results
    if len(results) == 0:
        return {
            "answer": "No matching assessments found. Please provide more details."
        }

@app.post("/chat")
def chat(req: ChatRequest):

    query = req.message.lower()

    # Clarifying question
    if "developer" in query and "senior" not in query and "junior" not in query:
        return {
            "answer": "Are you hiring for junior or senior developers?"
        }

    results = []

    # Search matching assessments
    for assessment in assessments:

        for skill in assessment["skills"]:

            if skill.lower() in query:
                results.append(assessment)
                break

    # No results
    if len(results) == 0:
        return {
            "answer": "No matching assessments found. Please provide more details."
        }

    # AI Prompt
    prompt = f"""
    User Query: {req.message}

    Recommended Assessments:
    {results}

    Explain why these assessments are suitable.
    """

    # OpenAI API Call
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are an SHL assessment recommendation assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response.choices[0].message.content

    return {
        "answer": answer,
        "recommendations": results
    }
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

from fastapi import FastAPI
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

@app.get("/")
def home():
    return {"message": "Hello, I am alive"}

@app.post("/analyze")
def analyze_jd(jd: str):
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=f"Analyze this job description and extract: role, required skills, experience level. Job Description: {jd}"
    )
    return {"analysis": response.text}
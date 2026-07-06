from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def analyze_resume(resume_text):
    prompt = f"""
You are an ATS Resume Expert.

Return your response in EXACTLY this format.

# Resume Summary
...

# ATS Score
...

# Technical Skills
- ...

# Soft Skills
- ...

# Strengths
- ...

# Weaknesses
- ...

# Missing Skills
- ...

# Suggestions
- ...

Resume:

{resume_text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    return response.text
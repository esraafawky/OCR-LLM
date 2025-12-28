from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
load_dotenv()
my_api_key = os.getenv("GEMINI_API_KEY")  
client = genai.Client(api_key=my_api_key) 
def summarize_and_extract(text):
    """
    Send text to Gemini LLM using google-genai and return Markdown summary + key points
    """
    prompt_text = (
        "You are a professional document analyst."
        "Summarize the following document concisely."
        "Format the summary clearly using bullet points."
        "Extract the most important keywords or key information."
        "Present the summary and key points in a structured format."
        f"\n\nDocument:\n{text}"
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",  
        contents=[types.Part(prompt_text)]
    )
    return response.text


def save_markdown(output_text, output_file="summary.md"):
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(output_text)
    print(f"Markdown file saved: {output_file}")

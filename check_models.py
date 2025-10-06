import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load your environment variables and configure the API key
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

print("--- Available Models ---")

# List all models and check which ones support the 'generateContent' method
for model in genai.list_models():
  if 'generateContent' in model.supported_generation_methods:
    print(model.name)

print("----------------------")
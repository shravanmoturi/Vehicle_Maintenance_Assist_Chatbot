from dotenv import load_dotenv
import os

# Load the .env file
load_dotenv(dotenv_path="API_key.env")

# Check if the variable is loaded
api_key = os.getenv("HUGGINGFACE_API_KEY")
print("Hugging Face API Key:", api_key)

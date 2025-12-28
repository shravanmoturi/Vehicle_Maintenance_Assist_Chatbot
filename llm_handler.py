import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

# Loading environment variables
load_dotenv("API_key.env")
hf_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

#Initializing Hugging Face Inference Client
client = InferenceClient(api_key=hf_token)

def get_llm_response(user_input, context=""):
    prompt = f"Vehicle Maintenance Chatbot Context:\n{context}\n\nUser: {user_input}\nAssistant:"

    try:
        response = client.chat.completions.create(
            model="meta-llama/Llama-3.1-8B-Instruct",
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message["content"]

    except Exception as e:
        return f"⚠️ Error: {str(e)}"

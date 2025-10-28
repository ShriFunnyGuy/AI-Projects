import os
from dotenv import load_dotenv
from openai import AzureOpenAI

# Load environment variables from .env file
load_dotenv()

def get_azure_config():
    """Get Azure configuration with fallback options"""
    # Priority: 1. Environment variables, 2. .env file, 3. Keyring
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    
    if not api_key or not endpoint:
        raise ValueError("Azure OpenAI credentials not found. Please check your .env file.")
    
    return {"api_key": api_key, "endpoint": endpoint}

# Get configuration securely
try:
    config = get_azure_config()
    
    # Azure configuration using environment variables
    client = AzureOpenAI(
        azure_endpoint=config["endpoint"],
        api_key=config["api_key"],
        api_version="2025-04-01-preview"
    )
except ValueError as e:
    print(f"Configuration Error: {e}")
    exit(1)   
print("Welcome to the Azure OpenAI Chatbot!")
while True:
    user_input = input("You: ")
    if user_input.lower() in ['exit', 'quit']:
        print("Exiting the chatbot. Goodbye!")
        break

    try:
        response = client.chat.completions.create(
            model="gpt-5-mini",  # Make sure this matches your deployment name
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": user_input}
            ],
            max_completion_tokens =500,
        )

        print("Bot:", response.choices[0].message.content)
    except Exception as e:
        print(f"Error: {e}")


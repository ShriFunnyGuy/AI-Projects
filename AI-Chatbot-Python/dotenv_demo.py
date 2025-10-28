"""
Demo: Understanding python-dotenv vs environment variables
"""
import os

print("=== BEFORE load_dotenv() ===")
print(f"AZURE_OPENAI_API_KEY: {os.getenv('AZURE_OPENAI_API_KEY')}")
print(f"AZURE_OPENAI_ENDPOINT: {os.getenv('AZURE_OPENAI_ENDPOINT')}")

# Now load the .env file
from dotenv import load_dotenv
load_dotenv()

print("\n=== AFTER load_dotenv() ===")
print(f"AZURE_OPENAI_API_KEY: {os.getenv('AZURE_OPENAI_API_KEY')}")
print(f"AZURE_OPENAI_ENDPOINT: {os.getenv('AZURE_OPENAI_ENDPOINT')}")

print("\n=== What load_dotenv() actually does ===")
print("1. Reads your .env file")
print("2. Parses key=value pairs")
print("3. Adds them to os.environ dictionary")
print("4. Now os.getenv() can find them")
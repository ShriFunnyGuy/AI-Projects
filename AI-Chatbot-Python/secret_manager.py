"""
Secret Management Example - Similar to .NET User Secrets
This demonstrates different ways to manage secrets in Python
"""
import os
import keyring
from dotenv import load_dotenv

class SecretManager:
    """Python equivalent to .NET's Secret Manager"""
    
    @staticmethod
    def set_secret(service_name: str, key: str, value: str):
        """Store secret in system keyring (like .NET User Secrets)"""
        keyring.set_password(service_name, key, value)
        print(f"Secret '{key}' stored securely for service '{service_name}'")
    
    @staticmethod
    def get_secret(service_name: str, key: str) -> str:
        """Retrieve secret from system keyring"""
        return keyring.get_password(service_name, key)
    
    @staticmethod
    def delete_secret(service_name: str, key: str):
        """Delete secret from system keyring"""
        keyring.delete_password(service_name, key)
        print(f"Secret '{key}' deleted for service '{service_name}'")

def setup_secrets():
    """Setup secrets in keyring (run this once)"""
    service_name = "azure-chatbot"
    
    # Store secrets (equivalent to dotnet user-secrets set)
    SecretManager.set_secret(
        service_name, 
        "AZURE_OPENAI_API_KEY", 
        "your-api-key-here"
    )
    SecretManager.set_secret(
        service_name, 
        "AZURE_OPENAI_ENDPOINT", 
        "https://your-resource.openai.azure.com/"
    )

def get_azure_config():
    """Get Azure configuration from multiple sources (priority order)"""
    service_name = "azure-chatbot"
    
    # 1. Try environment variables first
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    
    # 2. If not found, try keyring (User Secrets equivalent)
    if not api_key:
        api_key = SecretManager.get_secret(service_name, "AZURE_OPENAI_API_KEY")
    
    if not endpoint:
        endpoint = SecretManager.get_secret(service_name, "AZURE_OPENAI_ENDPOINT")
    
    return {
        "api_key": api_key,
        "endpoint": endpoint
    }

if __name__ == "__main__":
    # Example usage
    print("Python Secret Management Examples:")
    print("1. Environment variables (.env)")
    print("2. System keyring (User Secrets equivalent)")
    print("3. Azure Key Vault (Production)")
    
    # Load .env file
    load_dotenv()
    
    # Get configuration
    config = get_azure_config()
    print(f"API Key found: {'Yes' if config['api_key'] else 'No'}")
    print(f"Endpoint found: {'Yes' if config['endpoint'] else 'No'}")
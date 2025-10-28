#!/usr/bin/env python3
"""
Secret Management CLI - Python equivalent to dotnet user-secrets
Usage:
    python secrets_cli.py set <key> <value>
    python secrets_cli.py get <key>
    python secrets_cli.py list
    python secrets_cli.py clear
"""
import sys
import keyring
import getpass

SERVICE_NAME = "azure-chatbot"

def set_secret(key: str, value: str = None):
    """Set a secret (equivalent to: dotnet user-secrets set)"""
    if not value:
        value = getpass.getpass(f"Enter value for '{key}': ")
    
    keyring.set_password(SERVICE_NAME, key, value)
    print(f"Secret '{key}' has been set successfully.")

def get_secret(key: str):
    """Get a secret (equivalent to: dotnet user-secrets get)"""
    value = keyring.get_password(SERVICE_NAME, key)
    if value:
        print(f"{key}: {value}")
    else:
        print(f"Secret '{key}' not found.")

def list_secrets():
    """List all secrets (limited functionality in keyring)"""
    print("Note: Python keyring doesn't support listing all keys.")
    print("Try these common keys:")
    common_keys = ["AZURE_OPENAI_API_KEY", "AZURE_OPENAI_ENDPOINT"]
    
    for key in common_keys:
        value = keyring.get_password(SERVICE_NAME, key)
        status = "✓ Set" if value else "✗ Not set"
        print(f"  {key}: {status}")

def clear_secrets():
    """Clear all secrets (equivalent to: dotnet user-secrets clear)"""
    confirm = input("Are you sure you want to clear all secrets? (y/N): ")
    if confirm.lower() == 'y':
        common_keys = ["AZURE_OPENAI_API_KEY", "AZURE_OPENAI_ENDPOINT"]
        for key in common_keys:
            try:
                keyring.delete_password(SERVICE_NAME, key)
                print(f"Deleted: {key}")
            except keyring.errors.PasswordDeleteError:
                print(f"Not found: {key}")
        print("Secrets cleared.")

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    
    command = sys.argv[1].lower()
    
    if command == "set" and len(sys.argv) >= 3:
        key = sys.argv[2]
        value = sys.argv[3] if len(sys.argv) > 3 else None
        set_secret(key, value)
    
    elif command == "get" and len(sys.argv) >= 3:
        key = sys.argv[2]
        get_secret(key)
    
    elif command == "list":
        list_secrets()
    
    elif command == "clear":
        clear_secrets()
    
    else:
        print(__doc__)

if __name__ == "__main__":
    main()
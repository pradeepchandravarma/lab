from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient
import os

KEY_VAULT_NAME = "nanopore-kv"
KV_URI = f"https://{KEY_VAULT_NAME}.vault.azure.net/"

_credential = DefaultAzureCredential()
_client = SecretClient(vault_url=KV_URI, credential=_credential)

def get_secret(name: str) -> str:
    return _client.get_secret(name).value

from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient

vault_url = "https://nanopore-kv.vault.azure.net/"
client = SecretClient(vault_url=vault_url, credential=DefaultAzureCredential())

print(client.get_secret("OPENAI-API-KEY").value[:5])

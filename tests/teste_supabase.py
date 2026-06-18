from supabase import create_client
from dotenv import load_dotenv
from pathlib import Path
import os

# força a leitura do .env da raiz do projeto
load_dotenv(
    Path(__file__).resolve().parent.parent / ".env"
)

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

print("URL:", url)
print("KEY encontrada?", key is not None)

supabase = create_client(url, key)

resultado = (
    supabase
    .table("contatos")
    .select("*")
    .execute()
)

print(resultado.data)
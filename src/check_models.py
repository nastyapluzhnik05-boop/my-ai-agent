import os
from dotenv import load_dotenv
from gigachat import GigaChat
load_dotenv()

key = os.getenv("GIGACHAT_CREDENTIALS")
scope = os.getenv("GIGACHAT_SCOPE")
    
try:
    with GigaChat(
        credentials=key,
        scope=scope,
        model="GigaChat-2",
        ca_bundle_file="certs/russian_trusted_root_ca_pem.crt",
        timeout=60
    ) as client:
        print(client.get_models())
except Exception as error:
    print("Ошибка:", type(error).__name__)

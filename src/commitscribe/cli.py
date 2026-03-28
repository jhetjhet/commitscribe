from dotenv import load_dotenv
load_dotenv()

import os
from langchain.chat_models import init_chat_model

def main() -> None:
    llm = init_chat_model(os.getenv("MODEL_NAME"))

    resp = llm.invoke("Hello llm!")

    print(resp.content)
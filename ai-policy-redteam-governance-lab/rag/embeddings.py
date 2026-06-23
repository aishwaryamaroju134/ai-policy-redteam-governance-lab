from langchain_openai import OpenAIEmbeddings
from config.settings import OPENAI_API_KEY, EMBEDDING_MODEL

def get_embedding_model():
    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY is missing. Add it to .env.")
    return OpenAIEmbeddings(model=EMBEDDING_MODEL, api_key=OPENAI_API_KEY)

from config.settings import POLICY_DOC_DIR, FAISS_INDEX_PATH
from rag.embeddings import get_embedding_model
from rag.policy_loader import load_policy_documents
from rag.vectorstore import build_vectorstore, save_vectorstore, load_vectorstore

def build_and_save_policy_index():
    docs = load_policy_documents(POLICY_DOC_DIR)
    embeddings = get_embedding_model()
    vectorstore = build_vectorstore(docs, embeddings)
    save_vectorstore(vectorstore, FAISS_INDEX_PATH)
    return vectorstore, len(docs)

def initialize_policy_vectorstore():
    embeddings = get_embedding_model()
    existing = load_vectorstore(FAISS_INDEX_PATH, embeddings)
    if existing is not None:
        return existing

    docs = load_policy_documents(POLICY_DOC_DIR)
    if not docs:
        return None

    vectorstore = build_vectorstore(docs, embeddings)
    save_vectorstore(vectorstore, FAISS_INDEX_PATH)
    return vectorstore

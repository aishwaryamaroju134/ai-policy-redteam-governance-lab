from pathlib import Path
from typing import List

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

def chunk_documents(docs: List[Document]) -> List[Document]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=900, chunk_overlap=150)
    return splitter.split_documents(docs)

def build_vectorstore(docs: List[Document], embeddings):
    chunks = chunk_documents(docs)
    if not chunks:
        raise ValueError("No policy chunks available.")
    return FAISS.from_documents(chunks, embeddings)

def save_vectorstore(vectorstore, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    vectorstore.save_local(str(path))

def load_vectorstore(path: Path, embeddings):
    if not path.exists():
        return None
    return FAISS.load_local(
        str(path),
        embeddings=embeddings,
        allow_dangerous_deserialization=True,
    )

from typing import List
from langchain_core.documents import Document

def retrieve_policy_context(vectorstore, query: str, k: int = 4) -> List[Document]:
    if vectorstore is None:
        return []
    return vectorstore.similarity_search(query, k=k)

def format_policy_context(docs: List[Document]) -> str:
    if not docs:
        return "No policy context retrieved."

    parts = []
    for idx, doc in enumerate(docs, start=1):
        source = doc.metadata.get("source", "unknown")
        parts.append(f"[Policy {idx}: {source}]\n{doc.page_content}")

    return "\n\n".join(parts)

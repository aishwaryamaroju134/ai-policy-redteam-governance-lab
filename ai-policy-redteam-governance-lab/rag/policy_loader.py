from pathlib import Path
from typing import List
from langchain_core.documents import Document

def load_policy_documents(policy_dir: Path) -> List[Document]:
    policy_dir.mkdir(parents=True, exist_ok=True)
    docs = []

    for path in policy_dir.glob("*"):
        if path.is_file() and path.suffix.lower() in {".txt", ".md"}:
            docs.append(
                Document(
                    page_content=path.read_text(encoding="utf-8", errors="ignore"),
                    metadata={"source": path.name},
                )
            )

    return docs

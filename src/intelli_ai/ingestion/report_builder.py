from pathlib import Path
from typing import Union
import pandas as pd
from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter


def clean_text(text: str) -> str:
    text = text.replace("\n", " ")
    text = " ".join(text.split())
    return text


def to_documents(content: Union[str, pd.DataFrame], source: Path) -> list[Document]:
    """
    Convert raw loaded content into LangChain Documents.
    """
    documents: list[Document] = []

    if isinstance(content, str):
        documents.append(
            Document(page_content=clean_text(content), metadata={"source": source.name})
        )

    elif isinstance(content, pd.DataFrame):
        for idx, row in content.iterrows():
            documents.append(
                Document(
                    page_content=row.to_json(),
                    metadata={"source": source.name, "row": int(idx)},
                )
            )

    return documents


def chunk_documents(documents: list[Document]) -> list[Document]:
    """
    Chunk documents for LLM consumption.
    """
    splitter = RecursiveCharacterTextSplitter(chunk_size=900, chunk_overlap=150)
    return splitter.split_documents(documents)

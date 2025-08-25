# ingest_data.py
import os
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma

def ingest_file(filename: str):
    """Loads a PDF file and ingests its contents into the Chroma vector store."""
    print(f"Loading and splitting PDF: {filename}...")
    try:
        loader = PyPDFLoader(filename)
        documents = loader.load()
        
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        texts = text_splitter.split_documents(documents)
        
        embeddings = OllamaEmbeddings(model="mxbai-embed-large")
        vectorstore = Chroma.from_documents(
            documents=texts,
            embedding=embeddings,
            persist_directory="./chroma_db"
        )
        vectorstore.persist()
        print(f"Successfully ingested {filename} into vector store.")
    except Exception as e:
        print(f" Error during ingestion: {e}")

if __name__ == "__main__":
    pdf_file = "my_company_docs.pdf"
    ingest_file(pdf_file)

# query_data.py
import os
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
from langchain.chains import LLMChain
from langchain_core.prompts import PromptTemplate
from langchain_community.llms import Ollama
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# 🔹 Embeddings
embeddings = OllamaEmbeddings(model="mxbai-embed-large")

# 🔹 Vectorstore (with persistence)
vectorstore = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings
)

# 🔹 LLM (for answering queries + summarization)
llm = Ollama(model="llama3")

# 🔹 Custom QA Prompt
qa_prompt = PromptTemplate(
    input_variables=["context", "question"],
    template="""
    You are an AI assistant. Use the following context to answer the question. 
    If the answer is not in the context, say "I don’t know based on the given documents."

    Context:
    {context}

    Question:
    {question}

    Answer:
    """
)

# 🔹 New, more robust RAG Chain
# This chain is designed to handle the RAG process more reliably
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

# Create the new RAG chain using the Runnable interface
rag_chain = (
    {"context": vectorstore.as_retriever() | format_docs, "question": RunnablePassthrough()}
    | qa_prompt
    | llm
)

# This is a streaming-friendly version of your QA chain.
def stream_qa_chain(input_data):
    """Function to stream answers from the RAG chain."""
    return rag_chain.stream(input_data)

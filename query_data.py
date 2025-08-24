# query_data.py
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_community.llms import Ollama

# 🔹 Embeddings
embeddings = OllamaEmbeddings(model="mxbai-embed-large")

# 🔹 Vectorstore (with persistence)
vectorstore = Chroma(
    persist_directory="./chroma_store",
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

# 🔹 QA Chain
qa = LLMChain(llm=llm, prompt=qa_prompt)

# api.py
from fastapi import FastAPI, UploadFile, File, Body
from fastapi.responses import JSONResponse
from pypdf import PdfReader
from query_data import vectorstore, qa
import uuid

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "AI Agent Backend is running!"}

@app.post("/upload-docs")
async def upload_docs(files: list[UploadFile] = File(...)):
    try:
        added_files = []
        for file in files:
            print(f" Received file: {file.filename}")
            pdf = PdfReader(file.file)
            texts = []

            for i, page in enumerate(pdf.pages):
                page_text = page.extract_text() or ""
                if page_text.strip():
                    texts.append({
                        "text": page_text,
                        "metadata": {
                            "filename": file.filename,
                            "page": i + 1,
                            "doc_id": str(uuid.uuid4())  # unique id
                        }
                    })

            if texts:
                vectorstore.add_texts(
                    [t["text"] for t in texts],
                    metadatas=[t["metadata"] for t in texts]
                )
                added_files.append(file.filename)

        return {"message": f"Files processed: {added_files}"}

    except Exception as e:
        print(f"ERROR: {str(e)}")
        return JSONResponse({"error": str(e)})

@app.post("/query")
async def query_docs(question: str = Body(..., embed=True)):
    try:
        print(f" Received query: {question}")

        docs = vectorstore.similarity_search(question, k=3)
        context = "\n\n".join([d.page_content for d in docs])
        answer = qa.run({"question": question, "context": context})

        sources = [
            {
                "filename": d.metadata.get("filename", "Unknown"),
                "page": d.metadata.get("page", "?"),
                "snippet": d.page_content[:200] + "..."
            }
            for d in docs
        ]

        return {"question": question, "answer": answer, "sources": sources}

    except Exception as e:
        print(f"ERROR: {str(e)}")
        return JSONResponse({"error": str(e)})

@app.post("/summarize")
async def summarize_docs(filename: str = Body(None)):
    try:
        print(f" Summarization requested for: {filename or 'ALL docs'}")

        if filename:
            docs = vectorstore.similarity_search(f"Summarize {filename}", k=50)
        else:
            docs = vectorstore.similarity_search("Summarize all documents", k=50)

        all_text = " ".join([d.page_content for d in docs])
        summary = qa.run({"question": "Summarize the following text:", "context": all_text})

        return {"summary": summary, "document": filename or "ALL"}

    except Exception as e:
        print(f" ERROR: {str(e)}")
        return JSONResponse({"error": str(e)})

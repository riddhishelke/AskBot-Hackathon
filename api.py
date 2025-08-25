# api.py
import os
from fastapi import FastAPI, Body
from fastapi.responses import JSONResponse, StreamingResponse
from query_data import stream_qa_chain

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "AI Agent Backend is running!"}

@app.post("/query-stream")
async def query_stream(question: str = Body(..., embed=True)):
    """
    Endpoint to get a streamed answer from the AI agent.
    """
    try:
        print(f" Received query for streaming: {question}")
        
        # We call the streaming chain and return a StreamingResponse
        # This sends the answer back to the client word by word
        return StreamingResponse(
            (chunk for chunk in stream_qa_chain({"question": question})),
            media_type="text/event-stream"
        )
    except Exception as e:
        print(f"ERROR: {str(e)}")
        return JSONResponse({"error": str(e)})

# The old /query endpoint is now removed to avoid confusion.

from fastapi import FastAPI, Depends, HTTPException
import httpx
import asyncio
from pydantic_basic_exercise import AIRequest, AIResponse
import time

app = FastAPI()

@app.get("/")
async def root():
    return {"Message": "Hello AI Engineering"}

@app.post("/ask")
async def ai_request(request: AIRequest):
    response = AIResponse(
        answer="This is a mock answer",
        confidence=0.9,
        model="mock-model",
        tokens_used=42
    )
    return response

@app.get("/documents/{document_id}")
async def get_document(document_id: int):
    if document_id != 1:
        raise HTTPException(status_code=404, detail="Document not found")
    return {
        "document_id": document_id,
        "title": "Introduction to RAG"
    }

@app.get("/documents")
async def search_documents(query: str, limit: int = 10):
    return {
        "query": query,
        "limit": limit
    }

def get_info():
    return {
        "app": "AI Engineering FastAPI App",
        "version": "1.0.0"
    }

@app.get("/info")
async def info(info: dict = Depends(get_info)):
    return info

@app.get("/status")
async def get_status(info: dict = Depends(get_info)):
    return {
        "status": "running", 
        "app": info["app"],
    }

def get_current_user():
    return {
        "username": "daniel",
        "role": "admin"
    }

@app.get("/users/me")
async def get_me(user: dict = Depends(get_current_user)):
    if user["username"] != "mock-user":
        raise HTTPException(status_code=404, detail="user not found")
    return user

async def some_async_function():
    await asyncio.sleep(1)
    return {"result": "some sync result"}

def get_sync_result():
    return {"result": "some sync result"}

# @app.get("/async")
# async def async_endpoint():
#     result = await some_async_function()
#     return {"result": result}

# @app.get("/sync")
# def sync_endpoint():
#     result = get_sync_result()
#     return {"result": result}

@app.get("/sync-blocking")
def sync_blocking_endpoint():
    time.sleep(1)
    result = get_sync_result()
    return {"result": result}

@app.get("/async-non-blocking")
async def async_non_blocking_endpoint():
    await asyncio.sleep(1)
    result = get_sync_result()
    return {"result": result}


@app.get("/ask_ai")
async def ask_ai():
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get("https://httpbin.org/status/500", timeout=5)
            response.raise_for_status()
            data = response.json()
            return {"result": data}
    except httpx.HTTPError as e:
        raise HTTPException(status_code=502, detail=str(e))
    except httpx.TimeoutException as e:
        raise HTTPException(status_code=504, detail=str(e))
    except httpx.RequestError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
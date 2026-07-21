from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.health import router as health_router
from app.api.chat import router as chat_router
from app.api.document import router as document_router
from app.api.search import router as search_router

from app.db.mongodb import (
    connect_to_mongo,
    close_mongo_connection
)



@asynccontextmanager
async def lifespan(app: FastAPI):

    await connect_to_mongo()

    yield

    await close_mongo_connection()



app = FastAPI(
    title="IndusMind AI",
    version="1.0.0",
    lifespan=lifespan
)



# CORS for React frontend
app.add_middleware(

    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173"
    ],

    allow_credentials=True,

    allow_methods=[
        "*"
    ],

    allow_headers=[
        "*"
    ],

)



app.include_router(health_router)

app.include_router(chat_router)

app.include_router(document_router)

app.include_router(search_router)



@app.get("/")
async def root():

    return {
        "message": "IndusMind Backend Running"
    }
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from routers.translate import router as translate_router

app = FastAPI(title="AI 翻译")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(translate_router)
app.mount("/", StaticFiles(directory="../frontend", html=True), name="frontend")

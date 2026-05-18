from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.translate import router as translate_router

app = FastAPI(title="AI 翻译")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(translate_router)
@app.get("/")
def read_root():
    return {"message": "AI翻译服务已启动"}

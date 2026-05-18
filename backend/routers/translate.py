"""
接收请求 → 调业务 → 返回响应
"""
from fastapi import APIRouter,HTTPException
from models.translate import TranslateRequest,TranslateResponse
from services.translator import translate

router = APIRouter(prefix="/api",tags=["翻译"])

@router.post("/translate",response_model=TranslateResponse)
def do_translate(request:TranslateRequest):
    """
    接收请求
    """
    result = translate(request.text,request.style)
    if result is None:
        raise HTTPException(status_code=500,detail="翻译失败")
    return TranslateResponse(
        translated_text=result,
        original_text=request.text,
        style=request.style,
        model="qwen-plus",
    )
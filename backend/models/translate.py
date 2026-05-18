from pydantic import BaseModel,Field

class TranslateRequest(BaseModel):
    text: str = Field(...,min_length=1 ,description="要翻译的文本")
    style : str = Field(default="normal",
                        description="翻译风格",
                        pattern="^(normal|formal|casual)$")
    
class TranslateResponse(BaseModel):
    translated_text: str
    style: str
    original_text: str
    model: str

    
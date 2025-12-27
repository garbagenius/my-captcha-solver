from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware # 導入跨域資源共享中間件
import base64
import ddddocr

app = FastAPI()

# 允許擴充功能從任何地方連線到這個 API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # 允許所有網域請求
    allow_methods=["*"],
    allow_headers=["*"],
)

ocr = ddddocr.DdddOcr(show_ad=False)

@app.post("/solve")
async def solve_captcha(image_data: str = Body(..., embed=True)):
    try:
        # 處理 Base64 字串
        header, encoded = image_data.split(",", 1)
        img_bytes = base64.b64decode(encoded)
        
        result = ocr.classification(img_bytes) # 執行辨識
        return {"status": "success", "result": result}
    except Exception as e:
        return {"status": "error", "message": str(e)}

from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware
import base64
import ddddocr

app = FastAPI()

# 解決跨網域問題，讓擴充功能可以連線
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

ocr = ddddocr.DdddOcr(show_ad=False, beta=True) # beta=True 有時對扭曲字體更有效

@app.post("/solve")
async def solve_captcha(image_data: str = Body(..., embed=True)):
    try:
        # 處理來自 JS 的 base64 字串
        img_data = image_data.split(",")[1]
        img_bytes = base64.b64decode(img_data)
        
        # 辨識驗證碼文字
        res = ocr.classification(img_bytes)
        return {"code": res.upper()} # 學校驗證碼通常不分大小寫，轉大寫較保險
    except:
        return {"code": ""}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860) # Hugging Face 預設使用 7860 端口

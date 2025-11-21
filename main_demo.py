from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse, JSONResponse
from pydantic import BaseModel
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
import textwrap

app = FastAPI(title="AI Invitation Generator - Demo Mode")

class PromptIn(BaseModel):
    prompt: str
    width: int = 512
    height: int = 512
    steps: int = 20
    guidance_scale: float = 7.5

@app.get("/")
def home():
    return {"message": "AI Invitation Generator API (Demo Mode) — POST /generate with JSON {prompt}"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "mode": "demo"}

def create_demo_invitation(prompt: str, width: int, height: int):
    img = Image.new('RGB', (width, height), color='#f8f5f0')
    draw = ImageDraw.Draw(img)
    
    try:
        title_font = ImageFont.truetype('/System/Library/Fonts/Times.ttc', 32)
        text_font = ImageFont.truetype('/System/Library/Fonts/Times.ttc', 20)
        small_font = ImageFont.truetype('/System/Library/Fonts/Times.ttc', 16)
    except:
        title_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    
    border_color = '#d4af37'
    draw.rectangle([20, 20, width-20, height-20], outline=border_color, width=3)
    draw.rectangle([30, 30, width-30, height-30], outline=border_color, width=1)
    
    title = "INVITATION"
    title_bbox = draw.textbbox((0, 0), title, font=title_font)
    title_width = title_bbox[2] - title_bbox[0]
    title_x = (width - title_width) // 2
    draw.text((title_x, 60), title, fill='#2c3e50', font=title_font)
    
    line_y = 100
    draw.line([width//4, line_y, 3*width//4, line_y], fill=border_color, width=2)
    
    wrapped_text = textwrap.fill(prompt, width=40)
    lines = wrapped_text.split('\n')
    
    y_offset = 140
    for line in lines:
        line_bbox = draw.textbbox((0, 0), line, font=text_font)
        line_width = line_bbox[2] - line_bbox[0]
        line_x = (width - line_width) // 2
        draw.text((line_x, y_offset), line, fill='#2c3e50', font=text_font)
        y_offset += 30
    
    center_x = width // 2
    
    for i in range(5):
        x = center_x - 40 + i * 20
        draw.ellipse([x-2, height-80, x+2, height-76], fill=border_color)
    
    bottom_text = "You are cordially invited"
    bottom_bbox = draw.textbbox((0, 0), bottom_text, font=small_font)
    bottom_width = bottom_bbox[2] - bottom_bbox[0]
    bottom_x = (width - bottom_width) // 2
    draw.text((bottom_x, height-60), bottom_text, fill='#7f8c8d', font=small_font)
    
    corner_size = 20
    draw.arc([40, 40, 40+corner_size, 40+corner_size], 180, 270, fill=border_color, width=2)
    draw.arc([width-60-corner_size, 40, width-60, 40+corner_size], 270, 360, fill=border_color, width=2)
    draw.arc([40, height-60-corner_size, 40+corner_size, height-60], 90, 180, fill=border_color, width=2)
    draw.arc([width-60-corner_size, height-60-corner_size, width-60, height-60], 0, 90, fill=border_color, width=2)
    
    return img

@app.post("/generate")
def generate(data: PromptIn):
    try:
        img = create_demo_invitation(data.prompt, data.width, data.height)
        
        buf = BytesIO()
        img.save(buf, format="PNG")
        buf.seek(0)
        
        return StreamingResponse(buf, media_type="image/png")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
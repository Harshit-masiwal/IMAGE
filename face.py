# main.py
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse, JSONResponse
from pydantic import BaseModel
from io import BytesIO
import torch
from diffusers import StableDiffusionPipeline

app = FastAPI(title="AI Invitation Generator")

MODEL_ID = "runwayml/stable-diffusion-v1-5"  # lighter model; swap to SDXL if you have GPU & RAM

# Load model once (do this at startup)
device = "cuda" if torch.cuda.is_available() else "cpu"
pipe = StableDiffusionPipeline.from_pretrained(MODEL_ID, torch_dtype=torch.float16 if device=="cuda" else torch.float32)
pipe.to(device)
pipe.safety_checker = None  # remove or replace with proper safety checker if needed

class PromptIn(BaseModel):
    prompt: str
    width: int = 1024
    height: int = 1024
    steps: int = 20
    guidance_scale: float = 7.5

@app.get("/")
def home():
    return {"message": "AI Invitation Generator API — POST /generate with JSON {prompt}"}

@app.post("/generate")
def generate(data: PromptIn):
    try:
        # very simple prompt template for invitations
        full_prompt = (
            f"Elegant invitation card: {data.prompt}. "
            "Centered layout, floral border, elegant typography, high resolution, photorealistic, printable"
        )

        # reduce size if device is cpu to avoid OOM
        if device == "cpu" and (data.width > 512 or data.height > 512):
            data.width = 512
            data.height = 512

        out = pipe(
            prompt=full_prompt,
            num_inference_steps=int(data.steps),
            guidance_scale=float(data.guidance_scale),
            height=int(data.height),
            width=int(data.width),
        )

        img = out.images[0]
        buf = BytesIO()
        img.save(buf, format="PNG")
        buf.seek(0)
        return StreamingResponse(buf, media_type="image/png")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

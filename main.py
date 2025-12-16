from fastapi import FastAPI, File, UploadFile, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from groq import Groq
import base64

app = FastAPI(title="Egyptian Hieroglyph Analyzer")

# ----------------------------
# Middleware
# ----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------
# Static files
# ----------------------------
app.mount("/static", StaticFiles(directory="static"), name="static")

# ----------------------------
# Pages
# ----------------------------
@app.get("/")
async def home_page():
    """Serve Egyptian-themed home page"""
    return FileResponse("static/home.html")

@app.get("/analyzer")
async def analyzer_page():
    """Serve Hieroglyph Analyzer page"""
    return FileResponse("static/index.html")

# ----------------------------
# Groq client
# ----------------------------
#client = Groq(api_key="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")  # Replace with your API key

# ----------------------------
# Helper functions
# ----------------------------
async def get_image_base64(image: UploadFile) -> str:
    """Convert uploaded image to base64 string"""
    img_bytes = await image.read()
    return base64.b64encode(img_bytes).decode()

async def groq_call(prompt: str, img_b64: str):
    """Common Groq API call"""
    try:
        response = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            messages=[
                {"role": "system", "content": "You analyze Egyptian hieroglyphic images."},
                {"role": "user", "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{img_b64}"}}
                ]}
            ],
            temperature=0.1
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

# ----------------------------
# Endpoints
# ----------------------------
@app.post("/detailed_hieroglyphs")
async def detailed_hieroglyphs(image: UploadFile = File(...), language: str = Query("English")):
    img_b64 = await get_image_base64(image)
    prompt = f"""
You are an expert Egyptologist.
TASK:
Identify all Egyptian hieroglyphic symbols present in this illustration.
• Symbol Name
• Gardiner Code
Do NOT include meanings or extra text.
Provide the response in {language}.
"""
    result = await groq_call(prompt, img_b64)
    return JSONResponse({"symbols_identified": result})

@app.post("/illustration_meaning")
async def illustration_meaning(image: UploadFile = File(...), language: str = Query("English")):
    img_b64 = await get_image_base64(image)
    prompt = f"""
You are an expert Egyptologist.
TASK:
Analyze the scene and provide the overall meaning or interpretation.
Focus on:
- What the scene depicts
- Characters or objects (pharaohs, gods, animals, artifacts)
- Symbolic or ceremonial significance
Provide response in {language}.
"""
    result = await groq_call(prompt, img_b64)
    return JSONResponse({"illustration_meaning": result})

@app.post("/illustration_dynasty")
async def illustration_dynasty(image: UploadFile = File(...), language: str = Query("English")):
    img_b64 = await get_image_base64(image)
    prompt = f"""
You are an expert Egyptologist.
TASK:
Estimate the dynasty or time period this illustration belongs to.
Mention kings/queens if possible. Keep it brief.
Provide response in {language}.
"""
    result = await groq_call(prompt, img_b64)
    return JSONResponse({"dynasty": result})

@app.post("/writing_style")
async def writing_style(image: UploadFile = File(...), language: str = Query("English")):
    img_b64 = await get_image_base64(image)
    prompt = f"""
You are an expert Egyptologist.
TASK:
Describe the writing style of the hieroglyphs (formal, cursive, decorative, etc.).
Provide response in {language}.
"""
    result = await groq_call(prompt, img_b64)
    return JSONResponse({"writing_style": result})

@app.post("/illustration_medium")
async def illustration_medium(image: UploadFile = File(...), language: str = Query("English")):
    img_b64 = await get_image_base64(image)
    prompt = f"""
You are an expert Egyptologist.
TASK:
Identify the material/medium (papyrus, wall painting, relief, sculpture, etc.).
Provide a concise explanation in {language}.
"""
    result = await groq_call(prompt, img_b64)
    return JSONResponse({"medium": result})

@app.post("/hieroglyph_classification")
async def hieroglyph_classification(image: UploadFile = File(...), language: str = Query("English")):
    img_b64 = await get_image_base64(image)
    prompt = f"""
You are an expert Egyptologist.
TASK:
Identify the deity present in the illustration, if any.
Provide response in {language}.
"""
    result = await groq_call(prompt, img_b64)
    return JSONResponse({"hieroglyph_classification": result})

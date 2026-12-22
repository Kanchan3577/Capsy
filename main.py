import json, os, time
from groq import Groq
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

app = FastAPI()
client = Groq()  # reads GROQ_API_KEY
DAILY_LIMIT = int(os.getenv("DAILY_LIMIT", "200"))
used = {"day": "", "count": 0}

class Req(BaseModel):
    prompt: str = Field(max_length=4000)
    image: str | None = Field(default=None, max_length=3_000_000)

@app.post("/api/captions")
def captions(req: Req):
    today = time.strftime("%Y-%m-%d")
    if used["day"] != today:
        used.update(day=today, count=0)
    if used["count"] >= DAILY_LIMIT:
        raise HTTPException(429, "Daily limit reached")
    used["count"] += 1

    content = [{"type": "text", "text": req.prompt}]
    if req.image:
        content.append({"type": "image_url", "image_url": {
            "url": "data:image/jpeg;base64," + req.image}})
    res = client.chat.completions.create(
        model="qwen/qwen3.8-27b", reasoning_effort="none",
        max_completion_tokens=1000, temperature=0.7,
        messages=[{"role": "user", "content": content}])
    text = res.choices[0].message.content or ""
    try:
        return json.loads(text[text.index("["): text.rindex("]") + 1])
    except ValueError:
        raise HTTPException(502, "Bad model response")

app.mount("/", StaticFiles(directory="static", html=True))

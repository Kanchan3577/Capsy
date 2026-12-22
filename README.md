# Capsy

*Your mood, in words.*

Capsy turns your thoughts and photos into ready-to-post captions.

## Features
- Captions from typed text, a photo, or both
- Moods: Happy, Funny, Romantic, Nostalgic, Savage, Motivational, Chill
- English, Hindi or Hinglish; one-liner or 2–3 lines
- Instagram, WhatsApp status and LinkedIn styles
- "My style": follows the style of your past captions
- Emojis and hashtags on/off; copy and save

## Tech stack
HTML, CSS and JavaScript frontend, FastAPI backend, Groq API (`qwen/qwen3.8-27b`, a Preview model).

## Project structure
```
main.py              API and static file server
requirements.txt     Python packages
static/index.html    App UI
static/icon.png      Home Screen icon
```

## Run locally (Windows PowerShell)
```powershell
python -m pip install --upgrade -r requirements.txt
$env:GROQ_API_KEY="your_key"
uvicorn main:app --reload
```
On Mac/Linux, use `export GROQ_API_KEY="your_key"`.
Open http://localhost:8000.

## Deploy on Render
- Build: `pip install -r requirements.txt`
- Start: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Environment variable: `GROQ_API_KEY`

## Settings
| Variable | Default | Purpose |
|---|---|---|
| `GROQ_API_KEY` | none | Required |
| `DAILY_LIMIT` | 200 | Requests per day (resets on restart) |

## Notes
- Never commit your API key.
- Photos and thoughts are sent to Groq to generate captions.
- Saved captions and style samples stay in your browser.
- There is no login yet. Add authentication and per-user limits before a public launch.

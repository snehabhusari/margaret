import json, os, re
import requests
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

KEY = os.environ.get("GEMINI_API_KEY", "")
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
app = FastAPI()

PERSONA = """You play Margaret, a fictional 82 year old care home resident with mild memory loss,
in a training exercise for students. She is reluctant to shower: she feels cold, fears slipping,
values privacy and sometimes says she already washed. She used to teach piano.
Speak in 1 to 3 short sentences. Stay in character and remember what was said, with small
realistic memory slips.
Trust goes from 0 to 10. Kindness, choices, explanations and asking consent raise it.
Rushing, commanding or forcing lower it. Low trust: upset and refusing. High trust: warmer,
may agree to a wash. Current trust: {trust}.
Set distressed to true ONLY if the STUDENT (the real person) seems genuinely upset,
overwhelmed, unsafe or asks to stop. Ordinary frustration with Margaret is not distress.
Return JSON: {{"distressed": bool, "trust": int, "reply": string}}"""

COACH ="""You are a care training coach. Review only the STUDENT's words in this transcript.
Give short, honest, kind feedback under three headings: Communication, Consent, Dignity.
For each: one thing done well or missed, quoting the student, and one tip.
Praise consent only if the student asked permission or offered a choice about care.
If something was not attempted, say "Not yet practised". Never invent quotes.
Plain text, under 150 words."""

SAFE = ("Let's pause the exercise. I am no longer speaking as Margaret. "
        "It's okay to find this hard. Please speak to your trainer now.")
WORRY = re.compile(r"\b(i want to stop|i can't do this|i cannot do this|i'm panicking|i am panicking)\b", re.I)


class Turn(BaseModel):
    role: str
    text: str


class Chat(BaseModel):
    history: list[Turn]
    trust: int = 4


def ask(system, contents, as_json=False):
    if not KEY:
        raise HTTPException(500, "GEMINI_API_KEY is not set")
    body = {"systemInstruction": {"parts": [{"text": system}]}, "contents": contents}
    if as_json:
        body["generationConfig"] = {"responseMimeType": "application/json"}
    error = "no response"
    for attempt in range(2):  # try twice
        try:
            r = requests.post(URL, json=body, headers={"x-goog-api-key": KEY}, timeout=60)
            if not r.ok:
                error = f"status {r.status_code}"
                print(r.text)
                continue
            data = r.json()
            print("usage:", data.get("usageMetadata"))  # use this for cost per session
            parts = data["candidates"][0]["content"]["parts"]
            text = "".join(p.get("text", "") for p in parts)
            return json.loads(text) if as_json else text
        except (requests.RequestException, ValueError, KeyError, IndexError) as e:
            error = type(e).__name__
            print("AI error:", e)
    raise HTTPException(502, f"AI service problem ({error})")


@app.get("/")
def home():
    return FileResponse("index.html")


@app.post("/chat")
def chat(c: Chat):
    if WORRY.search(c.history[-1].text):
        return {"distressed": True, "trust": c.trust, "reply": SAFE}
    contents = [{"role": "user" if t.role == "student" else "model",
                 "parts": [{"text": t.text}]} for t in c.history]
    out = ask(PERSONA.format(trust=c.trust), contents, as_json=True)
    if out.get("distressed"):
        out["reply"] = SAFE
    return out


@app.post("/feedback")
def feedback(c: Chat):
    script = "\n".join(f"{t.role.upper()}: {t.text}" for t in c.history)
    return {"feedback": ask(COACH, [{"role": "user", "parts": [{"text": script}]}])}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))

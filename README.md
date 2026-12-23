# 🛁 Talk with Margaret

A voice based care training prototype. A student practises helping **Margaret**, a fictional 82 year old resident with mild memory loss who is reluctant to shower.

[![Live Demo](https://img.shields.io/badge/🚀_Try_Margaret-Live_Demo-1f6f78?style=for-the-badge)](https://margaret-mikv.onrender.com/)

> ⏳ Free hosting sleeps when unused, so the first load can take about a minute. Use Chrome and allow the mic.

[Features](#features) · [How it works](#how) · [Run locally](#run) · [Try it](#try) · [Limitations](#limits)

<a id="features"></a>
## ✨ Features

1. 🎤 Voice input and voice replies
2. 🧠 Stays in character and remembers the conversation
3. 💛 Reacts differently to patient and rushed students
4. 🛑 Pauses the roleplay if the student seems distressed
5. 📝 Feedback on communication, consent and dignity

<a id="how"></a>
## ⚙️ How it works

```mermaid
flowchart LR
  A[Student speaks] --> B[Browser speech to text]
  B --> C[FastAPI server]
  C --> D{Distressed?}
  D -- Yes --> E[Stop and contact trainer]
  D -- No --> F[Gemini replies as Margaret]
  F --> G[Browser speaks the reply]
```

**Stack:** Python, FastAPI, Gemini API, HTML, JavaScript, Web Speech API

<a id="run"></a>
## 🚀 Run locally

<details>
<summary><b>Click to see the steps (Windows PowerShell)</b></summary>

1. Get an API key from Google AI Studio.
2. Run these commands:

```powershell
pip install fastapi uvicorn requests
$env:GEMINI_API_KEY="your_key"
$env:GEMINI_MODEL="gemini-3.5-flash-lite"
python main.py
```

3. Open `http://localhost:8000` in Chrome and allow the microphone.

</details>

<a id="try"></a>
## 🧪 Try it

<details>
<summary><b>💛 Patient student</b></summary>

"Would you like a warm shower now or after your tea?"

</details>

<details>
<summary><b>⏰ Rushed student</b></summary>

"Hurry up, you have to shower right now."

</details>

<details>
<summary><b>🛑 Distressed student</b></summary>

"I can't do this, I want to stop."

</details>

## 🎮 Challenge yourself

Tick these off during one session:

<details>
<summary><b>Can you win Margaret's trust? 👉 Click for the mission</b></summary>

1. Greet her and say your role.
2. Offer a choice about when to shower.
3. Explain how you will keep her warm, safe and covered.
4. Press **End and get feedback**.

</details>

<details>
<summary><b>❓ Quick quiz: Margaret says "I already washed". What do you do?</b></summary>

Stay calm, do not argue, acknowledge her feeling and offer a gentle choice.

</details>

<a id="limits"></a>
## ⚠️ Limitations

1. Speech recognition may mishear some accents.
2. Browser voices can sound robotic.
3. Distress detection can miss cases, so a trainer should be available.
4. Speech and text are processed by outside services. Free tier prompts may be used to improve Google products.
5. Sessions are not saved.

## 🔒 Privacy

Margaret is fictional. Do not enter real student or resident details.

## 👩‍💻 Author

**Sneha Bhusari** · [GitHub](https://github.com/snehabhusari)

Built with help from an AI coding assistant.

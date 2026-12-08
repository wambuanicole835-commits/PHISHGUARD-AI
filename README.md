ee# PhishGuard AI 🛡️

An intelligent phishing detection and awareness tool that uses Generative AI to analyze suspicious emails and explain security risks in real-time.

## 🚀 Features
- **Heuristic Analysis:** Scans for urgent language, suspicious links, and generic greetings.
- **Generative AI Integration:** Uses OpenAI to provide a detailed, human-readable explanation of *why* an email is malicious.
- **Risk Scoring:** Categorizes threats into Safe, Medium Risk, and High Risk.
- **Dark Theme UI:** A professional cybersecurity dashboard interface.

## 🛠️ Tech Stack
- **Frontend:** HTML, CSS, Vanilla JavaScript
- **Backend:** Python (Flask)
- **AI:** OpenAI API (GPT-4o-mini)

## ⚙️ Installation & Setup

1. **Navigate to the folder:**
   ```bash
   cd "C:\Users\Wambua Nicole\Desktop\PHISHINGGUARD AI"
   ```

2. **Install dependencies:**
   ```bash
   venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

3. **Configure OpenAI (optional):**
   Replace the placeholder in `.env` with a valid key:
   ```text
   OPENAI_API_KEY=your-api-key
   ```

4. **Start the backend:**
   ```bash
   venv\Scripts\python.exe app.py
   ```

5. **Open the app:**
   Open `phishguard.html` in a browser.

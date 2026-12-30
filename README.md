# SafeGuard AI

Checks a prompt for prompt-injection risks, gives it a risk score out of 100 and lists the flagged issues. Built in 24 hours by a team of two.

![Home screen](docs/screenshots/safeguard-home.png)

## Built with

Python, FastAPI, Anthropic Claude API, HTML, Bootstrap 5

## Run locally

You need Python 3 and an Anthropic API key.

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env    # add ANTHROPIC_API_KEY
mv app/config.py.py app/config.py
uvicorn app.main:app --port 8000
```

In a second terminal:

```bash
cd frontend
python3 -m http.server 5500
```

Open http://localhost:5500.

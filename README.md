# SafeGuard AI

Checks a prompt for prompt-injection risks, gives it a risk score out of 100 and lists the flagged issues. Built in 24 hours by a team of two.

## Screenshots

Screenshots use sample data.

**A risky prompt, analysed**

![A risky prompt, analysed](docs/screenshots/results.png)

**Entering a prompt**

![Entering a prompt](docs/screenshots/analysed.png)

**Home screen**

![Home screen](docs/screenshots/safeguard-home.png)

## Demo

![Demo](docs/screenshots/demo.gif)

[Download the video (MP4)](docs/screenshots/demo.mp4)

## Built with

Python, FastAPI, Anthropic Claude API, HTML, Bootstrap 5

## Run locally

You need Python 3. An Anthropic API key is optional: without one, only the rule-based checks run. Past analyses are saved in `backend/data/safeguard.db` and listed on the page.

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env    # add ANTHROPIC_API_KEY, or leave it empty
uvicorn app.main:app --port 8000
```

In a second terminal:

```bash
cd frontend
python3 -m http.server 5500
```

Open http://localhost:5500.

Run the tests with `cd backend && pytest` (needs `pip install pytest httpx`).

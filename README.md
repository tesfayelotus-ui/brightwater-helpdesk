# Brightwater Events Help Desk

An AI-powered customer support help desk for Brightwater Events.

## Features

- Answers questions using the Brightwater handbook.
- Looks up bookings using booking ID and client surname.
- Provides booking, payment, dietary, venue, and cancellation information.
- Uses source references for answers.
- Protects against untrusted booking notes.
- Includes automated evaluation tests.

## Technology

- Python
- FastAPI
- Google Gemini API
- HTML, CSS, and JavaScript

## Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

5. Start the server:

```bash
python -m uvicorn api.index:app --host 127.0.0.1 --port 8000
```

6. Open http://127.0.0.1:8000

## Running Evaluations

```bash
python evals.py
```

## Security

Never upload `.env`, API keys, or private booking data to GitHub.

## Project Author

FIN-3QVZJQ
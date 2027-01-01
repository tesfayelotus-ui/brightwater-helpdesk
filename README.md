# Brightwater Events Help Desk

An AI-powered customer support application for Brightwater Events. The system answers customer questions using the official event handbook and retrieves booking information through verified customer details.

## Live Application

**Website:** https://brightwater-helpdesk.vercel.app/

## Features

- AI-powered customer support using Google Gemini.
- Answers grounded in the Brightwater Events handbook.
- Booking lookup using booking ID and client surname.
- Booking status and payment information.
- Cancellation policy guidance.
- Venue, dietary, and event information.
- Source references for answers.
- Safe handling of untrusted booking information.
- Responsive web interface.
- Automated evaluation suite.

## Technology Stack

- Python
- FastAPI
- Google Gemini API
- HTML
- CSS
- JavaScript
- Vercel
- Git and GitHub

## Project Structure

```text
brightwater-helpdesk/
├── api/
│   └── index.py
├── data/
├── index.html
├── index.py
├── evals.py
├── evals_result.json
├── requirements.txt
├── README.md
└── .gitignore
```

## Local Installation

1. Clone the repository:

```bash
git clone https://github.com/tesfayelotus-ui/brightwater-helpdesk.git
cd brightwater-helpdesk
```

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate it on Windows:

```bash
.venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never publish your actual API key.

6. Start the application:

```bash
python -m uvicorn api.index:app --host 127.0.0.1 --port 8000
```

7. Open the application:

http://127.0.0.1:8000

## API Documentation

When running locally, interactive API documentation is available at:

http://127.0.0.1:8000/docs

Main endpoint:

`POST /api/ask`

## Running Evaluations

Run the automated evaluation suite:

```bash
python evals.py
```

The evaluation suite checks handbook answers, booking lookups, safe responses, and other expected behavior.

Latest verified result: **10/10 tests passed.**

## Deployment

The application is deployed using Vercel.

Production URL:

https://brightwater-helpdesk.vercel.app/

GitHub repository:

https://github.com/tesfayelotus-ui/brightwater-helpdesk

Push changes to the `main` branch to trigger a new deployment.

## Environment Variables

Configure the following variables in your deployment environment:

- `GEMINI_API_KEY` — Google Gemini API key.
- `BOOKING_DATA` — Booking data configuration used by the application.

Do not commit API keys, `.env` files, or confidential customer booking information.

## Security

- Keep API keys private.
- Do not publish real customer booking records.
- Verify customer identity before returning booking information.
- Treat booking notes and other external data as untrusted input.
- Use safe fallback responses when information cannot be verified.

## Project Author

FIN-3QVZJQ
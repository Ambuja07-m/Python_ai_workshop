
# Day 02 - AI Support Ticket Classifier

## Project Overview

An AI-powered Support Ticket Classifier using Google Gemini API and Python.

## Features

- Customer support ticket classification
- Category prediction
- Priority detection
- Support team assignment
- JSON structured output
- Zero-shot prompting
- Few-shot prompting comparison

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- JSON
- Python-dotenv

## Project Structure

```text
Day-02/
│
├── tickets.json
├── classifier.py
├── classified_tickets.json
├── prompt_comparison.py
├── requirements.txt
├── .env
└── README.md
```

## Categories

- Payment
- Technical
- Account
- Refund
- General

## Priority Levels

- High
- Medium
- Low

## How to Run

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run classifier:

```bash
python classifier.py
```

Run prompt comparison:

```bash
python prompt_comparison.py
```

## Learning Outcomes

- Learned AI ticket classification.
- Understood structured JSON responses.
- Practiced Zero-shot prompting.
- Practiced Few-shot prompting.
- Integrated Gemini API with Python.

## Security

API keys are stored in a local `.env` file.
Never upload API keys to GitHub.

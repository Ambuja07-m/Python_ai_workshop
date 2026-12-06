<<<<<<< HEAD

# Python Learning Journey

This repository contains my daily Python learning assignments.

## Day 01 - Gemini API and Ollama

### Topics Covered

- Python Virtual Environment Setup
- Installing Python Packages
- Gemini API Integration
- API Key Configuration
- System Prompts
- Gemini Message Response
- Multi-turn Chat
- Ollama Introduction

### Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- Python-dotenv
- Ollama

## Project Structure

```text
Python-and-AI/
│
└── Day-01/
    │
    ├── gemini/
    │   ├── 1_gemini_demo.py
    │   ├── 2_system_prompt.py
    │   └── 3_multi_turn_chat.py
    │
    ├── ollama/
    │   └── ollama_windows_powershell_guide.md
    │
    ├── .gitignore
    ├── README.md
    └── requirements.txt
```

## Installation

### 1. Create Virtual Environment

```bash
python -m venv .venv
```

### 2. Activate Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Required Packages

```bash
pip install -r requirements.txt
```

## API Key Configuration

Create a `.env` file inside the Day-01 folder.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your `.env` file to GitHub.

## Run the Programs

Run Gemini Demo:

```bash
python gemini/1_gemini_demo.py
```

Run System Prompt:

```bash
python gemini/2_system_prompt.py
```

Run Multi-turn Chat:

```bash
python gemini/3_multi_turn_chat.py
```

## Ollama

Ollama helps run AI language models locally.

Refer to:

`ollama/ollama_windows_powershell_guide.md`

## Learning Outcome

- Learned Python virtual environment setup.
- Learned how to connect Python with Gemini API.
- Understood API key configuration.
- Learned how to use system prompts.
- Practiced multi-turn AI conversations.
- Learned the basics of Ollama.
# Python-and-AI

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



=======
# Python-and-AI
>>>>>>> 3d9490be33c018e89d0d0857112b67e63b85846e

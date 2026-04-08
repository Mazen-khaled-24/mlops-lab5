# Local AI Coding Assistant

## Description
This project is a local AI assistant built using Ollama and CodeLlama.

## Model Used
codellama:7b-instruct

## Features
- Runs locally
- Generates Python code
- Simple UI with Gradio

## How to Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
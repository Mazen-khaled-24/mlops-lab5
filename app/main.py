import gradio as gr
import requests
from fastapi import FastAPI

# Ollama local API
OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_code(prompt):
    if not prompt:
        return "Please enter a prompt."

    try:
        data = {
            "model": "codellama:7b-instruct",
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(OLLAMA_URL, json=data)
        response.raise_for_status()

        return response.json()["response"]

    except Exception as e:
        return f"Error: {str(e)}"


# Gradio UI
interface = gr.Interface(
    fn=generate_code,
    inputs=gr.Textbox(lines=4, label="Enter your coding request"),
    outputs=gr.Textbox(label="Generated Code"),
    title="💻 Local AI Coding Assistant",
    description="Generate code locally using Ollama + CodeLlama"
)

# FastAPI
app = FastAPI()
app = gr.mount_gradio_app(app, interface, path="/")
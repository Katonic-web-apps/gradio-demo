import os

import gradio as gr


def greet(name):
    return f"Hello {name or 'there'}! This Gradio app is live on Katonic App Studio."


demo = gr.Interface(
    fn=greet,
    inputs=gr.Textbox(label="Your name", value="world"),
    outputs=gr.Textbox(label="Greeting"),
    title="Katonic Gradio Demo",
    description="Minimal Gradio app deployed on Katonic App Studio.",
)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "7860"))
    demo.launch(server_name="0.0.0.0", server_port=port)

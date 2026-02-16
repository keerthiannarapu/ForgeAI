import gradio as gr
from generator import generate_projects
from utils import format_output

def run_forge(topic):
    data = generate_projects(topic)
    return format_output(data)

with gr.Blocks() as demo:
    gr.Markdown("# 🔥 ForgeAI — NVIDIA Nemotron Open-Source Incubator")
    gr.Markdown("Enter a topic and generate full project ideas with README + code skeletons.")

    topic_input = gr.Textbox(
        label="Enter your idea/topic",
        placeholder="Example: AI tools for climate change monitoring"
    )

    generate_btn = gr.Button("Generate Projects")
    output = gr.Markdown()

    generate_btn.click(fn=run_forge, inputs=topic_input, outputs=output)

demo.launch()

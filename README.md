# ForgeAI 🔥

ForgeAI is an open-source project incubator powered by NVIDIA Nemotron (3 Nano 30B).

It generates:

- Ranked project ideas
- GitHub-ready README templates
- Starter code skeletons
- Launch-ready social posts

## Why Nemotron?

- Efficient inference on large tasks
- Strong reasoning & structured output
- Great for meta open-source ideation
- Local dev & API-friendly

## Setup

1. Install Python dependencies:

```bash
pip install -r requirements.txt
```

2. Get NVIDIA API key: [https://build.nvidia.com/](https://build.nvidia.com/)

3. Set environment variable:

```bash
export NVIDIA_API_KEY="your_key_here"
```

4. Run the app:

```bash
python app.py
```

5. Open browser at `http://127.0.0.1:7860` and generate projects.

## Project Structure

```
ForgeAI/
├── app.py           # Gradio UI
├── generator.py     # NVIDIA API + Nemotron calls
├── prompts.py      # System prompt for structured JSON
├── utils.py        # Output formatting
├── requirements.txt
├── README.md
└── examples/
```

## License

Open source — ready for #NVIDIAGTC submissions.

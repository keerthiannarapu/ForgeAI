import os
import json
from openai import OpenAI
from prompts import SYSTEM_PROMPT

# NVIDIA API client
client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.environ.get("NVIDIA_API_KEY")
)

def generate_projects(topic):
    api_key = os.environ.get("NVIDIA_API_KEY")
    if not api_key:
        return {"error": "NVIDIA_API_KEY is not set. Get a key at https://build.nvidia.com/ and run: export NVIDIA_API_KEY='your_key'"}
    try:
        response = client.chat.completions.create(
            model="nvidia/nemotron-3-nano-30b-a3b",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Topic: {topic}"}
            ],
            temperature=0.7,
            top_p=0.95,
            max_tokens=2500,
            extra_body={"chat_template_kwargs": {"enable_thinking": False}},
        )

        msg = response.choices[0].message
        content = msg.content
        # When reasoning is off, content should hold the reply; some setups still return reasoning_content
        if content is None or (isinstance(content, str) and not content.strip()):
            content = getattr(msg, "reasoning_content", None)
        if content is None:
            finish = getattr(response.choices[0], "finish_reason", None)
            return {"error": f"API returned no content (finish_reason={finish}). Check NVIDIA_API_KEY and model access at https://build.nvidia.com/"}
        output = (content or "").strip()
        if not output:
            return {"error": "API returned empty content."}

        # Try parsing strict JSON
        try:
            return json.loads(output)
        except json.JSONDecodeError:
            return {"error": output}

    except Exception as e:
        return {"error": str(e)}

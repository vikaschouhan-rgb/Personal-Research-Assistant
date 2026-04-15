import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

from observability.logger import log_event, track_latency

load_dotenv()

client = InferenceClient(
    token=os.getenv("HF_TOKEN")
)


@track_latency
def generate(prompt):

    log_event("LLM_CALL", prompt)

    response = client.chat_completion(
        model="Qwen/Qwen2.5-7B-Instruct",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=300
    )

    return response.choices[0].message.content


def generate_stream(prompt):

    stream = client.chat_completion(
        model="Qwen/Qwen2.5-7B-Instruct",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=300,
        stream=True
    )

    for chunk in stream:

        if chunk.choices[0].delta.content:

            yield chunk.choices[0].delta.content
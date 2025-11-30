from openai import OpenAI
import os

# Read API key from environment variable OPENAI_API_KEY
openai_api_key = os.environ.get("OPENAI_API_KEY")
if not openai_api_key:
    raise RuntimeError("OPENAI_API_KEY environment variable not set; set it to your OpenAI API key")

client = OpenAI(api_key=openai_api_key)  # Pass API key to client

response = client.responses.create(
    model="gpt-5-nano",
    input="Write a one-sentence bedtime story about a unicorn."
)

print(response.output_text)

"""
    py example.py
    Under a silver moon, a gentle unicorn curled beside a quiet meadow and whispered a lullaby of starlight until the world drifted into dream-filled sleep.
"""
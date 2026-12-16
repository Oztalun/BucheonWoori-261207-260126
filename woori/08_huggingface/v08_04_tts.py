import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPEN_AI_TOKEN")
client = OpenAI(
    api_key=API_KEY
)

response = client.audio.speech.create(
    model="tts-1",
    voice="alloy",
    input="안녕하세요."
)

response.write_to_file("output.mp3")
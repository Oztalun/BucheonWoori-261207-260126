import os
from pathlib import Path
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

load_dotenv()
client = InferenceClient(
    provider="deepinfra",
    api_key=os.environ["HF_TOKEN"],
)

# audio is returned as bytes
audio = client.text_to_speech(
    "what are you talking about?",
    model="hexgrad/Kokoro-82M",
)

# 저장 경로
OUTPUT_FILE = Path("./output/test_tts.wav")

# 폴더가 없으면 생성
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

# 음성 데이터 저장
OUTPUT_FILE.write_bytes(audio)

print(f"음성 파일 저장 완료: {OUTPUT_FILE}")
import os
from dotenv import load_dotenv

load_dotenv()

FIGMA_TOKEN = os.getenv("FIGMA_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
FIGMA_FILE_URL = os.getenv("FIGMA_FILE_URL")

if not FIGMA_TOKEN:
    raise ValueError("FIGMA_TOKEN missing")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY missing")

if not FIGMA_FILE_URL:
    raise ValueError("FIGMA_FILE_URL missing")

import re
import requests
import urllib.parse
from typing import Dict, Any
from app.config import FIGMA_TOKEN


def extract_file_key(figma_url: str) -> str:
    match = re.search(r"figma\.com\/(?:file|design)\/([a-zA-Z0-9]+)", figma_url)
    if not match:
        raise ValueError("Invalid Figma file URL")
    return match.group(1)


def extract_node_id(figma_url: str) -> str:
    match = re.search(r"node-id=([^&]+)", figma_url)
    if not match:
        raise ValueError("No node-id found in URL")

    encoded_node_id = match.group(1)
    return urllib.parse.unquote(encoded_node_id)


def fetch_single_node(file_key: str, node_id: str) -> Dict[str, Any]:
    headers = {"X-Figma-Token": FIGMA_TOKEN}

    url = f"https://api.figma.com/v1/files/{file_key}/nodes?ids={node_id}"

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        raise Exception(f"Figma API error: {response.status_code} - {response.text}")

    return response.json()

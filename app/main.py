import webbrowser
from pathlib import Path
from app.config import FIGMA_FILE_URL

from app.figma_client import (
    extract_file_key,
    extract_node_id,
    fetch_single_node
)
from app.story_generator import generate_stories


def write_html(content: str, filename: str = "output.html") -> None:
    html_template = f"""
    <html>
    <head>
        <title>Figma Story Output</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 40px;
                line-height: 1.6;
            }}
            h1 {{
                color: #333;
            }}
            pre {{
                white-space: pre-wrap;
                font-family: inherit;
            }}
        </style>
    </head>
    <body>
        <h1>Generated User Story</h1>
        <pre>{content}</pre>
    </body>
    </html>
    """

    with open(filename, "w") as f:
        f.write(html_template)

    print(f"\nOutput written to {filename}\n")

    # Auto open in browser
    webbrowser.open(filename)


def main():
    file_key = extract_file_key(FIGMA_FILE_URL)
    node_id = extract_node_id(FIGMA_FILE_URL)

    node_data = fetch_single_node(file_key, node_id)

    stories = generate_stories(node_data)

    write_html(stories)


if __name__ == "__main__":
    main()

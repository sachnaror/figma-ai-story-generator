from typing import Dict
from openai import OpenAI
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)


def generate_stories(node_data: Dict) -> str:
    prompt = f"""
You are a senior product manager.

Based on the following Figma screen JSON, write a concise structured user story document.

Rules:
- Maximum 100 lines
- Be concise and clear
- Cover all visible functionalities inferred from UI
- Infer expected behavior even if not explicitly defined
- Do NOT include API or Backend Considerations section

Structure the output exactly in this format:

1. Screen Name
2. Feature Summary (3-5 lines)
3. User Stories
   - As a ...
   - I want to ...
   - So that ...
4. Acceptance Criteria (Given / When / Then)
5. Validation Rules
6. Edge Cases
7. Non Functional Requirements

Here is the Figma node JSON:
{node_data}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a structured and concise product manager."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=1200
    )

    return response.choices[0].message.content

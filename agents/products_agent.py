from agents.base_agent import BaseAgent
from utils.json_parser import safe_json_loads

class ProductsAgent(BaseAgent):

    def run(self, text_chunks):
        prompt = f"""
You are a marketing expert and product analyst.

STRICT RULES:
- Output ONLY valid JSON
- No explanation
- No markdown
- Must be parsable

TASK:
For each product, generate:
1. Product name
2. Key features
3. A short marketing post content (2-3 sentences)
4. Maximum 3 short captions (engaging, social-media ready)

Return format:
[
  {{
    "name": "...",
    "features": ["...", "..."],
    "post_content": "...",
    "captions": ["...", "...", "..."]
  }}
]

Text:
{text_chunks[0]}
"""
        result = self.run_prompt(prompt)
        return safe_json_loads(result)
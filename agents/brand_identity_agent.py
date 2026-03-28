import json
from agents.base_agent import BaseAgent
from utils.json_parser import safe_json_loads

class BrandIdentityAgent(BaseAgent):

    def run(self, text_chunks):
        prompt = f"""
You MUST return ONLY valid JSON. No explanation.

{{
  "brand_name": "...",
  "mission": "...",
  "usp": ["...", "..."]
}}

Text:
{text_chunks[0]}
"""
        result = self.run_prompt(prompt)
        return safe_json_loads(result)
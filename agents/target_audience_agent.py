from agents.base_agent import BaseAgent
from utils.json_parser import safe_json_loads

class TargetAudienceAgent(BaseAgent):

    def run(self, text_chunks, context=None):
        prompt = f"""
You are a marketing analyst.

STRICT RULES:
- Output ONLY valid JSON
- No explanation
- No markdown
- Must be parsable

Return:
{{
  "age_group": "...",
  "customer_type": ["...", "..."],
  "geographic_focus": ["...", "..."]
}}

Text:
{text_chunks[0]}
"""
        result = self.run_prompt(prompt)
        return safe_json_loads(result)
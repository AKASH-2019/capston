from tools.scraper import web_scraper
from tools.chunker import chunk_text
from tools.validator import validate

from agents.brand_identity_agent import BrandIdentityAgent
from agents.target_audience_agent import TargetAudienceAgent
from agents.products_agent import ProductsAgent
from agents.tone_agent import ToneAgent


class BrandAnalysisAgent:

    def __init__(self):
        self.identity_agent = BrandIdentityAgent()
        self.audience_agent = TargetAudienceAgent()
        self.products_agent = ProductsAgent()
        self.tone_agent = ToneAgent()

    def run(self, url: str):

        # Step 1: Scrape
        text = web_scraper(url)

        # Step 2: Chunk
        chunks = chunk_text(text)

        # Step 3: Agents
        brand_identity = self.identity_agent.run(chunks)
        target_audience = self.audience_agent.run(chunks, brand_identity)
        products = self.products_agent.run(chunks)
        tone = self.tone_agent.run(chunks, brand_identity)

        # Step 4: Aggregate
        result = {
            "brand_identity": brand_identity,
            "target_audience": target_audience,
            "products_services": products,
            "brand_tone": tone
        }

        # Step 5: Validate
        return validate(result)
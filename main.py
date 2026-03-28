from agents.main_agent import BrandAnalysisAgent
import json

if __name__ == "__main__":
    agent = BrandAnalysisAgent() 

    # url = "https://mimicorner.com/"
    url = "https://www.wafilife.com/"
    result = agent.run(url)

    print(json.dumps(result, indent=2))

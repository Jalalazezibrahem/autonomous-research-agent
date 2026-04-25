import os
from openai import OpenAI
from utils import config, logger
from tools.web_search import search_web
from tools.summarizer import summarize_text

client = OpenAI(
    api_key=config['api']['openrouter_key'],
    base_url=config['api']['base_url'],
)

MODEL = config['api']['model']


class ResearchAgent:
    def __init__(self):
        logger.info("ResearchAgent initialized")

    def plan(self, query: str):
        logger.info(f"Planning for query: {query}")
        prompt = f"""
You are a search query planner.

Create exactly 5 short web search queries for this research question.

Research question:
{query}

Rules:
- Return exactly 5 lines
- One query per line
- No numbering
- No bullets
- No explanations
- Each query must be under 10 words
- Each query should search from a different angle

Example:
AI agents trends 2026
autonomous AI agents enterprise
multi agent systems 2026
AI agent market report
agentic AI research papers

Now return the 5 queries:
"""

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "user", "content": prompt}
                ],
            )

            plan_text = response.choices[0].message.content
            logger.info("Planning completed successfully")

        except Exception as e:
            logger.error(f"Planner Error: {e}")
            logger.info("Using fallback queries")

            return [
                query,
                f"{query} latest trends",
                f"{query} industry report",
                f"{query} research papers",
                f"{query} examples",
            ]

        steps = []

        for line in plan_text.split("\n"):
            line = line.strip()
            line = line.lstrip("0123456789. )-•")
            if line:
                steps.append(line)

        if len(steps) < 5:
            logger.warning("Insufficient queries from model, using fallback")
            steps = [
                query,
                f"{query} latest trends",
                f"{query} industry report",
                f"{query} research papers",
                f"{query} examples",
            ]

        return steps[:5]

    def run(self, query: str):
        logger.info(f"Starting research for: {query}")
        print("\n[1] Planning...")
        steps = self.plan(query)

        print("\nSearch Queries:")
        for i, step in enumerate(steps, 1):
            print(f"{i}. {step}")

        print("\n[2] Searching...")

        all_results = []

        for step in steps:
            logger.info(f"Searching: {step}")
            print(f"Searching: {step}")
            try:
                results = search_web(step)
                all_results.extend(results)
            except Exception as e:
                logger.error(f"Search failed for {step}: {e}")

        print(f"\nCollected {len(all_results)} results")

        if not all_results:
            logger.warning("No results collected")
            return """
No web results were collected.

Possible causes:
- Search package issue
- Internet/network issue
- Search engine blocked the request
- Query too specific
"""

        print("\n[3] Summarizing...")

        try:
            final_answer = summarize_text(query, all_results)
            logger.info("Research completed successfully")
            return final_answer
        except Exception as e:
            logger.error(f"Summarization failed: {e}")
            return f"Summarization failed: {e}"
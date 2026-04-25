import os
from openai import OpenAI
from utils import config, logger

from tools.web_reader import read_webpage
from tools.web_search import search_web

client = OpenAI(
    api_key=config['api']['openrouter_key'],
    base_url=config['api']['base_url'],
)

MODEL = config['api']['model']


class ResearchAgentV2:
    def __init__(self):
        self.memory = []
        logger.info("ResearchAgentV2 initialized")

    def think(self, query, context):
        logger.info(f"Thinking for query: {query}")
        prompt = f"""
You are an autonomous research agent.

Your goal is to answer the user's research question by searching the web.

Question:
{query}

Context so far:
{context}

Choose the next action.

Return exactly one line in one of these formats:

Action: SEARCH: short search query
Action: FINAL

Rules:
- If context is empty, search.
- If context is weak, search again with a different angle.
- If you have enough useful evidence, return FINAL.
- Do not explain.
"""

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}],
            )

            content = response.choices[0].message.content

            if not content:
                logger.warning("Model returned empty response")
                return "Action: SEARCH: AI agents 2026 trends"

            content = content.strip().split("\n")[0]
            return content

        except Exception as e:
            logger.error(f"Think Error: {e}")
            return "Action: SEARCH: AI agents 2026 trends"

    def build_final_answer(self, query, context):
        logger.info("Building final answer")
        prompt = f"""
You are a research summarizer.

Answer the question using only the context below.

Question:
{query}

Context:
{context}

Rules:
- Use bullet points
- Mention sources when available
- Do not invent facts
- If evidence is weak, say so clearly
"""

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}],
            )

            content = response.choices[0].message.content

            if not content:
                return "Final answer failed: model returned empty response."

            return content.strip()

        except Exception as e:
            logger.error(f"Final answer failed: {e}")
            return f"Final answer failed: {e}"

    def run(self, query):
        logger.info(f"Starting V2 research for: {query}")
        context = ""
        steps = 0

        blocked_domains = config['search']['blocked_domains']

        while steps < 5:
            print(f"\n[Step {steps + 1}] Thinking...")

            decision = self.think(query, context)
            print("Decision:", decision)

            if "FINAL" in decision:
                print("\nAgent decided to stop.")
                break

            if "SEARCH:" in decision:
                search_query = decision.split("SEARCH:")[-1].strip()

                if not search_query:
                    search_query = query

                print(f"Searching: {search_query}")

                try:
                    results = search_web(search_query)
                except Exception as e:
                    logger.error(f"Search Failed: {e}")
                    results = []

                if not results:
                    print("[Observation] No results found.")
                    context += f"\nSearch failed or returned no results for: {search_query}\n"

                else:
                    print(f"[Observation] Found {len(results)} results.")

                    read_count = 0

                    for result in results[:5]:
                        title = result.get("title", "")
                        href = result.get("href", "")

                        if not href:
                            continue

                        if any(domain in href.lower() for domain in blocked_domains):
                            print(f"Skipping blocked source: {href}")
                            continue

                        print(f"Reading: {href}")

                        page_text = read_webpage(href)

                        if not page_text:
                            print("No readable content found.")
                            continue

                        context += f"""
Title: {title}
Source: {href}
Content:
{page_text}
---
"""

                        read_count += 1

                        if read_count >= 2:
                            break

                    if read_count == 0:
                        context += f"\nSearch found results, but no readable pages for: {search_query}\n"

            else:
                print("[Decision Error] Invalid action format.")
                context += "\nInvalid model action. Searching default query.\n"

            steps += 1

        print("\n[Final] Summarizing collected context...")

        final_answer = self.build_final_answer(query, context)

        return final_answer
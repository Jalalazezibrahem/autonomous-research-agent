from openai import OpenAI
from utils import config, logger

client = OpenAI(
    api_key=config['api']['openrouter_key'],
    base_url=config['api']['base_url'],
)

MODEL = config['api']['model']


def summarize_text(query, results):
    logger.info(f"Summarizing {len(results)} results for query: {query}")
    content = ""

    for r in results[:15]:
        content += f"""
Title: {r.get("title", "")}
Content: {r.get("body", "")}
Source: {r.get("href", "")}
---
"""

    prompt = f"""
You are a research assistant.

Answer the question using ONLY the provided search results.

Question:
{query}

Search results:
{content}

Rules:
- If the results are weak, say that clearly
- Use bullet points
- Include source links
- Do not invent information
"""

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "user", "content": prompt}
            ],
        )

        logger.info("Summarization completed")
        return response.choices[0].message.content

    except Exception as e:
        logger.error(f"Summarizer failed: {e}")
        return f"""
Summarizer failed.

Error:
{e}

But search results were collected successfully.
"""
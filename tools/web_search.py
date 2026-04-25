from ddgs import DDGS
from utils import config, logger


def search_web(query, max_results=None):
    if max_results is None:
        max_results = config['search']['max_results']

    logger.info(f"Searching web for: {query}, max_results: {max_results}")
    results = []

    try:
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=max_results):
                results.append({
                    "title": r.get("title", ""),
                    "href": r.get("href", ""),
                    "body": r.get("body", ""),
                })

        logger.info(f"Found {len(results)} results")
    except Exception as e:
        logger.error(f"Search Error: {e}")

    return results
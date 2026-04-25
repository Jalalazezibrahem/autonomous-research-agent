import requests
from bs4 import BeautifulSoup
from utils import config, logger


def read_webpage(url, max_chars=None):
    if max_chars is None:
        max_chars = config['reader']['max_chars']

    timeout = config['reader']['timeout']
    blocked_domains = config['search']['blocked_domains']

    logger.info(f"Reading webpage: {url}")

    # Check blocked domains
    for domain in blocked_domains:
        if domain in url.lower():
            logger.warning(f"Blocked domain: {domain} in {url}")
            return ""

    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers, timeout=timeout)

        if response.status_code != 200:
            logger.error(f"HTTP {response.status_code} for {url}")
            return ""

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove unwanted elements
        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.extract()

        text = soup.get_text(separator="\n")

        # Clean text
        lines = [line.strip() for line in text.split("\n")]
        text = "\n".join(line for line in lines if line)

        result = text[:max_chars]
        logger.info(f"Read {len(result)} characters from {url}")
        return result

    except Exception as e:
        logger.error(f"Reader Error for {url}: {e}")
        return ""
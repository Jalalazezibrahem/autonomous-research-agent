from tools.web_search import search_web
from tools.web_reader import read_webpage
from utils import config, logger


class ToolRegistry:
    def __init__(self):
        self.tools = {
            "search_web": {
                "name": "search_web",
                "description": "Search the web for recent information.",
                "function": self.search_web_tool,
            },
            "read_webpage": {
                "name": "read_webpage",
                "description": "Read the text content of a webpage URL.",
                "function": self.read_webpage_tool,
            },
        }
        logger.info("ToolRegistry initialized")

    def list_tools(self):
        descriptions = []

        for tool in self.tools.values():
            descriptions.append(
                f"- {tool['name']}: {tool['description']}"
            )

        return "\n".join(descriptions)

    def run_tool(self, tool_name, tool_input):
        logger.info(f"Running tool: {tool_name} with input: {tool_input}")
        if tool_name not in self.tools:
            logger.error(f"Unknown tool: {tool_name}")
            return f"Tool not found: {tool_name}"

        try:
            result = self.tools[tool_name]["function"](tool_input)
            logger.info(f"Tool {tool_name} completed successfully")
            return result
        except Exception as e:
            logger.error(f"Tool {tool_name} failed: {e}")
            return f"Tool failed: {e}"

    def search_web_tool(self, query):
        results = search_web(query)

        if not results:
            return "No search results found."

        output = ""

        for i, r in enumerate(results[:5], 1):
            output += f"""
Result {i}
Title: {r.get("title", "")}
URL: {r.get("href", "")}
Snippet: {r.get("body", "")}
---
"""

        return output

    def read_webpage_tool(self, url):
        text = read_webpage(url)

        if not text:
            return "Could not read webpage."

        return text[:3000]
import os
from openai import OpenAI
from utils import config, logger

from tools.tool_registry import ToolRegistry

client = OpenAI(
    api_key=config['api']['openrouter_key'],
    base_url=config['api']['base_url'],
)

MODEL = config['api']['model']


class ResearchAgentV3:
    def __init__(self):
        self.tool_registry = ToolRegistry()
        self.context = ""
        logger.info("ResearchAgentV3 initialized")

    def think(self, query):
        logger.info(f"V3 thinking for query: {query}")
        tools_description = self.tool_registry.list_tools()

        prompt = f"""
You are an autonomous AI research agent.

Your goal: answer the user's question using tools.

Available tools:
{tools_description}

Context so far:
{self.context}

User question:
{query}

Decide next step.

Return EXACTLY in this format:

Thought: ...
Tool: tool_name
Input: tool_input

OR

Thought: ...
Final: answer

Rules:
- Always think before acting
- Use only ONE tool per step
- Never return multiple Tool lines
- If using a tool, return exactly:
Thought: ...
Tool: tool_name
Input: tool_input
- If answering finally, return exactly:
Thought: ...
Final: detailed answer with bullet points and sources
- Do not give a final answer until you have read at least 2 web pages
- Do not explain outside the format
"""

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}],
            )

            content = response.choices[0].message.content

            if not content:
                return None

            return content.strip()

        except Exception as e:
            logger.error(f"V3 Think Error: {e}")
            return None

    def parse_action(self, text):
        lines = text.split("\n")

        if "Final:" in text:
            return {
                "type": "final",
                "content": text.split("Final:")[-1].strip()
            }

        tool = None
        tool_input = None

        for line in lines:
            line = line.strip()

            if line.startswith("Tool:") and tool is None:
                tool = line.replace("Tool:", "").strip()

            if line.startswith("Input:") and tool_input is None:
                tool_input = line.replace("Input:", "").strip()

        if tool and tool_input:
            return {
                "type": "tool",
                "tool": tool,
                "input": tool_input
            }

        return None

    def run(self, query):
        logger.info(f"Starting V3 research for: {query}")
        for step in range(6):
            print(f"\n[Step {step+1}] Thinking...")

            decision = self.think(query)

            if not decision:
                print("No decision, stopping.")
                break

            print(decision)

            action = self.parse_action(decision)

            if not action:
                print("Could not parse action.")
                break

            if action["type"] == "final":
                print("\nAgent finished.")
                return action["content"]

            if action["type"] == "tool":
                tool_name = action["tool"]
                tool_input = action["input"]

                print(f"\nUsing tool: {tool_name}")
                print(f"Input: {tool_input}")

                try:
                    result = self.tool_registry.run_tool(tool_name, tool_input)
                except Exception as e:
                    logger.error(f"Tool failed: {tool_name} - {e}")
                    result = f"Tool failed: {e}"

                print("\n[Observation]")
                print(result[:500])

                self.context += f"""
Tool: {tool_name}
Input: {tool_input}
Output:
{result}
---
"""

        return "Agent stopped without final answer."
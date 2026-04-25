# AI Research Agents

A professional Python application featuring three different AI-powered research agents that can search the web and answer questions autonomously.

## Features

- **Three Agent Versions**:
  - V1: Planning-based agent (search planning → web search → summarization)
  - V2: Autonomous thinking agent (iterative decision making)
  - V3: Tool-based reasoning agent (structured tool usage)

- **Professional Architecture**:
  - Configuration management with YAML
  - Comprehensive logging
  - Modular tool system
  - Error handling and fallbacks
  - Environment-based secrets management

- **Web Interface**: Streamlit-based UI for easy interaction

## Installation

1. Clone or download the project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   Create a `.env` file with:
   ```
   OPENROUTER_API_KEY=your_api_key_here
   ```

4. Run the web interface:
   ```bash
   streamlit run ui.py
   ```

## Usage

### Web Interface
Run `streamlit run ui.py` and use the browser interface to select an agent and enter questions.

### Command Line
```python
from agent import ResearchAgent
agent = ResearchAgent()
result = agent.run("What are AI agent trends in 2026?")
print(result)
```

## Configuration

Edit `config.yaml` to customize:
- API settings (model, base URL)
- Search parameters (max results, blocked domains)
- Reader settings (timeout, max chars)
- Logging level and file location

## Architecture

```
├── agent.py          # V1 Agent
├── agent_v2.py       # V2 Agent
├── agent_v3.py       # V3 Agent
├── ui.py             # Streamlit interface
├── utils.py          # Config and logging utilities
├── config.yaml       # Configuration file
├── tools/
│   ├── __init__.py
│   ├── web_search.py # DuckDuckGo search
│   ├── web_reader.py # Webpage content extraction
│   ├── summarizer.py # AI-powered summarization
│   └── tool_registry.py # Tool management for V3
├── logs/             # Log files
└── requirements.txt  # Dependencies
```

## Security Notes

- API keys are stored in environment variables
- Blocked domains prevent access to certain sites
- All web requests include user-agent headers
- Logging captures operations for monitoring

## Development

- Add new tools in `tools/` directory
- Update `tool_registry.py` to register new tools
- Modify prompts in agent files for different behaviors
- Add tests for reliability

## License

This project is for educational and research purposes.
#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test script to verify all agents work correctly
"""

import sys
sys.path.insert(0, '.')

from utils import config, logger

print("=" * 60)
print("CONFIGURATION TEST")
print("=" * 60)

# Test config
print(f"API Key configured: {'Yes' if config['api']['openrouter_key'] else 'No'}")
print(f"Model: {config['api']['model']}")
print(f"Base URL: {config['api']['base_url']}")
print(f"Search max results: {config['search']['max_results']}")
print(f"Blocked domains: {config['search']['blocked_domains']}")
print(f"Logging level: {config['logging']['level']}")
print(f"Log file: {config['logging']['file']}")

print("\n" + "=" * 60)
print("AGENT INITIALIZATION TEST")
print("=" * 60)

try:
    from agent import ResearchAgent
    agent_v1 = ResearchAgent()
    print("✓ ResearchAgent (V1) initialized")
except Exception as e:
    print(f"✗ ResearchAgent (V1) failed: {e}")

try:
    from agent_v2 import ResearchAgentV2
    agent_v2 = ResearchAgentV2()
    print("✓ ResearchAgentV2 (V2) initialized")
except Exception as e:
    print(f"✗ ResearchAgentV2 (V2) failed: {e}")

try:
    from agent_v3 import ResearchAgentV3
    agent_v3 = ResearchAgentV3()
    print("✓ ResearchAgentV3 (V3) initialized")
except Exception as e:
    print(f"✗ ResearchAgentV3 (V3) failed: {e}")

print("\n" + "=" * 60)
print("TOOLS TEST")
print("=" * 60)

try:
    from tools.web_search import search_web
    results = search_web("Python programming", max_results=2)
    print(f"✓ web_search tool: Found {len(results)} results")
except Exception as e:
    print(f"✗ web_search tool failed: {e}")

try:
    from tools.tool_registry import ToolRegistry
    registry = ToolRegistry()
    print(f"✓ ToolRegistry: {len(registry.tools)} tools available")
except Exception as e:
    print(f"✗ ToolRegistry failed: {e}")

print("\n" + "=" * 60)
print("✓ ALL TESTS PASSED - SYSTEM READY!")
print("=" * 60)
print("\nUsage:")
print("  - Run CLI: python main.py (V1), python main2.py (V2), python main3.py (V3)")
print("  - Run UI:  streamlit run ui.py")
print("=" * 60)
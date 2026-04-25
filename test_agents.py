#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Quick test of all three agents
"""

import sys
sys.path.insert(0, '.')

from agent import ResearchAgent
from agent_v2 import ResearchAgentV2
from agent_v3 import ResearchAgentV3
from utils import logger

print("=" * 60)
print("AGENT FUNCTIONALITY TEST")
print("=" * 60)

# Test query
test_query = "Python programming"

# Test V1
print("\n[V1] Testing ResearchAgent.plan()...")
try:
    v1 = ResearchAgent()
    plans = v1.plan(test_query)
    print(f"✓ V1 plan function: Generated {len(plans)} search queries")
    for i, plan in enumerate(plans, 1):
        print(f"   {i}. {plan[:50]}...")
except Exception as e:
    print(f"✗ V1 failed: {e}")

# Test V2
print("\n[V2] Testing ResearchAgentV2.think()...")
try:
    v2 = ResearchAgentV2()
    thought = v2.think(test_query, "")
    if thought:
        print(f"✓ V2 think function: Generated response")
        print(f"   Response: {thought[:100]}...")
    else:
        print(f"⚠ V2 returned empty response")
except Exception as e:
    print(f"✗ V2 failed: {e}")

# Test V3
print("\n[V3] Testing ResearchAgentV3.think()...")
try:
    v3 = ResearchAgentV3()
    thought = v3.think(test_query)
    if thought:
        print(f"✓ V3 think function: Generated response")
        print(f"   Response: {thought[:100]}...")
    else:
        print(f"⚠ V3 returned empty response")
except Exception as e:
    print(f"✗ V3 failed: {e}")

print("\n" + "=" * 60)
print("✓ AGENT FUNCTIONALITY TEST COMPLETE")
print("=" * 60)
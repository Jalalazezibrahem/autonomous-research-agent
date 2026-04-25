import sys
sys.path.insert(0, '.')

# Test all imports
modules_test = [
    ("agent", "from agent import ResearchAgent"),
    ("agent_v2", "from agent_v2 import ResearchAgentV2"),
    ("agent_v3", "from agent_v3 import ResearchAgentV3"),
    ("utils", "from utils import config, logger"),
    ("tools/web_search", "from tools.web_search import search_web"),
    ("tools/web_reader", "from tools.web_reader import read_webpage"),
    ("tools/summarizer", "from tools.summarizer import summarize_text"),
    ("tools/tool_registry", "from tools.tool_registry import ToolRegistry"),
]

print("=" * 50)
print("MODULE IMPORT TEST")
print("=" * 50)

all_ok = True
for module_name, import_statement in modules_test:
    try:
        exec(import_statement)
        print(f"✓ {module_name}")
    except Exception as e:
        print(f"✗ {module_name}: {str(e)[:100]}")
        all_ok = False

print("=" * 50)
if all_ok:
    print("✓ ALL MODULES IMPORT SUCCESSFULLY!")
else:
    print("✗ SOME MODULES HAVE ERRORS")
print("=" * 50)
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from multi_agent_research_workbench.agents import ResearchWorkbench


def test_run_adds_memory_entry():
    kb = [{"title": "rag", "text": "RAG evaluation supports benchmarking and quality analysis."}]
    workbench = ResearchWorkbench(knowledge_base=kb)
    result = workbench.run("Explain RAG evaluation")
    assert result["memory"]

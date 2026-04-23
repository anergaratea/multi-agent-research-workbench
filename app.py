from pathlib import Path
import sys

import gradio as gr
import pandas as pd

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from multi_agent_research_workbench.agents import ResearchWorkbench


KB_DIR = ROOT / "data" / "knowledge_base"
workbench = ResearchWorkbench.from_folder(KB_DIR)


def run_workbench(objective: str):
    result = workbench.run(objective)
    trace = pd.DataFrame(result["trace"])
    memory = pd.DataFrame(result["memory"])
    return result["final_answer"], trace, memory


with gr.Blocks(title="Multi-Agent Research Workbench") as demo:
    gr.Markdown(
        """
        # Multi-Agent Research Workbench
        Explore a transparent multi-agent workflow for research-style tasks.
        """
    )
    objective = gr.Textbox(
        label="Objective",
        value="Compare how RAG evaluation and agent observability support enterprise AI adoption.",
        lines=3,
    )
    run_button = gr.Button("Run Workflow", variant="primary")
    final_answer = gr.Textbox(label="Final Answer", lines=10)
    trace_output = gr.Dataframe(label="Agent Trace")
    memory_output = gr.Dataframe(label="Session Memory")
    run_button.click(run_workbench, inputs=[objective], outputs=[final_answer, trace_output, memory_output])


if __name__ == "__main__":
    demo.launch()

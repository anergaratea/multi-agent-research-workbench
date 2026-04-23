from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import re


WORD_RE = re.compile(r"\w+")


def tokenize(text: str) -> set[str]:
    return set(WORD_RE.findall(text.lower()))


@dataclass
class ResearchWorkbench:
    knowledge_base: list[dict]
    memory: list[dict] = field(default_factory=list)

    @classmethod
    def from_folder(cls, folder: Path) -> "ResearchWorkbench":
        docs = []
        for path in sorted(folder.glob("*.md")):
            docs.append({"title": path.stem.replace("_", " "), "text": path.read_text(encoding="utf-8")})
        return cls(knowledge_base=docs)

    def planner(self, objective: str) -> list[str]:
        parts = [part.strip() for part in re.split(r" and |,|\.", objective) if part.strip()]
        if not parts:
            return [objective.strip()]
        return parts[:3]

    def researcher(self, question: str) -> list[dict]:
        q_tokens = tokenize(question)
        ranked = []
        for doc in self.knowledge_base:
            overlap = len(q_tokens & tokenize(doc["text"]))
            if overlap:
                ranked.append({"title": doc["title"], "evidence": doc["text"], "score": overlap})
        return sorted(ranked, key=lambda item: item["score"], reverse=True)[:2]

    def synthesizer(self, objective: str, evidence_blocks: list[dict]) -> str:
        if not evidence_blocks:
            return f"No grounded evidence found for: {objective}"
        summaries = []
        for block in evidence_blocks:
            first_sentence = block["evidence"].split(".")[0].strip()
            summaries.append(f"{block['title']}: {first_sentence}.")
        return " ".join(summaries)

    def critic(self, answer: str, evidence_blocks: list[dict]) -> dict:
        answer_tokens = tokenize(answer)
        evidence_tokens = set()
        for block in evidence_blocks:
            evidence_tokens |= tokenize(block["evidence"])
        groundedness = round(len(answer_tokens & evidence_tokens) / max(len(answer_tokens), 1), 4)
        return {
            "groundedness": groundedness,
            "coverage": "good" if len(evidence_blocks) >= 2 else "partial",
        }

    def run(self, objective: str) -> dict:
        trace = []
        planned_questions = self.planner(objective)
        trace.append({"agent": "planner", "output": " | ".join(planned_questions)})

        all_evidence = []
        for question in planned_questions:
            evidence = self.researcher(question)
            all_evidence.extend(evidence)
            trace.append(
                {
                    "agent": "researcher",
                    "output": f"{question} -> {[item['title'] for item in evidence]}",
                }
            )

        final_answer = self.synthesizer(objective, all_evidence)
        trace.append({"agent": "synthesizer", "output": final_answer})

        critique = self.critic(final_answer, all_evidence)
        trace.append({"agent": "critic", "output": str(critique)})

        self.memory.append(
            {
                "objective": objective,
                "groundedness": critique["groundedness"],
                "coverage": critique["coverage"],
            }
        )
        return {"final_answer": final_answer, "trace": trace, "memory": self.memory}

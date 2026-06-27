from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def load_lesson(path: Path) -> dict[str, Any]:
    lesson = json.loads(path.read_text(encoding="utf-8"))
    if "questions" not in lesson:
        raise ValueError("Lesson must include questions")
    return lesson


def grade_lesson(lesson: dict[str, Any], answers: list[str]) -> dict[str, Any]:
    questions = lesson["questions"]
    results = []
    correct = 0
    for index, question in enumerate(questions):
        answer = answers[index].strip().upper() if index < len(answers) else ""
        expected = str(question["answer"]).upper()
        is_correct = answer == expected
        correct += 1 if is_correct else 0
        results.append({
            "question": question["prompt"],
            "answer": answer,
            "expected": expected,
            "correct": is_correct,
            "explanation": question.get("explanation", ""),
        })
    return {"title": lesson.get("title", "Untitled lesson"), "score": correct, "total": len(questions), "results": results}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Grade a local security-awareness micro lab.")
    parser.add_argument("lesson", type=Path)
    parser.add_argument("--answers", nargs="*", default=[])
    args = parser.parse_args(argv)
    print(json.dumps(grade_lesson(load_lesson(args.lesson), args.answers), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

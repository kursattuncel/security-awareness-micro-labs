import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from security_awareness_labs.cli import grade_lesson


class AwarenessLabTests(unittest.TestCase):
    def test_grades_answers(self):
        lesson = {"title": "x", "questions": [{"prompt": "q", "answer": "A"}]}
        result = grade_lesson(lesson, ["A"])
        self.assertEqual(result["score"], 1)

    def test_missing_answer_is_incorrect(self):
        lesson = {"questions": [{"prompt": "q", "answer": "B"}]}
        result = grade_lesson(lesson, [])
        self.assertFalse(result["results"][0]["correct"])


if __name__ == "__main__":
    unittest.main()

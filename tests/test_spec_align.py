from __future__ import annotations

import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACT_PATH = ROOT / "contracts" / "spec_align.py"

sys.modules.pop("genlayer", None)
sys.modules["genlayer"] = importlib.import_module("fake_genlayer")
from fake_genlayer import gl, reset_stub  # noqa: E402

spec = importlib.util.spec_from_file_location("spec_align", CONTRACT_PATH)
module = importlib.util.module_from_spec(spec)
sys.modules["spec_align"] = module
assert spec.loader is not None
spec.loader.exec_module(module)
SpecAlign = module.SpecAlign
CONSENSUS_PRINCIPLE = module.CONSENSUS_PRINCIPLE

DOCS = "https://docs.python.org/3.13/whatsnew/3.13.html"
TRUE_CLAIM = "Python 3.13 includes an experimental free-threaded build (PEP 703)."
FALSE_CLAIM = "Python 3.13 permanently removes the GIL with no option to keep it enabled."


def decision_json(verdict: str, **fields: str) -> str:
    return json.dumps({
        "verdict": verdict,
        "source_quote": fields.get("source_quote", "free-threaded build"),
        "rationale": fields.get("rationale", "The fetched text supports this verdict."),
    })


class SpecAlignTests(unittest.TestCase):
    def setUp(self) -> None:
        reset_stub()
        gl.nondet.web.pages = {DOCS: "Python 3.13. What's new. Free-threaded CPython (experimental, PEP 703)."}
        self.contract = SpecAlign()
        self.contract.__init__()

    def test_open_and_adjudicate_stores_consensus(self) -> None:
        self.contract.open_case(TRUE_CLAIM, DOCS)
        gl.nondet.next_prompt_result = decision_json("ALIGNED")
        self.contract.adjudicate("sa-1")
        record = self.contract.get_case("sa-1")
        self.assertEqual(record["status"], "SETTLED")
        self.assertEqual(record["verdict"], "ALIGNED")
        self.assertEqual(record["consensus_principle"], CONSENSUS_PRINCIPLE)

    def test_verdict_from_consensus_not_matrix(self) -> None:
        self.contract.open_case(TRUE_CLAIM, DOCS)
        gl.nondet.next_prompt_result = decision_json("MISALIGNED", rationale="Validators agreed the docs conflict.")
        self.contract.adjudicate("sa-1")
        self.assertEqual(self.contract.get_case("sa-1")["verdict"], "MISALIGNED")

    def test_rejects_bad_inputs(self) -> None:
        with self.assertRaises(Exception):
            self.contract.open_case(TRUE_CLAIM, "http://docs.python.org/x")
        with self.assertRaises(Exception):
            self.contract.open_case("short", DOCS)


if __name__ == "__main__":
    unittest.main()

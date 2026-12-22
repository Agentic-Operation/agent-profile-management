import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LINT = ROOT / "conformance-kit/validators/profile_lint.py"
GOOD = ROOT / "examples/loyalty-agent/profile.json"


def run(doc):
    tmp = Path("/tmp/_profile_case.json")
    tmp.write_text(json.dumps(doc))
    return subprocess.run([sys.executable, str(LINT), str(tmp)], capture_output=True, text=True)


def test_valid_example_passes():
    r = subprocess.run([sys.executable, str(LINT), str(GOOD)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


def test_non_agentic_above_l2_fails():
    doc = json.load(open(GOOD))
    doc["classification"]["agency_class"] = "Non-Agentic AI"
    doc["classification"]["autonomy_level"] = "L4"
    r = run(doc)
    assert r.returncode == 1 and "cannot exceed L2" in r.stderr


def test_high_impact_at_l1_fails():
    doc = json.load(open(GOOD))
    doc["security"]["impact_radius"] = "High"
    doc["classification"]["autonomy_level"] = "L1"
    r = run(doc)
    assert r.returncode == 1 and "structural inconsistency" in r.stderr


def test_bad_skill_id_fails():
    doc = json.load(open(GOOD))
    doc["skills"][0]["id"] = "OASF-3015"
    r = run(doc)
    assert r.returncode == 1 and "bad skill id" in r.stderr


def test_unbound_core_task_fails():
    doc = json.load(open(GOOD))
    doc["core_tasks"].append("Orphan task")
    r = run(doc)
    assert r.returncode == 1 and "no skill bound" in r.stderr


def _non_learning_agentic(doc):
    doc["classification"]["intelligence_class"] = "Utility-Based"
    doc["components"]["learning_module"] = {
        "present": False,
        "justification": "Static utility model; drift assessed quarterly via §10.4 maintenance plan",
    }
    doc.pop("learning_metrics", None)
    return doc


def test_agentic_non_learning_with_justification_passes():
    r = run(_non_learning_agentic(json.load(open(GOOD))))
    assert r.returncode == 0, r.stderr


def test_agentic_missing_reasoning_module_fails():
    doc = json.load(open(GOOD))
    del doc["components"]["reasoning_module"]
    r = run(doc)
    assert r.returncode == 1 and "reasoning_module" in r.stderr


def test_agentic_planning_stub_fails():
    doc = json.load(open(GOOD))
    doc["components"]["planning_module"] = {"present": True}
    r = run(doc)
    assert r.returncode == 1 and "planning_module" in r.stderr and "stub" in r.stderr


def test_learning_module_mcond_required_for_learning_class():
    doc = _non_learning_agentic(json.load(open(GOOD)))
    doc["classification"]["intelligence_class"] = "Learning"
    r = run(doc)
    assert r.returncode == 1 and "[M-cond]" in r.stderr


def test_absent_learning_module_without_justification_fails():
    doc = _non_learning_agentic(json.load(open(GOOD)))
    doc["components"]["learning_module"] = {"present": False}
    r = run(doc)
    assert r.returncode == 1 and "justification" in r.stderr

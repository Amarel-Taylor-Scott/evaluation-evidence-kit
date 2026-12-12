import sys
from graphlib import CycleError
from pathlib import Path
from copy import deepcopy
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check


def test_dependencies_are_acyclic():
    graph = deepcopy(check.read(check.BASE / "policy.json")["dependencies"])
    graph["inventory"].append("report")
    with pytest.raises(CycleError):
        check.order(graph)


def test_lost_upstream_step():
    graph = deepcopy(check.read(check.BASE / "policy.json")["dependencies"])
    del graph["sources"]
    with pytest.raises(ValueError, match="dependency"):
        check.order(graph)


def test_notebook_swap_cannot_pass():
    pairs = check.read(check.BASE / "policy.json")["notebooks"]
    with pytest.raises(ValueError, match="embedded data"):
        check.verify_notebooks(check.BASE, dict(zip(pairs, reversed(pairs.values()))))


def test_release_replays_observations():
    x = check.check()
    assert x["status"] == "passed" and x["nodes"][-1] == "report"
    assert (
        x["selection"]["first"]["requests"] == x["selection"]["after_retry"]["requests"]
    )
    assert x["selection"]["attempts"] > x["selection"]["first"]["requests"]

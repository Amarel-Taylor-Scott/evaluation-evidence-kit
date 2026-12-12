"""Check proposed reports against the recorded question-level outcomes."""

import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "selection"))
import draws


def test_full_pool_matches_replay():
    observed = draws.json.loads((draws.base / draws.plan["input"]).read_bytes())
    r = draws.report()
    assert r["unique_questions"] == observed["questions"]
    for m, row in observed["measured"].items():
        assert r["measured"][m]["equal_set_mean"] == row["mean_per_question"]
        first = draws.report(runs=1)["measured"][m]
        assert first["all_correct"] == row["correct_per_round"][0]


def test_matched_groups_and_overlap():
    report = draws.report(mode=draws.plan["repeat_mode"])
    assert report == draws.report(mode=draws.plan["repeat_mode"], seed=report["seed"])
    mapping = {r["key"]: r["group"] for r in draws.inventory()}
    assert report["appearances"] > report["unique_questions"] and report[
        "unique_questions"
    ] <= len(mapping)
    for batch in report["draws"]:
        assert len({mapping[q] for q in batch}) == report["questions_per_set"]
    a, b = draws.cfg["models"]
    measured = report["measured"]
    for left, right, delta in zip(
        measured[a]["by_set"],
        measured[b]["by_set"],
        report["paired"]["by_set"],
        strict=True,
    ):
        assert draws.Fraction(right) - draws.Fraction(left) == draws.Fraction(delta)


def test_disjoint_guards():
    r = draws.report(mode=draws.plan["repeat_mode"], questions=1, disjoint=True)
    assert r["appearances"] == r["unique_groups"]
    with pytest.raises(ValueError, match="disjoint"):
        draws.report(mode=draws.plan["repeat_mode"], disjoint=True)


def test_no_unobserved_trials_or_invalid_counts():
    with pytest.raises(ValueError, match="unobserved"):
        draws.report(runs=draws.trials.grid["rounds"] + 1)
    with pytest.raises(ValueError, match="positive"):
        draws.report(mode=draws.plan["repeat_mode"], sets=0)
    with pytest.raises(ValueError, match="not enough"):
        draws.report(
            mode=draws.plan["repeat_mode"], questions=len(draws.inventory()) + 1
        )
    with pytest.raises(ValueError, match="sampling options"):
        draws.report(sets=1)

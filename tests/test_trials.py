"""Exercise the replay against actual registered observations only."""

import json
from pathlib import Path
import sys
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "selection"))
import trials


def test_replay_by_question():
    records, retries = trials.read_rounds()
    report = trials.evaluate(records, retries)
    assert report == json.loads((trials.folder / "repeated_results.json").read_bytes())
    for model in report["measured"].values():
        assert model["correct"] == sum(model["correct_per_round"])
        assert (
            model["all_correct"] + model["none_correct"] + model["mixed"]
            == report["questions"]
        )
        assert (
            model["errors"]
            + model["invalid"]
            + model["other_passage"]
            + model["correct"]
            == model["scheduled"]
        )
        assert (
            sum(int(k) * n for k, n in model["questions_by_correct_runs"].items())
            == model["correct"]
        )


def test_missing_observation_rejected():
    records, retries = trials.read_rounds()
    with pytest.raises(ValueError, match="missing scheduled"):
        trials.evaluate(records[1:], retries)


def test_duplicate_observation_rejected():
    records, retries = trials.read_rounds()
    with pytest.raises(ValueError, match="reused observation"):
        trials.evaluate(records + records[:1], retries)


def test_first_attempt_cannot_be_used_as_retry():
    records, retries = trials.read_rounds()
    with pytest.raises(ValueError, match="reused observation"):
        trials.evaluate(records, retries + records[:1])

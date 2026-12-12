"""Replay a reviewed edition and emit a machine-readable decision. Never change the inputs."""

from __future__ import annotations
import argparse
import ast
import csv
import hashlib
import json
import subprocess
import sys
from graphlib import TopologicalSorter
from pathlib import Path

BASE = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_bytes(), object_pairs_hook=unique)


def unique(pairs):
    obj = dict(pairs)
    require(len(pairs) == len(obj), "duplicate key")
    return obj


def require(value, msg):
    if not value:
        raise ValueError(msg)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def order(graph):
    require(
        graph
        and all(
            isinstance(x, list) and len(set(x)) == len(x) and set(x) <= graph.keys()
            for x in graph.values()
        ),
        "unresolved or duplicate dependency",
    )
    return tuple(TopologicalSorter(graph).static_order())


def verify_files(base, policy):
    pins = policy["pins"]
    require(policy["schema_id"] == "evidence_release.v1", "unknown policy")
    require(
        policy["scope"]
        == {"mode": "public_research", "holdout": False, "worker_outcomes": False},
        "invalid scope",
    )
    require(
        set(policy["folders"]) == {"analysis", "evidence", "selection"},
        "unregistered folder",
    )
    actual = set()
    for directory in policy["folders"]:
        folder = base / directory
        require(folder.is_dir() and not folder.is_symlink(), "invalid directory")
        for p in folder.iterdir():
            require(not p.is_symlink(), "indirect artifact")
            if p.name == "__pycache__" and p.is_dir():
                require(
                    all(
                        f.is_file() and not f.is_symlink() and f.suffix == ".pyc"
                        for f in p.iterdir()
                    ),
                    "unknown cache entry",
                )
                continue
            require(p.is_file(), "unregistered folder")
            actual.add(p.relative_to(base).as_posix())
    require(set(pins) == actual, "file set changed")
    for name, h in pins.items():
        require(digest(base / name) == h, "digest mismatch " + name)


def tables(base):
    a = read(base / "evidence/observed_scores.json")
    b = read(base / "evidence/published_pairs.json")
    inv = read(base / "evidence/notebook_inventory.json")
    with (base / "evidence/published_pairs.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    paired = sum(r["bm25_rank"] == r["tfidf_rank"] == "1" for r in rows)
    missed = sum("1" not in (r["bm25_rank"], r["tfidf_rank"]) for r in rows)
    return dict(
        definitions=inv["joined"]["definitions"],
        distinct_authored_prompts=inv["joined"]["unique"],
        observations=a["results"],
        prompts=a["distinct_prompts"],
        both_bands=a["both_bands"],
        varied=a["varied"],
        questions=b["questions"],
        passages=b["answers"],
        both_first=paired,
        neither_first=missed,
    )


def verify_notebooks(base, links):
    require(
        set(links) == {p.name for p in (base / "analysis").glob("*.ipynb")},
        "missing notebook",
    )
    for name, csvname in links.items():
        cells = read(base / "analysis" / name)["cells"]
        frozen = []
        for cell in cells:
            if cell["cell_type"] != "code":
                continue
            require(
                not cell["outputs"] and cell["execution_count"] is None,
                "unreviewed notebook output",
            )
            for node in ast.walk(ast.parse("".join(cell["source"]))):
                if isinstance(node, ast.Assign) and any(
                    isinstance(x, ast.Name) and x.id == "frozen" for x in node.targets
                ):
                    frozen.append(ast.literal_eval(node.value))
        require(
            csvname in {"observed_scores.csv", "published_pairs.csv"}
            and frozen == [(base / "evidence" / csvname).read_bytes()],
            "embedded data mismatch",
        )


def run(base, script, *options):
    return (
        subprocess.check_output(
            [sys.executable, "-B", str(base / script), *options], cwd=base
        )
        .decode()
        .strip()
    )


def check(base=BASE, refresh=False, attachment=None):
    policy = read(base / "policy.json")
    receipt = {
        "release": policy["release"],
        "policy_sha256": digest(base / "policy.json"),
        "nodes": [],
    }

    def inputs():
        flags = []
        if attachment:
            flags += ["--attachment", str(attachment.resolve())]
        if refresh:
            flags += ["--refresh-sources"]
        result = json.loads(run(base, "evidence/verify.py", *flags).splitlines()[-1])
        require(
            result["private_cases"] == result["worker_outcomes"] == 0,
            "unapproved scope",
        )
        if attachment:
            require(
                result.get("observed_scores") == "reproduced",
                "attachment replay missing",
            )
        if refresh:
            require(
                result.get("published_pairs") == "reproduced",
                "live sources not reproduced",
            )
        receipt["source_check"] = result

    def responses():
        flags = ["--check-inputs"] if refresh else []
        measured = json.loads(run(base, "selection/measure.py", *flags))
        require(
            measured == read(base / "selection/results.json"),
            "raw selection replay mismatch",
        )
        require(
            measured["first"]["requests"] + measured["retries"] == measured["attempts"],
            "lost attempts",
        )
        receipt["selection"] = measured
        repeated = json.loads(run(base, "selection/trials.py"))
        require(
            repeated == read(base / "selection/repeated_results.json"),
            "repeated observations do not reproduce",
        )
        receipt["repeated_selection"] = repeated
        fixed = json.loads(run(base, "selection/draws.py"))
        plan = read(base / "selection/sampling_grid.json")
        require(plan["edition"] == policy["release"], "sampling edition drift")
        sample = run(base, "selection/draws.py", "--mode", plan["repeat_mode"])
        require(
            hashlib.sha256((sample + "\n").encode()).hexdigest()
            == policy["sample_report_sha256"],
            "draws changed",
        )
        for key, values in repeated["measured"].items():
            require(
                fixed["measured"][key]["equal_set_mean"] == values["mean_per_question"],
                "fixed score drift",
            )
        receipt["matched_sets"] = {
            k: v for k, v in json.loads(sample).items() if k != "draws"
        }

    def claims():
        summary = tables(base)
        require(summary == policy["counts"], "published counts changed")
        receipt["counts"] = summary

    def report():
        require(
            "counts" in receipt
            and "selection" in receipt
            and "repeated_selection" in receipt
            and "source_check" in receipt,
            "incomplete audit",
        )
        receipt["status"] = "passed"
        receipt["scope"] = policy["scope"]
        receipt["limits"] = (
            "Public measurements only. Permissions, expert judgment and outcomes need separate evidence."
        )

    handlers = dict(
        inventory=lambda: verify_files(base, policy),
        sources=inputs,
        observations=responses,
        analysis=lambda: verify_notebooks(base, policy["notebooks"]),
        claims=claims,
        report=report,
    )
    graph = policy["dependencies"]
    require(set(graph) == set(handlers), "missing or unknown stage")
    required = {
        "inventory": set(),
        "sources": {"inventory"},
        "observations": {"sources"},
        "analysis": {"sources"},
        "claims": {"analysis", "observations"},
        "report": {"claims"},
    }
    require(
        all(required[k] <= set(graph[k]) for k in required),
        "mandatory dependency missing",
    )
    for node in order(graph):
        handlers[node]()
        receipt["nodes"].append(node)
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--attachment",
        type=Path,
        help="Original project ZIP or HTML outside this checkout",
    )
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="Check registered public pages and reconstruct request hashes",
    )
    a = parser.parse_args()
    try:
        print(json.dumps(check(BASE, a.refresh, a.attachment), sort_keys=True))
    except (
        ValueError,
        OSError,
        KeyError,
        TypeError,
        subprocess.CalledProcessError,
    ) as ex:
        print(
            json.dumps(
                {
                    "status": "failed",
                    "reason": str(ex)
                    if isinstance(ex, ValueError)
                    else type(ex).__name__,
                }
            ),
            file=sys.stderr,
        )
        sys.exit(1)

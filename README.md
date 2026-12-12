# Evaluation Evidence Kit

**Can another reviewer reproduce the number in the report?**

This repository shows how to trace a result to an original file, record failed requests and stop a release when the evidence changes. The worked example is [Migrant Worker Protection](https://benchmarks.teleionlabs.com/), part of The Bad Investigator Problem.

[North Star](NORTH_STAR.md) · [Study designs and research](docs/DESIGN_CHOICES.md) · [30 projects compared](docs/FRAMEWORKS.md) · [Maintenance](docs/MAINTENANCE.md)

## Run it offline

With Python 3.11 or newer, run the following from the repository root. No API key, network, model or third-party package is needed for this step.

```sh
python3 check.py | python3 -m json.tool
```

For automation use `python3 check.py` directly. A failed check returns a nonzero exit code. The output names the scope and includes the first attempt as well as retries. A passing result verifies this frozen release. It cannot establish rights, consent, human agreement or real-world benefit.

## What can you check?

| Question | Original observations | Limitation |
|---|---|---|
| [How often did the recorded grade change?](evidence/README.md#response-audit) | 300 scored replies to 94 distinct authored prompts. Grades varied for 50 prompts. | Answers could also change. The grades are historical. |
| [Did search find the paired answer?](analysis/published_pairs.ipynb) | 70 original agency questions, 69 distinct published answers. Both methods put the paired answer first on 35 questions. | Other passages could be relevant. |
| [Did models find it twice?](selection/README.md) | The same 34 US questions in two answer orders. GPT-OSS found the paired answer both times on 24 questions. DeepSeek did so on 28. | This is a subset of the 70 and uses a different answer pool. No inference about worker outcomes follows. |

The [original gpt-oss red team](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/writeups/llm-complicity-in-modern-slavery-from-native-blind) and [DueCare](https://www.kaggle.com/competitions/gemma-4-good-hackathon/writeups/new-writeup-1779103293133) motivated the work. The proposed [worker study](METHOD.md) needs separate permission and professional review.

## What stops a release?

```mermaid
flowchart LR
  inventory[File inventory] --> sources[Source identity]
  sources --> observations[Replay observed choices]
  sources --> analysis[Match notebook data]
  observations --> claims[Recount published claims]
  analysis --> claims
  claims --> report[Scoped receipt]
```

[policy.json](policy.json) defines dependencies, approved digests and counts. [check.py](check.py) runs the graph in dependency order. A missing file, changed digest, unresolved edge, unreviewed data, lost retry or mismatched benchmark result stops the run. [CI](.github/workflows/check.yml) runs on pushes and pull requests. A weekly job also checks the registered public pages. The original report is checked separately from a local copy.

## For maintainers

Read [AGENTS.md](AGENTS.md). The portable [source review skill](.agents/skills/teleion-benchmark-provenance/SKILL.md) governs intake and scoring. The [claims review skill](.agents/skills/teleion-claims-review/SKILL.md) covers notebooks, research, applications and releases. Neither authorizes uploads. The kit includes no private case files and no generators.

[MIT](LICENSE) covers the software and original documentation. Our measurements in the CSV files are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), attributed to Taylor Amarel, Teleion Labs Incorporated. The original publications and third-party material remain subject to their own terms.

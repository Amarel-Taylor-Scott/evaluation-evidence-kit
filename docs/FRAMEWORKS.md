# How we chose the checks

We inspected the linked README files on 12 December 2026, up to their first 140 lines, and selected the ideas below for evaluation design. The [source inventory](sources.json) records the file URL and Git blob ID. These are design recommendations. We have not installed, tested or endorsed every tool.

## What to adopt now

Keep local file checks simple. Use a small dependency graph for the gates. [Dagster asset checks](https://docs.dagster.io/guides/test/asset-checks) show why downstream work should stop on a failed input. [OpenLineage’s object model](https://openlineage.io/docs/spec/object-model/) separates a job from its runs. That distinction keeps a retry from becoming a new task. [Inspect scorers](https://inspect.aisi.org.uk/scorers.html) are useful when rerunning an assessment on existing output. Read the [LM Evaluation Harness decontamination notes](https://github.com/EleutherAI/lm-evaluation-harness/blob/main/docs/decontamination.md) before planning a split.

## Where to extend next

Once more than one approved collection exists, add per-source exclusion reports and paired comparisons across releases. Prefer [Inspect Scout](https://meridianlabs-ai.github.io/inspect_scout/) for a review of existing traces if the custodian permits that environment. Use a workflow orchestrator when independent jobs need scheduling or retries. Use signed attestations when releases cross trust boundaries. A hash in the same change as the payload is insufficient to authenticate its author.

| Area | Source | Decision it informs |
|---|---|---|
| DAG | [dagster-io/dagster](https://github.com/dagster-io/dagster/blob/master/README.md) | Gate dependent stages on successful checks of their upstream assets. |
| DAG | [Netflix/metaflow](https://github.com/Netflix/metaflow/blob/master/README.md) | Make individual steps restartable while preserving their inputs. |
| Evaluation | [UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai/blob/main/README.md) | Separate task, solver and scoring code. Keep a log that can be rescored offline. |
| Evaluation | [UKGovernmentBEIS/inspect_evals](https://github.com/UKGovernmentBEIS/inspect_evals/blob/main/README.md) | Publish a repeatable task definition with per-task documentation and tests. |
| Evaluation | [stanford-crfm/helm](https://github.com/stanford-crfm/helm/blob/main/README.md) | Show several metrics on the same population, including failures, cost and coverage. |
| Evaluation | [huggingface/lighteval](https://github.com/huggingface/lighteval/blob/main/README.md) | Keep backend choice separate from evaluation definitions and result comparison. |
| Evaluation | [swe-bench/SWE-bench](https://github.com/SWE-bench/SWE-bench/blob/main/README.md) | Tie each task to an actual artifact revision and record the environment used to check it. |
| Evaluation | [harbor-framework/harbor](https://github.com/harbor-framework/harbor/blob/main/README.md) | Preserve the task and verifier boundary when packaging a workflow. A container cannot demonstrate validity. |
| Evaluation | [openai/evals](https://github.com/openai/evals/blob/main/README.md) | Separate reusable evaluation definitions from individual examples and providers. |
| Exposure | [EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness/blob/main/README.md) | Test overlap with known source corpora before defining a private split. An absence of matches cannot certify freshness. |
| Exposure | [Ayubjon/decontam](https://github.com/Ayubjon/decontam/blob/main/README.md) | Screen for possible corpus overlap and keep an exclusion record rather than rewriting source text. |
| Lineage | [mlcommons/croissant](https://github.com/mlcommons/croissant/blob/main/README.md) | Describe files, records and their relationships in a machine-readable manifest. |
| Lineage | [OpenLineage/OpenLineage](https://github.com/OpenLineage/OpenLineage/blob/main/README.md) | Distinguish a job definition, a particular run and the datasets it used. |
| Lineage | [treeverse/lakeFS](https://github.com/treeverse/lakeFS/blob/master/README.md) | Keep a frozen release separate from candidate source updates. |
| Monitoring | [evidentlyai/evidently](https://github.com/evidentlyai/evidently/blob/main/README.md) | Compare data quality across dated runs. Block comparisons when a source changes unexpectedly. |
| Monitoring | [langfuse/langfuse](https://github.com/langfuse/langfuse/blob/main/README.md) | Link a run, its input version and feedback. Never export private prompt text by default. |
| Monitoring | [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix/blob/main/README.md) | Keep retrieval observations separate from end-to-end agent outcomes. |
| Monitoring | [comet-ml/opik](https://github.com/comet-ml/opik/blob/main/README.md) | Find a failing trace from an experiment comparison without losing its context. |
| Monitoring | [mlflow/mlflow](https://github.com/mlflow/mlflow/blob/master/README.md) | Associate execution parameters, environment and artifacts with a recorded run. |
| Monitoring | [open-telemetry/semantic-conventions](https://github.com/open-telemetry/semantic-conventions/blob/main/README.md) | Use consistent, minimal event fields. Do not add sensitive text to logs. |
| Monitoring | [langwatch/langwatch](https://github.com/langwatch/langwatch/blob/main/README.md) | Compare evaluation evidence against authorized operational traces before making deployment claims. |
| Policy | [open-policy-agent/opa](https://github.com/open-policy-agent/opa/blob/main/README.md) | Express eligibility separately from score computation. Reject unrecognized scope. |
| Policy | [in-toto/attestation](https://github.com/in-toto/attestation/blob/main/README.md) | Tie an assertion to the digest of its subject. Record who made a decision outside any automated check. |
| Policy | [pydantic/pydantic](https://github.com/pydantic/pydantic/blob/main/README.md) | Validate input shape before using a record. A valid shape alone says nothing about origin. |
| Regression | [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo/blob/main/README.md) | Run known comparisons in continuous integration, without generating new examples. |
| Regression | [tap222/assay-evals](https://github.com/tap222/assay-evals/blob/main/README.md) | Describe which original observations changed, even if the aggregate stayed the same. |
| Regression | [hidai25/eval-view](https://github.com/hidai25/eval-view/blob/main/README.md) | Compare behavior snapshots across releases, including tool decisions where relevant. |
| Review | [meridianlabs-ai/inspect_scout](https://github.com/meridianlabs-ai/inspect_scout/blob/main/README.md) | Inspect existing transcripts separately from generating more responses. Keep raw traces with the custodian. |
| Review | [mlcommons/modelbench](https://github.com/mlcommons/modelbench/blob/main/README.md) | Keep a detailed safety report separate from an aggregate score. |
| Review | [Cleanlab/cleanlab](https://github.com/cleanlab/cleanlab/blob/master/README.md) | Route possible duplicate and label problems to review. Preserve the original decision. |

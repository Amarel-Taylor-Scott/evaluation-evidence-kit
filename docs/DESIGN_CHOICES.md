# Building an evaluation people can check

**Which decision would change if this system were better?** For worker support, a reviewer needs to know what the record shows, which inference is still uncertain and whether a suggested next step could cause harm. The first release can test only a prerequisite and audit earlier grades.

## Choose a structure by the available evidence

| Design | Required material | Defensible measure | Key risk |
|---|---|---|---|
| Offline replay | Original request, recorded reply and grade | Recounts and repeated-grade variation | A historical grade can be wrong. |
| Closed-set retrieval | Original publisher pairs and unchanged passages | Rank, coverage, alternate order, failed calls | Multiple answers can be relevant. |
| Case-file review | Authorized contemporaneous records plus expert reference | Supported claims, unsupported accusations and missing evidence | A later document may leak the outcome. |
| Conversation review | Complete cleared exchange, speaker roles and chronology | Advice at each point, missed requests for information | A replay cannot tell how the other person would react to a new answer. |
| Agent workflow | Permission to observe real tool use, actions and consequential outcomes | Correct completion, reversibility, cost and safety | Task completion can conceal an unsafe action. |
| Field comparison | Approved study, participating professionals, comparable workloads and follow-up | Quality and time with and without assistance | Selection effects, changing work mix and unequal follow-up can dominate. |

Only the first two are demonstrated here. Start with replay and retrieval. Add expert review when the rights and independent reference exist. Use workflow observation only after agreeing on privacy, withdrawal, error handling and handling of unexpected harm.

## Research and design decisions

The table records what each source suggests for this project. The decisions are ours. The linked studies span different domains and publication stages. Code inspection and a literature review cannot substitute for worker or practitioner review.

| Question | Source | Application |
|---|---|---|
| What is the decision? | [Construct validity in LLM benchmarks](https://papers.neurips.cc/paper_files/paper/2025/hash/1967e0fc3aa6cbbace562f5cb8e3954e-Abstract-Datasets_and_Benchmarks_Track.html) | A construct can be poorly represented even when scoring is precise. Write down the user, decision and potential harm before selecting a task. A passage match is a retrieval observation. |
| How were records collected? | [Datasheets for Datasets](https://www.microsoft.com/en-us/research/publication/datasheets-for-datasets/) | Document composition, collection method, intended use, restrictions and gaps for every source. A public report and a cleared interaction have different evidentiary value. |
| Which failure matters? | [HELM](https://crfm.stanford.edu/helm/) | Publish different measures for different failure types. Keep missed risk, unsupported allegations, coverage, latency and expense visible. A single mean can hide failure in a small group. |
| Which retrieval baseline? | [BEIR](https://datasets-benchmarks-proceedings.neurips.cc/paper/2021/hash/65b9eea6e1cc6bb9f0cd2a47751a186f-Abstract-round2.html) | Compare methods on the same candidate pool. Include a simple lexical method. Separate publisher pairing from a broader relevance judgment. Review unjudged passages before inferring that they are wrong. |
| Does information position matter? | [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) | Preserve the wording, change only the order of the original passages and count the pair once. To attribute a change to position, repeat the identical order too. Our two-order result alone cannot show causation. |
| Is the system reliable across attempts? | [τ-bench](https://arxiv.org/abs/2406.12045) | Show how often the same original succeeds under every measured condition. Keep per-run outcomes as well as means. We borrow the reliability question only. Simulated users are outside this protocol. |
| Who evaluates the evaluator? | [MT-Bench and Chatbot Arena](https://proceedings.neurips.cc/paper_files/paper/2023/file/91f18a1287b398d378ef22505bf41832-Paper-Datasets_and_Benchmarks.pdf#page=1) | Keep model grades separate from independent evidence. Require a blinded reference set, inspect ordering effects and report disagreements. A model should never be the sole arbiter of advice quality. |
| Can a benchmark stay fresh? | [LiveBench](https://proceedings.iclr.cc/paper_files/paper/2025/hash/e4a46394ba5378b3f9a186a5b4c650d1-Abstract-Conference.html) | Use dated, versioned collections. Add newly permitted originals and expire exposed ones. Do not turn wording changes into a new test set. |
| Can overlap checks prove privacy? | [Investigating Data Contamination](https://aclanthology.org/2024.naacl-long.482/) | Look for shared or publicly available material before scoring. Record what was searched. Missing matches say little about undisclosed training data. |
| Do results transfer to work? | [METR field experiment](https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf#page=3) | Measure actual time and quality on authorized work. This experiment concerns software development. Its effect size cannot be applied to worker support. |
| Can a grader reward the wrong behavior? | [UTBoost](https://arxiv.org/abs/2506.09289) | Review verdicts against source support and independent references. A weak test can let incorrect outputs pass. Keep disputed outcomes visible. This software example supplies a review question, not worker data. |
| How should an evaluation be audited? | [Agentic benchmark best practices](https://arxiv.org/abs/2507.02825) | Check task specification, implementation and scoring separately. Preserve a path from a published claim to the actual input and a recorded failure. Do not repair a result by changing the question. |
| What can the scale support? | [How to Create a Benchmark](https://arxiv.org/abs/2612.05127) | Document the capability, real decision, scope, baseline and release limitations before scaling. Measure coverage by independent units. Treat this methods paper as a preprint. |
| Where does uncertainty come from? | [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640) | Use matched items when comparing systems. Keep repeated measurements and linked records in the same statistical unit. Do not infer a reliable difference between these models from two aggregate fractions. |
| What local details matter? | [ILO study on recruitment fees](https://www.ilo.org/publications/global-study-recruitment-fees-and-related-costs-second-edition) | Fee definitions and regulatory settings differ. Record the applicable source, time and jurisdiction. A general report does not establish that a specific charge was unlawful. |

## Before interpreting a leaderboard

- Group related matters by event, custodian, shared documents and time. Hold back complete groups. Do not test on a parent after training on its translation. Record known model and provider exposure.
- Freeze eligible originals and the analysis before comparing systems. Give each system the same resources and cases. Keep the retrieval pool, dates, system versions, eligible tools and stopping rule in the receipt. A seed controls a draw, never the content of the evidence.
- Compare only within a common task and population. Keep unsupported statements separate from missed risks. An abstaining system needs both coverage and accuracy among its answers. Count timeouts, declines, invalid responses and retries.
- Preserve failed attempts. Report results before and after retries. Do not quietly turn an infrastructure outage into an agent failure or drop it from the attempted denominator.
- Limit feedback on a private evaluation. Use one development pool and a fresh, independently authorized audit. Reject contaminated data. Report how many items remain and which language, source and time groups are thin.
- Check the consequences of plausible shortcuts on existing records. Examine whether the document ID, position, author, source or presentation predicts the answer. Where the evidence cannot distinguish shortcut use from task skill, say so.
- Keep raw source material with its custodian. An automated check can detect drift or failed arithmetic. Content eligibility, worker benefit, effective consent and permissible disclosure still require independent review.

[Compare 30 open-source projects](FRAMEWORKS.md) · [Maintain a release](MAINTENANCE.md) · [Read the proposed worker study](../METHOD.md)

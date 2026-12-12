# 🔬 AI4AI Stage-Ownership & Improvement-Evidence Audit

> **Frozen companion-survey appendix** for *AI4AI Survey: From Long-Horizon Agents to Recursive Self-Improvement—Definitions, Reliable Horizons, and Open Problems*. This is an evidence-weighted 35-system sample frozen for reproducibility, **not** a prevalence estimate or a weekly rolling feed.

**Frozen:** 2026-08-04 · **Last verified:** 2026-08-13 · **Schema:** 2.0.0

## Headline

| Systems | Goal system-owned | Execution system-owned | Repair system-owned | Feedback system-owned | Matched human evidence |
|:--:|:--:|:--:|:--:|:--:|:--:|
| **35** | **0** | **35** | **23** | **0** | **1** |

## Distribution Summary

### Stage ownership across the 35 audited systems

| Stage | Human (Hum) | Mixed (Mix) | System (Sys) |
|:--|:--:|:--:|:--:|
| **Goal** | 35 | 0 | 0 |
| **Plan** | 3 | 16 | 16 |
| **Execute** | 0 | 0 | 35 |
| **Feedback** | 16 | 19 | 0 |
| **Repair** | 0 | 12 | 23 |

### Improvement evidence coordinates (G / R / H / T)

| Coordinate | Demonstrated (✅) | Tested, not demonstrated (❌) | Not reported / tested (—) |
|:--|:--:|:--:|:--:|
| G — Measured gain vs. fixed predecessor/control | **33** | 1 | 1 |
| R — Retained/compounded gain or capability preservation | **31** | 1 | 3 |
| H — Budget-matched human comparison | **1** | 0 | 34 |
| T — Controlled held-out transfer beyond optimized target | **14** | 1 | 20 |

### Audited target layers

| Editable layer | Systems |
|:--|:--:|
| harness | 9 |
| program/substrate | 8 |
| research process | 7 |
| data/tasks | 5 |
| weights | 4 |
| agent memory (adjacent) | 1 |
| task output (adjacent) | 1 |

## Coding legend

- **Ownership:** Hum = human/design-time artifact, Mix = mixed, Sys = system.
- **Evidence:** G = measured gain, R = retention/compounding, H = budget-matched human comparison, T = controlled held-out transfer.
- ✅ demonstrated · ❌ explicitly tested but not demonstrated · — not reported/tested.
- **R is deliberately broad:** it can denote repeated accepted gains or an explicit capability-preservation test; R alone does not establish cross-generation RSI.

The full operational rules are stored in [`data/closure_audit.json`](data/closure_audit.json). Every row below has a primary-source locator, rationale, source tier, and confidence.

## Full audit

| System | Target | Goal | Plan | Exec | Feedback | Repair | G | R | H | T | Source | Confidence |
|:--|:--|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--|:--:|
| [STaR](https://proceedings.neurips.cc/paper_files/paper/2022/hash/639a9a172c044fbb64175b5fad42e9a5-Abstract-Conference.html) | weights | Hum | Hum | Sys | Hum | Mix | ✅ | ✅ | — | ✅ | peer-reviewed paper | high |
| [Self-Rewarding Language Models](https://proceedings.mlr.press/v235/yuan24d.html) | weights | Hum | Mix | Sys | Mix | Mix | ✅ | ✅ | — | ✅ | peer-reviewed paper | medium |
| [Self-Refine](https://proceedings.neurips.cc/paper_files/paper/2023/hash/91edff07232fb1b55a505a9e9f6c0ff3-Abstract-Conference.html) | task output (adjacent) | Hum | Hum | Sys | Mix | Mix | ✅ | ✅ | — | — | peer-reviewed paper | high |
| [Reflexion](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract.html) | agent memory (adjacent) | Hum | Mix | Sys | Mix | Mix | ✅ | ✅ | — | — | peer-reviewed paper | high |
| [ExpeL](https://ojs.aaai.org/index.php/AAAI/article/view/29936) | harness | Hum | Mix | Sys | Hum | Mix | ✅ | ✅ | — | ✅ | peer-reviewed paper | medium |
| [SPIN](https://proceedings.mlr.press/v235/chen24j.html) | weights | Hum | Hum | Sys | Hum | Mix | ✅ | ✅ | — | — | peer-reviewed paper | medium |
| [SEAL](https://papers.nips.cc/paper_files/paper/2025/file/6b41e04c41726e2a60e456d0a2b961ab-Paper-Conference.pdf) | weights | Hum | Mix | Sys | Hum | Mix | ✅ | ✅ | — | ✅ | peer-reviewed paper | medium |
| [DataEnvGym](https://openreview.net/forum?id=00SnKBGTsz) | data/tasks | Hum | Mix | Sys | Mix | Mix | ✅ | ✅ | — | — | peer-reviewed paper | high |
| [Autodata](https://arxiv.org/abs/2606.25996) | data/tasks | Hum | Mix | Sys | Mix | Mix | ✅ | ✅ | — | ✅ | preprint | high |
| [ASI-Evolve](https://arxiv.org/abs/2603.29640) | research process | Hum | Mix | Sys | Mix | Mix | ✅ | ✅ | — | ✅ | preprint | high |
| [Frontis-MA1](https://arxiv.org/abs/2607.28568) | program/substrate | Hum | Mix | Sys | Hum | Mix | ✅ | ✅ | — | ✅ | technical report | high |
| [STOP](https://openreview.net/forum?id=VMvLRFP5R4) | harness | Hum | Sys | Sys | Hum | Sys | ✅ | ✅ | — | ✅ | peer-reviewed paper | high |
| [Gödel Agent](https://aclanthology.org/2025.acl-long.1354/) | harness | Hum | Sys | Sys | Hum | Sys | ✅ | ✅ | — | — | peer-reviewed paper | high |
| [Automated Design of Agentic Systems](https://proceedings.iclr.cc/paper_files/paper/2025/hash/36b7acf6f6010652b3f2a433774a66fe-Abstract-Conference.html) | harness | Hum | Sys | Sys | Hum | Sys | ✅ | ✅ | — | — | peer-reviewed paper | medium |
| [Darwin Gödel Machine](https://openreview.net/forum?id=pUpzQZTvGY) | harness | Hum | Sys | Sys | Hum | Sys | ✅ | ✅ | — | — | peer-reviewed paper | medium |
| [AlphaEvolve](https://arxiv.org/abs/2506.13131) | program/substrate | Hum | Sys | Sys | Hum | Sys | ✅ | ✅ | — | ✅ | technical report | high |
| [ShinkaEvolve](https://openreview.net/forum?id=lKEdGCoDNC) | program/substrate | Hum | Sys | Sys | Hum | Sys | ✅ | ✅ | — | ✅ | peer-reviewed paper | high |
| [Recursive Harness Self-Improvement](https://arxiv.org/abs/2607.15524) | harness | Hum | Sys | Sys | Mix | Sys | ✅ | ✅ | — | — | preprint | high |
| [Meta-Harness](https://arxiv.org/abs/2603.28052) | harness | Hum | Sys | Sys | Hum | Sys | ✅ | ✅ | — | ✅ | preprint | high |
| [Self-Harness](https://arxiv.org/abs/2606.09498) | harness | Hum | Sys | Sys | Mix | Sys | ✅ | ✅ | — | — | preprint | high |
| [KernelEvolve](https://doi.org/10.1109/ISCA66397.2026.00063) | program/substrate | Hum | Sys | Sys | Mix | Sys | ✅ | ✅ | — | ❌ | peer-reviewed paper | medium |
| [Bilevel Autoresearch](https://arxiv.org/abs/2603.23420) | research process | Hum | Sys | Sys | Hum | Sys | ✅ | — | — | — | preprint | high |
| [AIDE²](https://www.weco.ai/blog/first-evidence-of-recursive-self-improvement) | research process | Hum | Sys | Sys | Hum | Sys | ✅ | ✅ | — | ✅ | first-party report (unrefereed) | low |
| [AIDE](https://arxiv.org/abs/2502.13138) | data/tasks | Hum | Mix | Sys | Hum | Sys | ✅ | ✅ | ✅ | — | preprint | medium |
| [ML-Master](https://arxiv.org/abs/2506.16499) | data/tasks | Hum | Mix | Sys | Hum | Sys | ✅ | ✅ | — | — | preprint | medium |
| [ML-Master 2.0](https://arxiv.org/abs/2601.10402) | data/tasks | Hum | Sys | Sys | Mix | Sys | ✅ | ✅ | — | ✅ | preprint | high |
| [The AI Scientist v1](https://arxiv.org/abs/2408.06292) | research process | Hum | Mix | Sys | Mix | Sys | ✅ | ✅ | — | — | preprint | medium |
| [The AI Scientist-v2](https://arxiv.org/abs/2504.08066) | research process | Hum | Mix | Sys | Mix | Sys | ❌ | — | — | — | preprint | medium |
| [AiScientist](https://arxiv.org/abs/2604.13018) | program/substrate | Hum | Sys | Sys | Mix | Sys | ✅ | ✅ | — | — | preprint | high |
| [FARS](https://arxiv.org/abs/2606.31651) | research process | Hum | Mix | Sys | Mix | Sys | ✅ | ❌ | — | ✅ | preprint | medium |
| [AutoSOTA](https://arxiv.org/abs/2604.05550) | program/substrate | Hum | Mix | Sys | Mix | Sys | ✅ | ✅ | — | — | preprint | high |
| [AgentRxiv](https://arxiv.org/abs/2503.18102) | harness | Hum | Sys | Sys | Mix | Sys | ✅ | ✅ | — | — | preprint | medium |
| [DeepScientist](https://openreview.net/forum?id=cZFgsLq8Gs) | program/substrate | Hum | Sys | Sys | Mix | Mix | ✅ | ✅ | — | — | peer-reviewed paper | high |
| [AI-Researcher](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0d904d300a105809a2114d727851e759-Abstract-Conference.html) | research process | Hum | Mix | Sys | Mix | Sys | — | — | — | — | peer-reviewed paper | high |
| [CodeScientist](https://aclanthology.org/2025.findings-acl.692/) | program/substrate | Hum | Mix | Sys | Mix | Sys | ✅ | ✅ | — | — | peer-reviewed paper | medium |

## Primary-source verification notes

<details markdown="1">
<summary><b>Expand per-system locators and coding rationales (35 systems)</b></summary>

- **#1 [STaR](https://proceedings.neurips.cc/paper_files/paper/2022/hash/639a9a172c044fbb64175b5fad42e9a5-Abstract-Conference.html)** (2022, `weights`, G=✅ · R=✅ · H=— · T=✅, *peer-reviewed paper*, confidence: `high`)
  - **Locator:** Section 3.1; Sections 4.3-4.4; Figures 4-5; Table 1
  - **Rationale:** Generated-rationale training beats direct fine-tuning and compounds across 16 iterations. Humans only rate rationales, whereas fixed-count evaluation on unseen 9- and 10-digit problems demonstrates controlled transfer.
- **#2 [Self-Rewarding Language Models](https://proceedings.mlr.press/v235/yuan24d.html)** (2024, `weights`, G=✅ · R=✅ · H=— · T=✅, *peer-reviewed paper*, confidence: `medium`)
  - **Locator:** Sections 3.2.1-3.2.2; Figures 2 and 4; Tables 1 and 4
  - **Rationale:** M2 and M3 beat their fixed predecessors and improve over successive iterations. Human evaluation is not a matched intervention; held-out preference judging improves without additional judge-training data.
- **#3 [Self-Refine](https://proceedings.neurips.cc/paper_files/paper/2023/hash/91edff07232fb1b55a505a9e9f6c0ff3-Abstract-Conference.html)** (2023, `task output (adjacent)`, G=✅ · R=✅ · H=— · T=—, *peer-reviewed paper*, confidence: `high`)
  - **Locator:** Sections 2-4; Algorithm 1; Table 1; Figure 4
  - **Rationale:** Self-feedback and refinement improve fixed base models, with aggregate gains through multiple refinement rounds. Humans only perform output preference evaluation, and no improved artifact transfers to a held-out task or model.
- **#4 [Reflexion](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract.html)** (2023, `agent memory (adjacent)`, G=✅ · R=✅ · H=— · T=—, *peer-reviewed paper*, confidence: `high`)
  - **Locator:** Section 3; Section 4.1; Figure 3
  - **Rationale:** Reflexion beats ReAct under the same retry setup and cumulative success rises across repeated trials. No matched human arm or transfer of reflective memory between tasks, languages, or models is reported.
- **#5 [ExpeL](https://ojs.aaai.org/index.php/AAAI/article/view/29936)** (2024, `harness`, G=✅ · R=✅ · H=— · T=✅, *peer-reviewed paper*, confidence: `medium`)
  - **Locator:** Sections 5.2 and 5.4-5.6; Tables 1-3; Figure 5
  - **Rationale:** Generated insights improve source tasks and the ExpeL-plus-Reflexion variant compounds gains across retries. Handcrafted insights lack matched authoring budgets; HotpotQA insights transfer unchanged to FEVER.
- **#6 [SPIN](https://proceedings.mlr.press/v235/chen24j.html)** (2024, `weights`, G=✅ · R=✅ · H=— · T=—, *peer-reviewed paper*, confidence: `medium`)
  - **Locator:** Section 6.2; Figure 2; Appendix B.4, Tables 4 and 6
  - **Rationale:** Self-generated-response training beats the SFT predecessor and compounds across four generations. No matched human preference arm or explicit controlled source-to-target transfer protocol is reported.
- **#7 [SEAL](https://papers.nips.cc/paper_files/paper/2025/file/6b41e04c41726e2a60e456d0a2b961ab-Paper-Conference.pdf)** (2025, `weights`, G=✅ · R=✅ · H=— · T=✅, *peer-reviewed paper*, confidence: `medium`)
  - **Locator:** Sections 4.1-4.2 and 5; Table 1; Figures 4 and 6; Appendix A.1
  - **Rationale:** RL-trained self-edits beat untrained and no-adaptation controls, and two ReSTEM rounds compound aggregate gains despite reported prior-task forgetting. Oracle settings are not matched humans; a policy trained on 11 ARC tasks is tested on eight held-out tasks.
- **#8 [DataEnvGym](https://openreview.net/forum?id=00SnKBGTsz)** (2025, `data/tasks`, G=✅ · R=✅ · H=— · T=—, *peer-reviewed paper*, confidence: `high`)
  - **Locator:** Sections 3.1-3.2; Table 2; Figure 5; Appendix F, Table 8
  - **Rationale:** Exposure-matched ablations attribute student gains to generated data, and repeated teaching rounds generally compound performance. Comparators are model variants, and same-task held-out examples do not establish cross-task or cross-model transfer.
- **#9 [Autodata](https://arxiv.org/abs/2606.25996)** (2026, `data/tasks`, G=✅ · R=✅ · H=— · T=✅, *preprint*, confidence: `high`)
  - **Locator:** Sections 3.2.2, 3.3.1, and 4; Tables 4-7; Figures 5-6
  - **Rationale:** Under an equal prompt budget, agentic-data RL beats CoT-data RL; 126 accepted mutants compound pass-rate gains. No matched human data-scientist arm exists, while the trained model improves on the unoptimized OOD Principia benchmark.
- **#10 [ASI-Evolve](https://arxiv.org/abs/2603.29640)** (2026, `research process`, G=✅ · R=✅ · H=— · T=✅, *preprint*, confidence: `high`)
  - **Locator:** Sections 4.1-4.2 and 5.2.1; Tables 1-2; Figure 3
  - **Rationale:** Generated curation strategies improve identically trained models, and evolutionary best scores rise across the run. Historical human discoveries are not matched arms; selected architectures improve aggregate results on six held-out OOD benchmarks.
- **#11 [Frontis-MA1](https://arxiv.org/abs/2607.28568)** (2026, `program/substrate`, G=✅ · R=✅ · H=— · T=✅, *technical report*, confidence: `high`)
  - **Locator:** Sections 6.2, 6.3, and 6.6; Tables 1-2; Figures 10 and 13-14
  - **Rationale:** Post-training and generated program milestones improve fixed-budget MLE performance over multiple accepted generations. Kaggle Human Rank is historical, not matched; NatureBench Lite uses fixed hidden evaluators and a common four-hour budget.
- **#12 [STOP](https://openreview.net/forum?id=VMvLRFP5R4)** (2023, `harness`, G=✅ · R=✅ · H=— · T=✅, *peer-reviewed paper*, confidence: `high`)
  - **Locator:** Sections 4 and 5.1-5.2; Figure 4; Table 1
  - **Rationale:** Generated improvers beat the seed on held-out LPN instances and GPT-4 improves over one to three recursive rounds. No matched expert arm exists; the LPN-optimized improver transfers unchanged to five budget-controlled tasks.
- **#13 [Gödel Agent](https://aclanthology.org/2025.acl-long.1354/)** (2024, `harness`, G=✅ · R=✅ · H=— · T=—, *peer-reviewed paper*, confidence: `high`)
  - **Locator:** Sections 5.2-6.2; Table 1; Appendix F, Figure 6
  - **Rationale:** Self-modified policies beat fixed CoT and repeated updates recover from regressions while improving. Hand-designed agents have unmatched search costs, and optimization is rerun separately for each task rather than transferring one policy.
- **#14 [Automated Design of Agentic Systems](https://proceedings.iclr.cc/paper_files/paper/2025/hash/36b7acf6f6010652b3f2a433774a66fe-Abstract-Conference.html)** (2024, `harness`, G=✅ · R=✅ · H=— · T=—, *peer-reviewed paper*, confidence: `medium`)
  - **Locator:** Sections 4.1-4.3; Tables 1-3; Figure 3; Appendices F-G
  - **Rationale:** Generated agent programs beat fixed designs and best-agent performance rises at multiple search iterations. Neither human design effort nor cross-domain/model transfer is reported under a common call, token, or time budget.
- **#15 [Darwin Gödel Machine](https://openreview.net/forum?id=pUpzQZTvGY)** (2025, `harness`, G=✅ · R=✅ · H=— · T=—, *peer-reviewed paper*, confidence: `medium`)
  - **Locator:** Sections 4.2-4.5; Figures 2-4; Appendix E.1
  - **Rationale:** Evolved lineages improve on SWE-bench and Polyglot, while an edit-capability gate preserves self-modification across iterations. Human baselines are unmatched, and stronger transferred agents use greater inference cost, so controlled T is unreported.
- **#16 [AlphaEvolve](https://arxiv.org/abs/2506.13131)** (2025, `program/substrate`, G=✅ · R=✅ · H=— · T=✅, *technical report*, confidence: `high`)
  - **Locator:** Sections 3.2 and 3.3.1-3.3.4
  - **Rationale:** Generated programs improve production heuristics and pass randomized or proof-based preservation checks through multi-stage evolution. Retrospective human-effort claims are unmatched; unseen workloads and a separate kernel-shape split demonstrate controlled transfer.
- **#17 [ShinkaEvolve](https://openreview.net/forum?id=lKEdGCoDNC)** (2025, `program/substrate`, G=✅ · R=✅ · H=— · T=✅, *peer-reviewed paper*, confidence: `high`)
  - **Locator:** Sections 4.1-4.3; Figures 4-6
  - **Rationale:** Evolved programs beat their initial solutions and optimization traces contain sustained accepted gains. Hand-designed prompts lack matched development budgets; an AIME-2024 artifact is tested on unseen years and models under a ten-query cap.
- **#18 [Recursive Harness Self-Improvement](https://arxiv.org/abs/2607.15524)** (2026, `harness`, G=✅ · R=✅ · H=— · T=—, *preprint*, confidence: `high`)
  - **Locator:** Sections 5.1 and 5.3-5.4; Figures 5 and 7
  - **Rationale:** Harness revisions beat a fixed maximum-effort baseline and improve consistently across H0-H2. No matched human engineer is tested, and a separate harness sequence is optimized for each task and model.
- **#19 [Meta-Harness](https://arxiv.org/abs/2603.28052)** (2026, `harness`, G=✅ · R=✅ · H=— · T=✅, *preprint*, confidence: `high`)
  - **Locator:** Section 4.1; Tables 2 and 5; Appendix A, Figure 4
  - **Rationale:** Generated harnesses beat fixed ACE and the best-so-far curve improves across generations. Human-designed baselines lack matched engineering budgets; one learned harness improves on nine unseen datasets and transfers across models under the same protocol.
- **#20 [Self-Harness](https://arxiv.org/abs/2606.09498)** (2026, `harness`, G=✅ · R=✅ · H=— · T=—, *preprint*, confidence: `high`)
  - **Locator:** Algorithm 1; Section 3.4; Section 4.1; Table 1
  - **Rationale:** Every final generated harness improves over its initial harness, and promotion gates preserve accepted improvements. No human arm is matched; the nominal held-out split controls promotion and is therefore not an independent transfer test.
- **#21 [KernelEvolve](https://doi.org/10.1109/ISCA66397.2026.00063)** (2025, `program/substrate`, G=✅ · R=✅ · H=— · T=❌, *peer-reviewed paper*, confidence: `medium`)
  - **Locator:** Accepted Section III and Table III; extended Sections 4-5.1 and Table 3
  - **Rationale:** The generated production kernel beats fixed baselines and passes correctness regression suites before acceptance. Historical effort estimates are unmatched; explicitly tested OOD shapes underperform baselines, so controlled transfer fails.
- **#22 [Bilevel Autoresearch](https://arxiv.org/abs/2603.23420)** (2026, `research process`, G=✅ · R=— · H=— · T=—, *preprint*, confidence: `high`)
  - **Locator:** Sections 3.3, 3.6, 4.1-4.2, and 5.2-5.4; Tables 1-3
  - **Rationale:** Holding other variables fixed, generated outer-loop mechanisms improve mean validation loss. Import success rather than performance gates successive harness sessions, and no matched human or held-out task/model transfer is reported.
- **#23 [AIDE²](https://www.weco.ai/blog/first-evidence-of-recursive-self-improvement)** (2026, `research process`, G=✅ · R=✅ · H=— · T=✅, *first-party report (unrefereed)*, confidence: `low`)
  - **Locator:** Sections 'Recursive Self-Improvement' and 2.1-2.2; performance figures
  - **Rationale:** The report claims AIDE5 beats AIDE4 and traces accepted successors through AIDE72. A human-tuned harness has no matched labor budget; AIDE72 reportedly improves on 175 held-out tasks absent from development, but no technical appendix was available.
- **#24 [AIDE](https://arxiv.org/abs/2502.13138)** (2025, `data/tasks`, G=✅ · R=✅ · H=✅ · T=—, *preprint*, confidence: `medium`)
  - **Locator:** Sections 3.1 and 4.2-4.3; Algorithm 1; Figures 3-4
  - **Rationale:** AIDE improves fixed-model task success and validation-gated search records repeated best-so-far gains. RE-Bench supplies an elapsed-time and GPU-accounted human comparison at short horizons; private tests remain within optimized tasks, so T is unreported.
- **#25 [ML-Master](https://arxiv.org/abs/2506.16499)** (2025, `data/tasks`, G=✅ · R=✅ · H=— · T=—, *preprint*, confidence: `medium`)
  - **Locator:** Sections 4.1-4.3; Tables 2-3; Figure 7
  - **Rationale:** A worked search trajectory contains several generated revisions that improve validation loss and become retained checkpoints. Historical Kaggle ranks are not matched human trials, and each task solution is optimized and tested independently.
- **#26 [ML-Master 2.0](https://arxiv.org/abs/2601.10402)** (2026, `data/tasks`, G=✅ · R=✅ · H=— · T=✅, *preprint*, confidence: `high`)
  - **Locator:** Sections 3.3.3 and 4.1-4.3; Tables 1-2; Figure 5
  - **Rationale:** Accumulated procedural knowledge improves the full system and best scores rise over 20 exploration rounds. Historical Kaggle humans are unmatched; knowledge distilled from 407 non-evaluation competitions improves 22 excluded tasks under the same budget.
- **#27 [The AI Scientist v1](https://arxiv.org/abs/2408.06292)** (2024, `research process`, G=✅ · R=✅ · H=— · T=—, *preprint*, confidence: `medium`)
  - **Locator:** Main Sections 4-6; generated-paper Appendix D.1, Tables and Sections 6.4
  - **Rationale:** A generated diffusion modification beats fixed predecessors on three datasets, and a later generated weighting network preserves further gains on a subset. Human papers and reviewer scores are unmatched; all datasets are part of the optimized plan.
- **#28 [The AI Scientist-v2](https://arxiv.org/abs/2504.08066)** (2025, `research process`, G=❌ · R=— · H=— · T=—, *preprint*, confidence: `medium`)
  - **Locator:** Sections 3.2.1 and 4.1-4.2; Figures 2-3
  - **Rationale:** The flagship generated compositional-regularization intervention is explicitly tested against an unregularized control but shows no significant gain and sometimes harms performance. Tree search lacks a measured multi-gain trajectory, matched humans, or controlled transfer.
- **#29 [AiScientist](https://arxiv.org/abs/2604.13018)** (2026, `program/substrate`, G=✅ · R=✅ · H=— · T=—, *preprint*, confidence: `high`)
  - **Locator:** Figure 1; Section 4.1; Section 4.4 and Figure 3; Tables 1-2
  - **Rationale:** Generated revisions raise validation AUC through 18 best-so-far updates and aggregate trajectories keep improving. The inherited human reference has a different resource budget, and separate benchmark tasks do not transfer one improved artifact.
- **#30 [FARS](https://arxiv.org/abs/2606.31651)** (2026, `research process`, G=✅ · R=❌ · H=— · T=✅, *preprint*, confidence: `medium`)
  - **Locator:** FARS Sections 5-6 and Table 5; linked output FA0029 Sections 2.2-3.5 and Tables 1-2
  - **Rationale:** A linked primary FARS output reports a generated allocation change that improves average accuracy. Retention explicitly fails because WikiText perplexity worsens 16%; no like-for-like human study exists, while eight zero-shot downstream tests improve under the same compression budget.
- **#31 [AutoSOTA](https://arxiv.org/abs/2604.05550)** (2026, `program/substrate`, G=✅ · R=✅ · H=— · T=—, *preprint*, confidence: `high`)
  - **Locator:** Sections 3.8.1, 4.2, and 4.3.2; Table 1; Figures 8 and 10
  - **Rationale:** Unmodified baselines are recorded as iteration zero and 105 repositories contain validated improvements; a worked method shows multiple accepted gains. Published methods are unmatched humans, and each repository optimizes its own monitored metric.
- **#32 [AgentRxiv](https://arxiv.org/abs/2503.18102)** (2025, `harness`, G=✅ · R=✅ · H=— · T=—, *preprint*, confidence: `medium`)
  - **Locator:** Sections 3.1-3.2; Figures 4-5; Appendix A
  - **Rationale:** Agent-generated prompting methods beat the fixed baseline and successive research generations raise MATH-500 accuracy. There is no human arm; apparent cross-benchmark/model gains use unmatched call counts, so controlled transfer is unreported.
- **#33 [DeepScientist](https://openreview.net/forum?id=cZFgsLq8Gs)** (2026, `program/substrate`, G=✅ · R=✅ · H=— · T=—, *peer-reviewed paper*, confidence: `high`)
  - **Locator:** Sections 3.2 and 4.1; Figures 1 and 3; Appendix C
  - **Rationale:** Generated methods exceed reproduced predecessors and three progressively superior accepted methods are reported over two weeks. Historical human years are not resource matched, and no explicit held-out artifact-transfer result is shown.
- **#34 [AI-Researcher](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0d904d300a105809a2114d727851e759-Abstract-Conference.html)** (2025, `research process`, G=— · R=— · H=— · T=—, *peer-reviewed paper*, confidence: `high`)
  - **Locator:** Sections 3.2 and 4.1-4.3; Table 1; Appendix A.10, Figure 9
  - **Rationale:** Reported evaluations measure implementation completeness, correctness, and judged paper quality rather than gain against a fixed artifact predecessor. Refinement cycles lack a measured accepted-gain sequence, matched humans, or transfer of one improved artifact.
- **#35 [CodeScientist](https://aclanthology.org/2025.findings-acl.692/)** (2025, `program/substrate`, G=✅ · R=✅ · H=— · T=—, *peer-reviewed paper*, confidence: `medium`)
  - **Locator:** Sections 3-5; Tables 3-4; Appendix H.4
  - **Rationale:** A generated two-stage procedure improves mechanics completion over the single-stage control while preserving 100% execution success. Humans select and review ideas rather than compete under a matched budget, and only one game format and model are tested.

</details>

## Rebuild

```bash
python scripts/build_evidence.py
```

The command regenerates this page, the flat [CSV export](data/closure_audit.csv), and the [aggregate JSON](data/closure_audit_summary.json).

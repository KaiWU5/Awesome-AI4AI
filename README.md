<div align="center">

<p>
  <img src="assets/cover.png" width="88%" alt="Towards AI that improves AI — the plan, execute, feedback, repair loop">
</p>

<h1>🚀 Awesome AI4AI</h1>

<h3>🔄 Updated weekly — until humanity achieves AI4AI.</h3>

<p><strong>Follow the journey: <a href="https://github.com/KaiWU5/Awesome-AI4AI">Star ⭐</a> · <a href="https://github.com/KaiWU5/Awesome-AI4AI/subscription">Watch 👀 for weekly updates</a> · <a href="#weekly-news">Read this week's picks →</a></strong></p>

<p><strong><em>AI4AI Survey: From Long-Horizon Agents to Recursive Self-Improvement</em></strong><br>
<sub>Definitions, Reliable Horizons, and Open Problems · 23 authors · 7 institutions</sub></p>

<p>
  Top AI-for-AI papers, releases, and blogs — curated every week. <strong>Stay tuned 🔥</strong>
</p>

<p><strong>Living catalog: 2707 papers</strong> · 1142 benchmarks · 1585 harness studies · 796 model studies<br><sub>Collections overlap. The original survey covers 223 papers.</sub></p>

<p>
  <a href="assets/AI4AI-Survey.pdf"><img src="https://img.shields.io/badge/-Paper_(nice_layout)-B31B1B.svg?style=flat-square" alt="Paper, nice layout"></a>
  <a href="https://www.preprints.org/manuscript/202608.2108/v1"><img src="https://img.shields.io/badge/-Paper_on_Preprints.org-8B5CF6.svg?style=flat-square" alt="Paper on Preprints.org"></a>
  <a href="https://kaiwu5.github.io/Awesome-AI4AI/"><img src="https://img.shields.io/badge/-Project_Site-D76712.svg?style=flat-square" alt="Project Site"></a>
  <a href="https://github.com/simple-agent-lab/RSIHub"><img src="https://img.shields.io/badge/-RSIHub_Harness-24292F.svg?style=flat-square" alt="RSIHub Harness"></a>
  <a href="https://simpleagentlab.com/ai4ai/"><img src="https://img.shields.io/badge/-Blog-0A7EA4.svg?style=flat-square" alt="Blog"></a>
  <a href="https://doi.org/10.20944/preprints202608.2108.v1"><img src="https://img.shields.io/badge/DOI-10.20944%2Fpreprints202608.2108.v1-0A7EA4.svg?style=flat-square" alt="DOI"></a>
</p>

</div>

<br>

## Why This Repo

<table>
<tr>
<td width="33%" align="center">
  <strong>🔄 Refreshed rankings</strong><br>
  <sub>Citations, GitHub stars, and rankings refresh with maintainer updates.</sub>
</td>
<td width="33%" align="center">
  <strong>🗞️ Weekly update</strong><br>
  <sub>New papers added to the catalog, plus source-verified papers and releases selected every week.</sub>
</td>
<td width="33%" align="center">
  <strong>🧭 Survey-grounded map</strong><br>
  <sub>From long-horizon agents to recursive self-improvement.</sub>
</td>
</tr>
</table>

<p align="center">
  <strong>Star ⭐ to save the map · Watch 👀 for weekly updates · Share 🔁 with your lab</strong>
</p>

## What's New

- 📚 **2026-11-30 — 186 papers added.** Expanded Benchmarks, Harness Design, and Model Design with verified new and previously missed papers; rebuilt the full catalog and both ranking families.
- 🚀 **2026-11-30 — Latest weekly edition published.** Read the source-verified news digest below.
- 🤝 **2026-10-26 — Community contributions integrated.** Added ReCreate, Meta-Team, Agon, EvoRepair, and Harness Engineering for Language Agents to Harness Design, and PerspectiveGap to Benchmarks. Related Lists now links to three complementary community resources.
- 📄 **2026-08-30 — [Companion survey now online.](https://www.preprints.org/manuscript/202608.2108/v1)** Read *AI4AI Survey: From Long-Horizon Agents to Recursive Self-Improvement—Definitions, Reliable Horizons, and Open Problems*.
- 🔄 **Maintainer refresh.** Citations, GitHub stars, and recent-paper/yearly rankings are rebuilt from the catalog.

<details open markdown="1">
<summary><b>🗂️ Explore the full collection</b></summary>

- [📅 Weekly News · Top 10](#weekly-news)
- [📈 Live Rankings](#-live-rankings)
  - [Top Ranking Papers by Average Monthly Citations](#top-ranking-papers-by-average-monthly-citations)
  - [🏆 Most-Cited Papers by Year](#-most-cited-papers-by-year)
- [🧪 Benchmarks](#-benchmarks)
- [🛠️ Harness Design](#-harness-design)
- [🧠 Model Design](#-model-design)
- [📚 How We Curate](#-how-we-curate)
- [🔗 Related Lists](#-related-lists)
- [📄 Citation](#-citation)
- [🤝 Contributing](#-contributing)

</details>

<br>

<a id="monthly-news"></a>
<a id="weekly-news"></a>

## 📅 Weekly News · Top 10

> **Updated 2026-11-30** · Weekly news picks, refreshed every Monday alongside citation rankings.
>
> **How we select:** The top stories from the trailing 30 days, scored on publisher authority, discussion volume, whether a concrete verifiable result is reported, whether it changes what agent builders do now, whether an artifact was released, and expected durability. Only primary sources are cited, and performance claims remain attributed to their publishers.

| Date · Type | News | Why it matters |
|:--|:--|:--|
| 2026‑11‑27<br><sub>Paper</sub> | [**Bench the Weights: Can AI Agents Debug Neural Networks?**](https://arxiv.org/abs/2611.37936)<br><sub>Faro et al. · arXiv</sub> | The authors test neural-network debugging on 42 public pretrained networks with controlled, reversible weight defects. Given 25 minutes and 50 CPU forward passes per task, GPT-6.2 Astra in Codex recovers 80% of lost performance on average. Most tested configurations recover 10–38% on hidden test splits. |
| 2026‑11‑26<br><sub>Paper</sub> | [**MemRSI: Learning Self-Improving Memory Agents via Recursive Policy-Harness Evolution**](https://arxiv.org/abs/2611.36706)<br><sub>Liu et al. · arXiv</sub> | MemRSI revises the memory harness in response to failures and keeps revisions only when subsequent policy training improves memory utility. The authors report an 8.6-point average judge-score gain over their strongest controlled baseline across three multimodal memory benchmarks, with gains up to 11.3 points in seven unseen settings against the untrained manager. |
| 2026‑11‑26<br><sub>Paper</sub> | [**DeltaScience: Benchmarking AI Agents on Real Scientific Problems**](https://arxiv.org/abs/2611.35868)<br><sub>Xu et al. · arXiv</sub> | The authors evaluate 11 versioned model-and-harness setups with five isolated trials on each of 65 private scientific tasks. The leading setup succeeds on 60.0% of tasks at least once in five trials and 49.2% in all five. One controlled harness swap on HY4 improves the score by 11.0 points. |
| 2026‑11‑26<br><sub>Paper</sub> | [**A-Train: Agentic End-to-End Optimization for Efficient ML Training**](https://arxiv.org/abs/2611.35680)<br><sub>Chen et al. · arXiv</sub> | A-Train uses a coding agent to specialize the training algorithm and implementation together for a fixed quality target. The authors report 3.77–14.10× speedups over tuned PyTorch references across held-out targets after recipe refitting, and up to 5.59× over systems-only search. Results depend on the workload, reference, and validation coverage. |
| 2026‑11‑25<br><sub>Paper</sub> | [**TransHarness: From Benchmark Overfitting to Transferable Harness Evolution**](https://arxiv.org/abs/2611.33757)<br><sub>Xia et al. · arXiv</sub> | The authors evolve reusable harness policies from 300 out-of-test-distribution trajectories and transfer them across tasks. With GPT-6 Astra, they report 76.4% on DeepSWE v1.1 and 95.5% on Terminal-Bench 2.1, gains of 2.4 and 5.6 points over strong baselines; mature harnesses still win on some settings. |
| 2026‑11‑23<br><sub>Model release</sub> | [**GLM-5.4: Toward Generalized Coding with Our First Loop Transformer**](https://z.ai/blog/glm-5.4?lang=en)<br><sub>Z.ai</sub> | Z.ai introduces a 750B flagship that loops 28 shared layers twice, with per-token update gates and reused attention caches. Its controlled 30B ablation reports gains with about 10% extra training compute and 10–14% fewer output tokens. Chat and coding products launch first; API access and open weights remain planned. |
| 2026‑11‑18<br><sub>Model release</sub> | [**Introducing Gemini 4 Neon**](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)<br><sub>Google DeepMind</sub> | Google reports 65.2% on Terminal-Bench 4.1, 75.8% on Agents’ Last Exam 1.1 and 70.5% on Terminal-Bench-Science. On SWE-sweep, it reports 12.8% with mini-SWE-agent versus 39% with Antigravity, underscoring the influence of the harness. The November 23 page update does not reset its November 18 launch date. |
| 2026‑11‑17<br><sub>Model release</sub> | [**Introducing GPT-6.2 Astra and Sol**](https://openai.com/index/introducing-gpt-6-2-astra-sol/)<br><sub>OpenAI</sub> | OpenAI releases its new frontier and efficient models in ChatGPT Work, Codex and the API. It reports Astra gains of 5.2 points on Agents’ Last Exam and 9 points on Terminal-Bench-Science versus GPT-6 Astra, at less than one third of the benchmark task cost. |
| 2026‑11‑16<br><sub>Model release</sub> | [**Qwen4-Max: Your new teammate has arrived**](https://www.alibabacloud.com/en/press-room/alibaba-unveils-qwen4-max)<br><sub>Alibaba / Qwen</sub> | Alibaba releases its 2.4T-parameter multimodal flagship with a 1M-token context window. On its proprietary Work360 benchmark, Alibaba reports 35% fewer tokens and about 60% lower cost per task than Qwen3.8-Max at High effort. |
| 2026‑11‑09<br><sub>Model release</sub> | [**Introducing Claude Fable 5.2 and Claude Mythos 5.2**](https://www.anthropic.com/claude-fable-and-mythos-5-2)<br><sub>Anthropic</sub> | Anthropic reports 49.1% on FrontierCode 2.0 and 74.6% on Terminal-Bench-Science for Fable 5.2, plus a 30-hour formalization of Fermat’s Last Theorem. Fable is broadly available with cyber/bio safeguards; Mythos, the same underlying model with different safeguards, requires verified access. |

> **Want next week's news?** Watch the repository. Citation counts, rankings, and the weekly news picks are published with maintainer updates. [Browse past editions →](highlights/README.md)

## 📈 Live Rankings

> Last complete citation snapshot: **2026-10-17**, using Semantic Scholar and OpenAlex. Rankings are discovery aids, not quality scores; audit evidence remains independent of popularity. Last complete GitHub stars snapshot: **2026-11-08**. For papers indexed as multiple versions, retain the largest title-verified count reported by the configured sources. All yearly rankings use first public appearance year; a later venue year never moves a paper into a newer cohort.

> **Latest metric check: 2026-11-30.** Title-verified citations for 2534/2723 catalog records; 6 records retain prior verified counts and 183 records remain without a verified index count. GitHub stars refreshed for 644 records across 638 repositories. 5 configured GitHub repositories could not be refreshed; previous star counts are retained. Complete snapshot dates advance only when every relevant record is verified.

### Top Ranking Papers by Average Monthly Citations

| Paper | Venue | Date | Citations | Avg. cites/month | Code |
|:--|:--:|:--:|:--:|:--:|:--:|
| [**Kimi K3: Open Frontier Intelligence**](https://arxiv.org/abs/2607.24653) | arXiv | 2026-07 | 555 | **185.0** | [GitHub](https://github.com/MoonshotAI/Kimi-K3) · ★ 9,147 |
| [**AlphaEvolve: A coding agent for scientific and algorithmic discovery**](https://arxiv.org/abs/2506.13131) | arXiv | 2025-06 | 1761 | **110.1** | — |
| [**Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces**](https://arxiv.org/abs/2601.11868) | arXiv | 2026-01 | 806 | **89.6** | [GitHub](https://github.com/harbor-framework/terminal-bench-1) · ★ 2,629 |
| [**Towards End-to-End Automation of AI Research**](https://doi.org/10.1038/s41586-026-10265-5) | Nature 2026 | 2026-03 | 590 | **84.3** | [GitHub](https://github.com/SakanaAI/AI-Scientist-v2) · ★ 7,571 |
| [**Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory**](https://doi.org/10.3233/faia251160) | European Conference on Artificial Intelligence (ECAI) | 2025-04 | 1405 | **78.1** | [GitHub](https://github.com/mem0ai/mem0) · ★ 69,658 |
| [**Meta-Harness: End-to-End Optimization of Model Harnesses**](https://arxiv.org/abs/2603.28052) | arXiv | 2026-03 | 465 | **66.4** | [GitHub](https://github.com/stanford-iris-lab/meta-harness-tbench2-artifact) · ★ 1,261 |
| [**Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models**](https://arxiv.org/abs/2510.04618) | arXiv | 2025-10 | 680 | **56.7** | [GitHub](https://github.com/ace-agent/ace) · ★ 1,478 |
| [**The Berkeley Function Calling Leaderboard (BFCL): From tool use to agentic evaluation of large language models**](https://proceedings.mlr.press/v267/patil25a.html) | Proceedings of the 42nd International Conference on Machine Learning | 2025 | 889 | **55.6** | [GitHub](https://github.com/ShishirPatil/gorilla) · ★ 13,088 |
| [**RRSI: Regularized Recursive Self-Improvement of Agent Harnesses**](https://arxiv.org/abs/2609.24972) | arXiv | 2026-09 | 55 | **55.0** | [GitHub](https://github.com/google-research/rrsi) · ★ 1,844 |
| [**Memory in the Age of AI Agents**](https://arxiv.org/abs/2512.13564) | arXiv preprint arXiv:2512.13564 | 2025-12 | 447 | **44.7** | — |

### 🏆 Most-Cited Papers by Year

<details open markdown="1">
<summary><b>Top 12 of 2026</b> by citations</summary>

| Paper | Date | Citations | Code |
|:--|:--:|:--:|:--:|
| [**Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces**](https://arxiv.org/abs/2601.11868) | 2026-01 | 806 | [GitHub](https://github.com/harbor-framework/terminal-bench-1) · ★ 2,629 |
| [**Towards End-to-End Automation of AI Research**](https://doi.org/10.1038/s41586-026-10265-5)<br><sub>Nature 2026</sub> | 2026-03 | 590 | [GitHub](https://github.com/SakanaAI/AI-Scientist-v2) · ★ 7,571 |
| [**Kimi K3: Open Frontier Intelligence**](https://arxiv.org/abs/2607.24653) | 2026-07 | 555 | [GitHub](https://github.com/MoonshotAI/Kimi-K3) · ★ 9,147 |
| [**Meta-Harness: End-to-End Optimization of Model Harnesses**](https://arxiv.org/abs/2603.28052) | 2026-03 | 465 | [GitHub](https://github.com/stanford-iris-lab/meta-harness-tbench2-artifact) · ★ 1,261 |
| [**Self-Harness: Harnesses That Improve Themselves**](https://arxiv.org/abs/2606.09498) | 2026-06 | 162 | [GitHub](https://github.com/qzzqzzb/Self-Harness) · ★ 149 |
| [**Externalization in LLM Agents: A Unified Review of Memory, Skills, Protocols and Harness Engineering**](https://arxiv.org/abs/2604.08224) | 2026-04 | 132 | — |
| [**DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks**](https://arxiv.org/abs/2607.07946) | 2026-07 | 128 | [GitHub](https://github.com/datacurve-ai/deep-swe) · ★ 1,932 |
| [**PostTrainBench: Can LLM Agents Automate LLM Post-Training?**](https://arxiv.org/abs/2603.08640) | 2026-03 | 123 | [GitHub](https://github.com/aisa-group/PostTrainBench) · ★ 630 |
| [**ProgramBench: Can Language Models Rebuild Programs From Scratch?**](https://arxiv.org/abs/2605.03546) | 2026-05 | 118 | [GitHub](https://github.com/facebookresearch/ProgramBench) · ★ 989 |
| [**Code as Agent Harness**](https://arxiv.org/abs/2605.18747) | 2026-05 | 111 | [GitHub](https://github.com/YennNing/Awesome-Code-as-Agent-Harness-Papers) · ★ 785 |
| [**SkillOS: Learning Skill Curation for Self-Evolving Agents**](https://arxiv.org/abs/2605.06614) | 2026-05 | 100 | — |
| [**OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks**](https://arxiv.org/abs/2606.29537) | 2026-06 | 97 | [GitHub](https://github.com/xlang-ai/OSWorld-V2) · ★ 441 |

</details>

<details markdown="1">
<summary><b>Top 12 of 2025</b> by citations</summary>

| Paper | Date | Citations | Code |
|:--|:--:|:--:|:--:|
| [**A-MEM: Agentic Memory for LLM Agents**](https://arxiv.org/abs/2502.12110)<br><sub>Advances in Neural Information Processing Systems</sub> | 2025-02 | 1765 | [GitHub](https://github.com/WujiangXu/A-mem) · ★ 1,019 |
| [**AlphaEvolve: A coding agent for scientific and algorithmic discovery**](https://arxiv.org/abs/2506.13131) | 2025-06 | 1761 | — |
| [**Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory**](https://doi.org/10.3233/faia251160)<br><sub>European Conference on Artificial Intelligence (ECAI)</sub> | 2025-04 | 1405 | [GitHub](https://github.com/mem0ai/mem0) · ★ 69,658 |
| [**Why Do Multi-Agent LLM Systems Fail?**](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b1041e52d3be19f0a9bc491657488e4a-Abstract-Datasets_and_Benchmarks_Track.html)<br><sub>Advances in Neural Information Processing Systems</sub> | 2025-03 | 941 | [GitHub](https://github.com/multi-agent-systems-failure-taxonomy/MAST) · ★ 443 |
| [**The Berkeley Function Calling Leaderboard (BFCL): From tool use to agentic evaluation of large language models**](https://proceedings.mlr.press/v267/patil25a.html)<br><sub>Proceedings of the 42nd International Conference on Machine Learning</sub> | 2025 | 889 | [GitHub](https://github.com/ShishirPatil/gorilla) · ★ 13,088 |
| [**Group-in-Group Policy Optimization for LLM Agent Training**](https://arxiv.org/abs/2505.10978)<br><sub>Advances in Neural Information Processing Systems</sub> | 2025-05 | 704 | [GitHub](https://github.com/langfengQ/verl-agent) · ★ 2,461 |
| [**LLMs Get Lost In Multi-Turn Conversation**](https://arxiv.org/abs/2505.06120)<br><sub>International Conference on Learning Representations</sub> | 2025-05 | 697 | [GitHub](https://github.com/microsoft/lost_in_conversation) · ★ 309 |
| [**Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models**](https://arxiv.org/abs/2510.04618) | 2025-10 | 680 | [GitHub](https://github.com/ace-agent/ace) · ★ 1,478 |
| [**SWE-Bench Pro: Can AI Agents Solve Long-Horizon Software Engineering Tasks?**](https://arxiv.org/abs/2509.16941) | 2025-09 | 572 | [GitHub](https://github.com/scaleapi/SWE-bench_Pro-os) · ★ 574 |
| [**Darwin Godel Machine: Open-ended evolution of self-improving agents**](https://openreview.net/forum?id=pUpzQZTvGY) | 2025-05 | 553 | [GitHub](https://github.com/jennyzzt/dgm) · ★ 2,557 |
| [**Memory in the Age of AI Agents**](https://arxiv.org/abs/2512.13564) | 2025-12 | 447 | — |
| [**PaperBench: Evaluating AI's ability to replicate AI research**](https://arxiv.org/abs/2504.01848) | 2025-04 | 421 | [GitHub](https://github.com/openai/frontier-evals) · ★ 1,347 |

</details>

<details markdown="1">
<summary><b>Top 12 of 2024</b> by citations</summary>

| Paper | Date | Citations | Code |
|:--|:--:|:--:|:--:|
| [**OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments**](https://arxiv.org/abs/2404.07972)<br><sub>NeurIPS 2024</sub> | 2024-04 | 2059 | [GitHub](https://github.com/xlang-ai/OSWorld) · ★ 3,279 |
| [**τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains**](https://arxiv.org/abs/2406.12045) | 2024-06 | 1891 | [GitHub](https://github.com/sierra-research/tau-bench) · ★ 1,517 |
| [**Self-rewarding language models**](https://proceedings.mlr.press/v235/yuan24d.html) | 2024-01 | 1280 | — |
| [**HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models**](https://arxiv.org/abs/2405.14831)<br><sub>Advances in Neural Information Processing Systems</sub> | 2024-05 | 1237 | [GitHub](https://github.com/OSU-NLP-Group/HippoRAG) · ★ 4,145 |
| [**Demystifying LLM-Based Software Engineering Agents**](https://doi.org/10.1145/3715754)<br><sub>Proceedings of the ACM on Software Engineering</sub> | 2024-07 | 1121 | [GitHub](https://github.com/OpenAutoCoder/Agentless) · ★ 2,140 |
| [**VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks**](https://arxiv.org/abs/2401.13649)<br><sub>Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)</sub> | 2024-01 | 958 | [GitHub](https://github.com/web-arena-x/visualwebarena) · ★ 490 |
| [**WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models**](https://arxiv.org/abs/2401.13919)<br><sub>Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)</sub> | 2024-01 | 913 | [GitHub](https://github.com/MinorJerry/WebVoyager) · ★ 1,129 |
| [**Automated design of agentic systems**](https://arxiv.org/abs/2408.08435)<br><sub>ICLR 2025</sub> | 2024-08 | 879 | [GitHub](https://github.com/ShengranHu/ADAS) · ★ 1,671 |
| [**MLE-bench: Evaluating machine learning agents on machine learning engineering**](https://arxiv.org/abs/2410.07095)<br><sub>ICLR 2025</sub> | 2024-10 | 757 | [GitHub](https://github.com/openai/mle-bench) · ★ 1,807 |
| [**AndroidWorld: A Dynamic Benchmarking Environment for Autonomous Agents**](https://arxiv.org/abs/2405.14573)<br><sub>International Conference on Learning Representations</sub> | 2024-05 | 752 | [GitHub](https://github.com/google-research/android_world) · ★ 1,032 |
| [**AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents**](https://arxiv.org/abs/2407.18901)<br><sub>ACL 2024</sub> | 2024-07 | 679 | [GitHub](https://github.com/StonyBrookNLP/appworld) · ★ 566 |
| [**TravelPlanner: A Benchmark for Real-World Planning with Language Agents**](https://arxiv.org/abs/2402.01622)<br><sub>International Conference on Machine Learning</sub> | 2024-02 | 610 | [GitHub](https://github.com/OSU-NLP-Group/TravelPlanner) · ★ 575 |

</details>

<details markdown="1">
<summary><b>Top 12 of 2023</b> by citations</summary>

| Paper | Date | Citations | Code |
|:--|:--:|:--:|:--:|
| [**Reflexion: language agents with verbal reinforcement learning**](https://arxiv.org/abs/2303.11366)<br><sub>NeurIPS 2023</sub> | 2023-03 | 10238 | [GitHub](https://github.com/noahshinn/reflexion) · ★ 3,452 |
| [**Tree of Thoughts: Deliberate Problem Solving with Large Language Models**](https://arxiv.org/abs/2305.10601)<br><sub>Advances in Neural Information Processing Systems</sub> | 2023-05 | 8814 | [GitHub](https://github.com/princeton-nlp/tree-of-thought-llm) · ★ 6,089 |
| [**Generative Agents: Interactive Simulacra of Human Behavior**](https://arxiv.org/abs/2304.03442)<br><sub>Proceedings of the 36th annual acm symposium on user interface software and technology</sub> | 2023-04 | 8736 | [GitHub](https://github.com/joonspk-research/generative_agents) · ★ 22,438 |
| [**Toolformer: Language Models Can Teach Themselves to Use Tools**](https://arxiv.org/abs/2302.04761)<br><sub>Advances in Neural Information Processing Systems</sub> | 2023-02 | 8426 | — |
| [**Self-Refine: Iterative refinement with self-feedback**](https://arxiv.org/abs/2303.17651)<br><sub>NeurIPS 2023</sub> | 2023-03 | 7214 | [GitHub](https://github.com/madaan/self-refine) · ★ 856 |
| [**SWE-bench: Can Language Models Resolve Real-World GitHub Issues?**](https://arxiv.org/abs/2310.06770)<br><sub>ICLR 2024</sub> | 2023-10 | 5177 | [GitHub](https://github.com/SWE-bench/SWE-bench) · ★ 6,267 |
| [**Voyager: An Open-Ended Embodied Agent with Large Language Models**](https://arxiv.org/abs/2305.16291)<br><sub>Transactions on Machine Learning Research</sub> | 2023-05 | 4335 | [GitHub](https://github.com/MineDojo/Voyager) · ★ 7,348 |
| [**AgentBench: Evaluating LLMs as Agents**](https://arxiv.org/abs/2308.03688)<br><sub>International Conference on Learning Representations</sub> | 2023-08 | 3087 | [GitHub](https://github.com/THUDM/AgentBench) · ★ 3,836 |
| [**MemGPT: Towards LLMs as Operating Systems**](https://arxiv.org/abs/2310.08560) | 2023-10 | 2890 | [GitHub](https://github.com/letta-ai/letta) · ★ 25,596 |
| [**ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs**](https://arxiv.org/abs/2307.16789)<br><sub>International Conference on Learning Representations</sub> | 2023-07 | 2821 | [GitHub](https://github.com/OpenBMB/ToolBench) · ★ 5,775 |
| [**WebArena: A Realistic Web Environment for Building Autonomous Agents**](https://arxiv.org/abs/2307.13854)<br><sub>ICLR 2024</sub> | 2023-07 | 2618 | [GitHub](https://github.com/web-arena-x/webarena) · ★ 1,649 |
| [**Gorilla: Large Language Model Connected with Massive APIs**](https://arxiv.org/abs/2305.15334)<br><sub>Advances in Neural Information Processing Systems</sub> | 2023-05 | 2213 | [GitHub](https://github.com/ShishirPatil/gorilla) · ★ 13,088 |

</details>



## 🧪 Benchmarks

<p align="center">
  <img src="assets/benchmarks.png" width="92%" alt="Figure 3 from the companion survey: What Is AI4AI? A Taxonomy">
</p>

> **1142 papers** · Survey-curated collection, newest first. Cross-collection papers may appear in more than one section.

**[Browse all 1142 papers →](catalog/benchmarks.md)** · Latest 20 shown below.

| Paper | Date | Citations | Code |
|:--|:--:|:--:|:--:|
| [**MultiVerse: A Trustworthy Tool-Use Benchmark for Real-World Task Delegation under Harnesses**](https://arxiv.org/abs/2611.37957) | 2026-11 | — | [Project](https://multiverse-benchmark.com) |
| [**AutoAlphaBench: Can an Agent Find Alpha that Survives the Future?**](https://arxiv.org/abs/2611.37610) | 2026-11 | — | — |
| [**Situated Memory for Future Agent Decisions: Roles, Value, and Feedback**](https://arxiv.org/abs/2611.37601) | 2026-11 | — | — |
| [**LLM Agent Performance on Obfuscated Financial Data**](https://arxiv.org/abs/2611.37177) | 2026-11 | — | — |
| [**Recall or Recheck? Evaluating Memory-Augmented Agents in Evolving Mobile Environments**](https://arxiv.org/abs/2611.37136) | 2026-11 | — | — |
| [**EmbodiedMonitor: Can Embodied Agents Reliably Assess Their Own Performance?**](https://arxiv.org/abs/2611.37053) | 2026-11 | — | — |
| [**Which World-Model Errors Matter for Training Language Agents?**](https://arxiv.org/abs/2611.36982) | 2026-11 | — | — |
| [**DSArena: Evaluating LLMs as Data Science Agents through Human Preferences**](https://arxiv.org/abs/2611.36888) | 2026-11 | — | — |
| [**Crowded at the Frontier: Model Advantage and Herding among LLM Agents in the Minority Game**](https://arxiv.org/abs/2611.36764) | 2026-11 | — | — |
| [**Bench the Weights: Can AI Agents Debug Neural Networks?**](https://arxiv.org/abs/2611.37936) | 2026-11 | — | [GitHub](https://github.com/Rhine-AI-Lab/BenchTheWeights) · ★ 5 |
| [**What an RL agent relearns, retains and overlooks when its world is patched**](https://arxiv.org/abs/2611.37737) | 2026-11 | — | [GitHub](https://github.com/void-echo/sls2-rl) · ★ 0 |
| [**When Does Temporal Grounding Help Video Reasoning?**](https://arxiv.org/abs/2611.37452) | 2026-11 | — | [GitHub](https://github.com/shuyansy/TGR-Reliance) · ★ 4 |
| [**EvidenceAgentBench: rubric-scored evaluation of LLM agents on clinical evidence synthesis**](https://arxiv.org/abs/2611.37125) | 2026-11 | — | — |
| [**Spontaneous reasoning reorders language models' gains from chain-of-thought**](https://arxiv.org/abs/2611.37660) | 2026-11 | — | [GitHub](https://github.com/deanariel-md/spontaneous-reasoning) · ★ 0 |
| [**To Optimize or Not to Optimize: When Input Optimization Helps and Hurts LLM Agents**](https://arxiv.org/abs/2611.37373) | 2026-11 | — | — |
| [**More Informed Teachers, Less Reliable Supervision: An Empirical Analysis of Privileged On-Policy Distillation for Retrieval-Augmented Generation**](https://arxiv.org/abs/2611.36826) | 2026-11 | — | — |
| [**How Much Has Embodied AI Progressed? A Meta-Analysis on Robot Manipulation Benchmarks vs. VLA, WAM, and LLM Agents**](https://arxiv.org/abs/2611.37509) | 2026-11 | — | — |
| [**Contact Is Not Capture: Benchmarking and Learning Stable Acquisition of Free-Floating Objects in Space**](https://arxiv.org/abs/2611.37278) | 2026-11 | — | — |
| [**Benchmarking Bimanual Occluded Grasping through State-Grounded Progress and Interaction Precision**](https://arxiv.org/abs/2611.37091) | 2026-11 | — | — |
| [**RoboMite: Benchmarking Agentic Robots in Multi-Turn Manipulation with Cross-Task Dependencies**](https://arxiv.org/abs/2611.37041) | 2026-11 | — | — |

## 🛠️ Harness Design

<p align="center">
  <img src="assets/harness-design.png" width="92%" alt="Evidence chain for reliable harness interventions">
</p>

> **1585 papers** · Survey-curated collection, newest first. Cross-collection papers may appear in more than one section.

**[Browse all 1585 papers →](catalog/harness-design.md)** · Latest 20 shown below.

| Paper | Date | Citations | Code |
|:--|:--:|:--:|:--:|
| [**Thinking Like a Mathematician: Counterexample-Guided Bidirectional Reasoning for Mathematical Discovery**](https://arxiv.org/abs/2611.37608) | 2026-11 | — | — |
| [**Situated Memory for Future Agent Decisions: Roles, Value, and Feedback**](https://arxiv.org/abs/2611.37601) | 2026-11 | — | — |
| [**MemTab: An Efficient Memory Chunking and Indexing Method Based on Position-Space Combinatorial Optimization**](https://arxiv.org/abs/2611.37442) | 2026-11 | — | [GitHub](https://github.com/ZJU-LLMs/MemTab) · ★ 0 |
| [**Antenna Design at a Turning Point - Giving general-purpose AI agents the freedom to choose their tools**](https://arxiv.org/abs/2611.37276) | 2026-11 | — | — |
| [**RELAY: Readout-Driven Early Stopping and Visual Relay for Multimodal Multi-Agent Reasoning**](https://arxiv.org/abs/2611.37149) | 2026-11 | — | — |
| [**EngineTailor: Minimal Complete Inference Engines for Agent-Driven Optimization**](https://arxiv.org/abs/2611.37129) | 2026-11 | — | [GitHub](https://github.com/qhy991/EngineTailor) · ★ 0 |
| [**Towards Hyper Agents for Long-Horizon Computer Use: Harness Mechanisms in openJiuwen**](https://arxiv.org/abs/2611.36988) | 2026-11 | — | — |
| [**Par for the Proof: Agentic Compression of Lean 4 Proofs under Exact Compiler Feedback**](https://arxiv.org/abs/2611.36985) | 2026-11 | — | — |
| [**Lightweight Tool Probing: Showing LLM Agents What Their Tools Return**](https://arxiv.org/abs/2611.36974) | 2026-11 | — | — |
| [**Evolving Pixel-Based Game Agent: Generalizable Strategy Learning from Open-World Exploration**](https://arxiv.org/abs/2611.36945) | 2026-11 | — | — |
| [**G-Skill: Graph-Grounded Skill Evolution for Agentic Reinforcement Learning**](https://arxiv.org/abs/2611.36935) | 2026-11 | — | [GitHub](https://github.com/XMUDeepLIT/G-Skill) · ★ 3 |
| [**OpenTableRAG: Open-Domain Table Question Answering over Enterprise-Scale Database through Interactive Reasoning**](https://arxiv.org/abs/2611.36856) | 2026-11 | — | — |
| [**A2Optimizer: Accelerating Time-to-Efficiency of LLM Serving with Agents**](https://arxiv.org/abs/2611.36831) | 2026-11 | — | — |
| [**Self-Regression-Test: Persistent Behavioral Contracts for Skill-Evolving Agents**](https://arxiv.org/abs/2611.36802) | 2026-11 | — | — |
| [**COMPASS: Bridging Agentic Reasoning and Dexterous Policies via Compiled Task Fields**](https://arxiv.org/abs/2611.37941) | 2026-11 | — | [Project](https://compass-field.github.io) |
| [**ChipArc: Auditable Multi-Agent RTL Generation, Repair and Optimization with Verifier-Gated Memory**](https://arxiv.org/abs/2611.37679) | 2026-11 | — | — |
| [**Structuring Robotic Harnesses Through Adversarial and Collaborative Play**](https://arxiv.org/abs/2611.37676) | 2026-11 | — | [Project](https://rally-robot.github.io/) |
| [**Know Your Role, Take Your Turn: Socially Grounded Multi-Party Dialogue Agents**](https://arxiv.org/abs/2611.37659) | 2026-11 | — | — |
| [**Delegate or Pay: LLM Agents Navigating Knowledge Graphs with Decision Models**](https://arxiv.org/abs/2611.37204) | 2026-11 | — | — |
| [**FantasyEvo: Self-Evolving Harnesses for Physically Faithful Video Generation**](https://arxiv.org/abs/2611.37090) | 2026-11 | — | — |

## 🧠 Model Design

<p align="center">
  <img src="assets/model-design.png" width="100%" alt="Model-side interventions across plan, execute, feedback, and repair">
</p>

> **796 papers** · Survey-curated collection, newest first. Cross-collection papers may appear in more than one section.

**[Browse all 796 papers →](catalog/model-design.md)** · Latest 20 shown below.

| Paper | Date | Citations | Code |
|:--|:--:|:--:|:--:|
| [**ADEPT: Expert-Guided Policy Learning for Visual Game Agents via Action-Focused Step-Level Supervision**](https://arxiv.org/abs/2611.37849) | 2026-11 | — | — |
| [**Explanation-Guided Distillation for Human-Aligned LLM-Judges**](https://arxiv.org/abs/2611.37828) | 2026-11 | — | — |
| [**CoT-Factory: Synthesizing the Missing Reasoning in Agent Trajectories**](https://arxiv.org/abs/2611.37703) | 2026-11 | — | — |
| [**ProCAP: Decomposing Credit Assignment for Long-Horizon Agentic Reinforcement Learning**](https://arxiv.org/abs/2611.37624) | 2026-11 | — | — |
| [**PRFT: Prefix Rejection Fine-Tuning for Multimodal Reasoning Distillation**](https://arxiv.org/abs/2611.37223) | 2026-11 | — | — |
| [**Beyond Sharpening: Proper Scoring Policy Optimization for Online LLM Reasoning**](https://arxiv.org/abs/2611.37158) | 2026-11 | — | — |
| [**Which World-Model Errors Matter for Training Language Agents?**](https://arxiv.org/abs/2611.36982) | 2026-11 | — | — |
| [**G-Skill: Graph-Grounded Skill Evolution for Agentic Reinforcement Learning**](https://arxiv.org/abs/2611.36935) | 2026-11 | — | [GitHub](https://github.com/XMUDeepLIT/G-Skill) · ★ 3 |
| [**What an RL agent relearns, retains and overlooks when its world is patched**](https://arxiv.org/abs/2611.37737) | 2026-11 | — | [GitHub](https://github.com/void-echo/sls2-rl) · ★ 0 |
| [**PREP: Predictive Polymorphic Memory for Long-form Egocentric Videos**](https://arxiv.org/abs/2611.37686) | 2026-11 | — | — |
| [**Reconciling Conflicting Signals in LLM Post-Training**](https://arxiv.org/abs/2611.37385) | 2026-11 | — | — |
| [**MERLIN-DDx: Learning Clinical Diagnostic Reasoning from Reference-Filtered Traces**](https://arxiv.org/abs/2611.37309) | 2026-11 | — | [GitHub](https://github.com/DATEXIS/merlin) · ★ 0 |
| [**Intern-Med: Step-Level Credit Assignment for Medical Reasoning**](https://arxiv.org/abs/2611.37274) | 2026-11 | — | — |
| [**RoDeL: Role-Decoupled Learning for Context Distillation**](https://arxiv.org/abs/2611.37263) | 2026-11 | — | — |
| [**KwaiSQL: Preference-Optimized Selection for Enhanced Text-to-SQL Generation**](https://arxiv.org/abs/2611.37106) | 2026-11 | — | [Project](https://huggingface.co/Kwai-AutoSQL/Kwai-AutoSQL-27B) |
| [**More Informed Teachers, Less Reliable Supervision: An Empirical Analysis of Privileged On-Policy Distillation for Retrieval-Augmented Generation**](https://arxiv.org/abs/2611.36826) | 2026-11 | — | — |
| [**PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090**](https://arxiv.org/abs/2611.37942) | 2026-11 | — | [GitHub](https://github.com/dualverse-ai/pocketrl) · ★ 2 |
| [**Scaling Laws for LLM Memory Sparsity**](https://arxiv.org/abs/2611.37471) | 2026-11 | — | — |
| [**Self-Supervised On-Policy Distillation for Omni-Modal Video Captioning**](https://arxiv.org/abs/2611.36990) | 2026-11 | — | — |
| [**Pisco Sour: Blending Distillation and Demonstrations for End-to-End Driving**](https://arxiv.org/abs/2611.37909) | 2026-11 | — | — |

## 📚 How We Curate

<p align="center">
  <img src="assets/methodology.png" width="88%" alt="Search, screening, extraction, coding, and verification workflow">
</p>

1. **Discover:** survey searches, backward/forward citation chaining, and community suggestions.
2. **Verify:** exact title and identifier checks against primary scholarly sources.
3. **Classify:** Benchmarks, Harness Design, and Model Design, allowing justified overlap.
4. **Audit when evidence permits:** stage ownership plus independent G/R/H/T coordinates.
5. **Refresh weekly:** discover and deduplicate new papers, add them to the relevant collections, refresh citations and GitHub stars, and rebuild all collection lists and rankings alongside the selected research news. The growing catalog extends the original survey; its historical paper counts and fixed evidence-audit sample remain separately identified.

## 🔗 Related Lists

- [awesome-agentic-ml](https://github.com/vicfei/awesome-agentic-ml) - Practice-oriented companion: systems and benchmarks for agents that automate data engineering, training runs, and distillation. (2026)
- [awesome-self-improving-coding-agents](https://github.com/vicfei/awesome-self-improving-coding-agents) - Vertical map of RSI for software engineering. (2026)
- [lobehub/awesome-rsi](https://github.com/lobehub/awesome-rsi) - The broad RSI research map. (2026)

## 📄 Citation

If this map or its evidence audit helps your work, please cite the companion survey:

<details markdown="1">
<summary><b>Copy BibTeX</b></summary>

```bibtex
@misc{wu2026eveai4ai,
  title   = {{AI4AI} Survey: From Long-Horizon Agents to Recursive Self-Improvement---Definitions, Reliable Horizons, and Open Problems},
  author  = {Wu, Kai and Lyu, Hao and Luo, Zhen and Wang, Chaofan and
             Ye, Siyu and Lin, Jinghao and Ji, Xiaozhong and Jiang, Boyuan and
             Wang, Shengzhi and Wang, Zihan and Ye, Yiwen and Wang, Hao and
             Wang, Zimu and Liu, Wenzhe and Wang, Ruobing and Cai, Kai and
             Xiong, Mingliang and Fang, Wen and Liu, Mingqing and
             Zhang, Yifan and Yang, Lei and Hu, Xiaobin and Liu, Qingwen},
  howpublished = {Preprints.org},
  year    = {2026},
  doi     = {10.20944/preprints202608.2108.v1},
  url     = {https://doi.org/10.20944/preprints202608.2108.v1}
}
```

</details>

## 🤝 Contributing

> **Have something to add?** Missing a paper, official code link, or stronger
> primary-source evidence? Open a pull request or use the
> **[paper-suggestion form](https://github.com/KaiWU5/Awesome-AI4AI/issues/new?template=add-paper.yml)**.
> **[Read the contribution guide →](CONTRIBUTING.md)**

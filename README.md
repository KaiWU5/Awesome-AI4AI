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

<p><strong>Living catalog: 2998 papers</strong> · 1285 benchmarks · 1745 harness studies · 825 model studies<br><sub>Collections overlap. The original survey covers 223 papers.</sub></p>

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

- 🚀 **2026-12-06 — Latest weekly edition published.** Read the source-verified news digest below.
- 📚 **2026-12-05 — 289 papers added.** Expanded Benchmarks, Harness Design, and Model Design with verified new and previously missed papers; rebuilt the full catalog and both ranking families.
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

> **Updated 2026-12-06** · Weekly news picks, refreshed every Monday alongside citation rankings.
>
> **How we select:** The top stories from the trailing 30 days, scored on publisher authority, discussion volume, whether a concrete verifiable result is reported, whether it changes what agent builders do now, whether an artifact was released, and expected durability. Only primary sources are cited, and performance claims remain attributed to their publishers.

| Date · Type | News | Why it matters |
|:--|:--|:--|
| 2026‑12‑04<br><sub>Model release</sub> | [**MiniMax M4: The Intelligence Frontier Under Compute Constraints**](https://www.minimax.io/blog/m4)<br><sub>MiniMax</sub> | MiniMax releases M4, a 2.74T-parameter natively multimodal MoE with 66B active parameters and a 1M-token context, pairing MSA2 sparse attention with MFlashKV SSD offloading and stating weights will follow safety evaluations. MiniMax reports that early M4 versions consumed roughly 15% of post-training R&D compute for recursive self-improvement and scored 38.2 on Posttrain Bench v1.2. |
| 2026‑12‑03<br><sub>Paper</sub> | [**Waiting for Gödel: Do Self-Improving Agents Improve at Improving?**](https://arxiv.org/abs/2612.06167)<br><sub>Surina et al. · arXiv</sub> | A controlled test across five models and three benchmarks separates an agent’s ability to solve tasks from its ability to improve other agents. Self-modification improved validation performance, but the resulting editors did not consistently make better edits. They used fewer tokens per edit. |
| 2026‑12‑03<br><sub>Paper</sub> | [**HarnessTax: How Much Does the Harness Matter for Coding Agents?**](https://arxiv.org/abs/2612.05657)<br><sub>Pan et al. · arXiv</sub> | A study of eight models, three coding harnesses and four benchmarks finds substantial cost differences for the same model. With Claude Fable 5 on Terminal-Bench 4.0, Claude Code cost 2.1× as much as Pi, with no statistically detectable success-rate gap. The study attributes much of the overhead to repeatedly sending prompts, tool schemas and context. |
| 2026‑12‑02<br><sub>Research release</sub> | [**Delete the Paper, Beat the Authors: Introducing FrontierCS 2**](https://bair.berkeley.edu/blog/2026/12/02/fcs2/)<br><sub>BAIR · UC Berkeley</sub> | BAIR publicly releases 48 paper-derived computer science R&D tasks across 13 domains with evaluators and trajectories, requiring agents to beat the authors’ deleted code on every held-out metric and workload. Across 20 evaluated models, the authors report Claude Opus 5.5 leading at 28 of 48 tasks passed (58%), with 16 tasks unsolved. |
| 2026‑12‑02<br><sub>Paper</sub> | [**ReproBoundary: How Reliably Can Coding Agents Reproduce AI Research Papers?**](https://arxiv.org/abs/2612.03381)<br><sub>Sun et al. · arXiv</sub> | ReproBoundary tests 47 AI-paper replication tasks from seven conferences. The benchmark checks execution traces and recomputes metrics with frozen evaluators. Only 23.9% of 423 runs across nine agent configurations met the execution-success criteria. |
| 2026‑12‑01<br><sub>Paper</sub> | [**Freehand: The Bitter Lesson Comes to Agent Harnesses**](https://arxiv.org/abs/2612.02442)<br><sub>Zeng et al. · arXiv</sub> | The authors introduce a minimal general-purpose harness providing a shell, self-managed memory and a meter, and report outperforming Codex, Claude Code and Gemini CLI across all 11 frontier settings by 5.1 points on average at 49% lower cost. With lower-tier models, first-party preset harnesses still win. |
| 2026‑12‑01<br><sub>Model release</sub> | [**Introducing Amazon Ergo**](https://www.aboutamazon.com/amazon-ergo)<br><sub>Amazon</sub> | Amazon releases a 1.1T-parameter mixture-of-experts model with 55B active parameters and a 1M-token context. It publishes the weights under the Amazon Ergo Open-Weights License and serves the model on Bedrock. Amazon reports throughput above 400 output tokens per second on Trainium3. |
| 2026‑11‑23<br><sub>Model release</sub> | [**GLM-5.4: Toward Generalized Coding with Our First Loop Transformer**](https://z.ai/blog/glm-5.4?lang=en)<br><sub>Z.ai</sub> | Z.ai introduces a 750B flagship that loops 28 shared layers twice, with per-token update gates and reused attention caches. Its controlled 30B ablation reports gains with about 10% extra training compute and 10–14% fewer output tokens. Z.ai now lists API and Coding Plan access, and Mistral Cloud added hosting on December 2. |
| 2026‑11‑18<br><sub>Model release</sub> | [**Introducing Gemini 4 Neon**](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)<br><sub>Google DeepMind</sub> | Google reports 65.2% on Terminal-Bench 4.1, 75.8% on Agents’ Last Exam 1.1 and 70.5% on Terminal-Bench-Science. On SWE-sweep, it reports 12.8% with mini-SWE-agent versus 39% with Antigravity, underscoring the influence of the harness. The November 23 page update does not reset its November 18 launch date. |
| 2026‑11‑17<br><sub>Model release</sub> | [**Introducing GPT-6.2 Astra and Sol**](https://openai.com/index/introducing-gpt-6-2-astra-sol/)<br><sub>OpenAI</sub> | OpenAI releases its new frontier and efficient models in ChatGPT Work, Codex and the API. It reports Astra gains of 5.2 points on Agents’ Last Exam and 9 points on Terminal-Bench-Science versus GPT-6 Astra, at less than one third of the benchmark task cost. |

> **Want next week's news?** Watch the repository. Citation counts, rankings, and the weekly news picks are published with maintainer updates. [Browse past editions →](highlights/README.md)

## 📈 Live Rankings

> Last complete citation snapshot: **2026-10-17**, using Semantic Scholar and OpenAlex. Rankings are discovery aids, not quality scores; audit evidence remains independent of popularity. Last complete GitHub stars snapshot: **2026-11-08**. For papers indexed as multiple versions, retain the largest title-verified count reported by the configured sources. All yearly rankings use first public appearance year; a later venue year never moves a paper into a newer cohort.

> **Latest metric check: 2026-12-06.** Title-verified citations for 2978/3014 catalog records; 22 records retain prior verified counts and 14 records remain without a verified index count. GitHub stars refreshed for 691 records across 685 repositories. 6 configured GitHub repositories could not be refreshed; previous star counts are retained. Complete snapshot dates advance only when every relevant record is verified.

### Top Ranking Papers by Average Monthly Citations

| Paper | Venue | Date | Citations | Avg. cites/month | Code |
|:--|:--:|:--:|:--:|:--:|:--:|
| [**Kimi K3: Open Frontier Intelligence**](https://arxiv.org/abs/2607.24653) | arXiv | 2026-07 | 617 | **205.7** | [GitHub](https://github.com/MoonshotAI/Kimi-K3) · ★ 9,161 |
| [**AlphaEvolve: A coding agent for scientific and algorithmic discovery**](https://arxiv.org/abs/2506.13131) | arXiv | 2025-06 | 1849 | **115.6** | — |
| [**Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces**](https://arxiv.org/abs/2601.11868) | arXiv | 2026-01 | 843 | **93.7** | [GitHub](https://github.com/harbor-framework/terminal-bench-1) · ★ 2,631 |
| [**Towards End-to-End Automation of AI Research**](https://doi.org/10.1038/s41586-026-10265-5) | Nature 2026 | 2026-03 | 620 | **88.6** | [GitHub](https://github.com/SakanaAI/AI-Scientist-v2) · ★ 7,593 |
| [**Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory**](https://doi.org/10.3233/faia251160) | European Conference on Artificial Intelligence (ECAI) | 2025-04 | 1450 | **80.6** | [GitHub](https://github.com/mem0ai/mem0) · ★ 70,121 |
| [**Meta-Harness: End-to-End Optimization of Model Harnesses**](https://arxiv.org/abs/2603.28052) | arXiv | 2026-03 | 496 | **70.9** | [GitHub](https://github.com/stanford-iris-lab/meta-harness-tbench2-artifact) · ★ 1,265 |
| [**RRSI: Regularized Recursive Self-Improvement of Agent Harnesses**](https://arxiv.org/abs/2609.24972) | arXiv | 2026-09 | 65 | **65.0** | [GitHub](https://github.com/google-research/rrsi) · ★ 1,861 |
| [**Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models**](https://arxiv.org/abs/2510.04618) | arXiv | 2025-10 | 727 | **60.6** | [GitHub](https://github.com/ace-agent/ace) · ★ 1,492 |
| [**The Berkeley Function Calling Leaderboard (BFCL): From tool use to agentic evaluation of large language models**](https://proceedings.mlr.press/v267/patil25a.html) | Proceedings of the 42nd International Conference on Machine Learning | 2025 | 937 | **58.6** | [GitHub](https://github.com/ShishirPatil/gorilla) · ★ 13,093 |
| [**Recursive self-improvement of AI research agents**](https://arxiv.org/abs/2609.26457) | arXiv | 2026-09 | 49 | **49.0** | — |

### 🏆 Most-Cited Papers by Year

<details open markdown="1">
<summary><b>Top 12 of 2026</b> by citations</summary>

| Paper | Date | Citations | Code |
|:--|:--:|:--:|:--:|
| [**Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces**](https://arxiv.org/abs/2601.11868) | 2026-01 | 843 | [GitHub](https://github.com/harbor-framework/terminal-bench-1) · ★ 2,631 |
| [**Towards End-to-End Automation of AI Research**](https://doi.org/10.1038/s41586-026-10265-5)<br><sub>Nature 2026</sub> | 2026-03 | 620 | [GitHub](https://github.com/SakanaAI/AI-Scientist-v2) · ★ 7,593 |
| [**Kimi K3: Open Frontier Intelligence**](https://arxiv.org/abs/2607.24653) | 2026-07 | 617 | [GitHub](https://github.com/MoonshotAI/Kimi-K3) · ★ 9,161 |
| [**Meta-Harness: End-to-End Optimization of Model Harnesses**](https://arxiv.org/abs/2603.28052) | 2026-03 | 496 | [GitHub](https://github.com/stanford-iris-lab/meta-harness-tbench2-artifact) · ★ 1,265 |
| [**Self-Harness: Harnesses That Improve Themselves**](https://arxiv.org/abs/2606.09498) | 2026-06 | 172 | [GitHub](https://github.com/qzzqzzb/Self-Harness) · ★ 150 |
| [**DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks**](https://arxiv.org/abs/2607.07946) | 2026-07 | 137 | [GitHub](https://github.com/datacurve-ai/deep-swe) · ★ 1,942 |
| [**PostTrainBench: Can LLM Agents Automate LLM Post-Training?**](https://arxiv.org/abs/2603.08640) | 2026-03 | 137 | [GitHub](https://github.com/aisa-group/PostTrainBench) · ★ 632 |
| [**Externalization in LLM Agents: A Unified Review of Memory, Skills, Protocols and Harness Engineering**](https://arxiv.org/abs/2604.08224) | 2026-04 | 135 | — |
| [**ProgramBench: Can Language Models Rebuild Programs From Scratch?**](https://arxiv.org/abs/2605.03546) | 2026-05 | 128 | [GitHub](https://github.com/facebookresearch/ProgramBench) · ★ 993 |
| [**Code as Agent Harness**](https://arxiv.org/abs/2605.18747) | 2026-05 | 118 | [GitHub](https://github.com/YennNing/Awesome-Code-as-Agent-Harness-Papers) · ★ 787 |
| [**OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks**](https://arxiv.org/abs/2606.29537) | 2026-06 | 116 | [GitHub](https://github.com/xlang-ai/OSWorld-V2) · ★ 448 |
| [**SkillOS: Learning Skill Curation for Self-Evolving Agents**](https://arxiv.org/abs/2605.06614) | 2026-05 | 105 | — |

</details>

<details markdown="1">
<summary><b>Top 12 of 2025</b> by citations</summary>

| Paper | Date | Citations | Code |
|:--|:--:|:--:|:--:|
| [**AlphaEvolve: A coding agent for scientific and algorithmic discovery**](https://arxiv.org/abs/2506.13131) | 2025-06 | 1849 | — |
| [**A-MEM: Agentic Memory for LLM Agents**](https://arxiv.org/abs/2502.12110)<br><sub>Advances in Neural Information Processing Systems</sub> | 2025-02 | 1832 | [GitHub](https://github.com/WujiangXu/A-mem) · ★ 1,021 |
| [**Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory**](https://doi.org/10.3233/faia251160)<br><sub>European Conference on Artificial Intelligence (ECAI)</sub> | 2025-04 | 1450 | [GitHub](https://github.com/mem0ai/mem0) · ★ 70,121 |
| [**Why Do Multi-Agent LLM Systems Fail?**](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b1041e52d3be19f0a9bc491657488e4a-Abstract-Datasets_and_Benchmarks_Track.html)<br><sub>Advances in Neural Information Processing Systems</sub> | 2025-03 | 970 | [GitHub](https://github.com/multi-agent-systems-failure-taxonomy/MAST) · ★ 445 |
| [**The Berkeley Function Calling Leaderboard (BFCL): From tool use to agentic evaluation of large language models**](https://proceedings.mlr.press/v267/patil25a.html)<br><sub>Proceedings of the 42nd International Conference on Machine Learning</sub> | 2025 | 937 | [GitHub](https://github.com/ShishirPatil/gorilla) · ★ 13,093 |
| [**Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models**](https://arxiv.org/abs/2510.04618) | 2025-10 | 727 | [GitHub](https://github.com/ace-agent/ace) · ★ 1,492 |
| [**Group-in-Group Policy Optimization for LLM Agent Training**](https://arxiv.org/abs/2505.10978)<br><sub>Advances in Neural Information Processing Systems</sub> | 2025-05 | 725 | [GitHub](https://github.com/langfengQ/verl-agent) · ★ 2,471 |
| [**LLMs Get Lost In Multi-Turn Conversation**](https://arxiv.org/abs/2505.06120)<br><sub>International Conference on Learning Representations</sub> | 2025-05 | 720 | [GitHub](https://github.com/microsoft/lost_in_conversation) · ★ 309 |
| [**SWE-Bench Pro: Can AI Agents Solve Long-Horizon Software Engineering Tasks?**](https://arxiv.org/abs/2509.16941) | 2025-09 | 605 | [GitHub](https://github.com/scaleapi/SWE-bench_Pro-os) · ★ 579 |
| [**Darwin Godel Machine: Open-ended evolution of self-improving agents**](https://openreview.net/forum?id=pUpzQZTvGY) | 2025-05 | 597 | [GitHub](https://github.com/jennyzzt/dgm) · ★ 2,576 |
| [**Memory in the Age of AI Agents**](https://arxiv.org/abs/2512.13564) | 2025-12 | 465 | — |
| [**PaperBench: Evaluating AI's ability to replicate AI research**](https://arxiv.org/abs/2504.01848) | 2025-04 | 435 | [GitHub](https://github.com/openai/frontier-evals) · ★ 1,352 |

</details>

<details markdown="1">
<summary><b>Top 12 of 2024</b> by citations</summary>

| Paper | Date | Citations | Code |
|:--|:--:|:--:|:--:|
| [**OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments**](https://arxiv.org/abs/2404.07972)<br><sub>NeurIPS 2024</sub> | 2024-04 | 2150 | [GitHub](https://github.com/xlang-ai/OSWorld) · ★ 3,288 |
| [**τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains**](https://arxiv.org/abs/2406.12045) | 2024-06 | 2003 | [GitHub](https://github.com/sierra-research/tau-bench) · ★ 1,519 |
| [**Self-rewarding language models**](https://proceedings.mlr.press/v235/yuan24d.html) | 2024-01 | 1305 | — |
| [**HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models**](https://arxiv.org/abs/2405.14831)<br><sub>Advances in Neural Information Processing Systems</sub> | 2024-05 | 1267 | [GitHub](https://github.com/OSU-NLP-Group/HippoRAG) · ★ 4,170 |
| [**Demystifying LLM-Based Software Engineering Agents**](https://doi.org/10.1145/3715754)<br><sub>Proceedings of the ACM on Software Engineering</sub> | 2024-07 | 1178 | [GitHub](https://github.com/OpenAutoCoder/Agentless) · ★ 2,139 |
| [**VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks**](https://arxiv.org/abs/2401.13649)<br><sub>Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)</sub> | 2024-01 | 1000 | [GitHub](https://github.com/web-arena-x/visualwebarena) · ★ 490 |
| [**WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models**](https://arxiv.org/abs/2401.13919)<br><sub>Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)</sub> | 2024-01 | 937 | [GitHub](https://github.com/MinorJerry/WebVoyager) · ★ 1,128 |
| [**Automated design of agentic systems**](https://arxiv.org/abs/2408.08435)<br><sub>ICLR 2025</sub> | 2024-08 | 927 | [GitHub](https://github.com/ShengranHu/ADAS) · ★ 1,673 |
| [**MLE-bench: Evaluating machine learning agents on machine learning engineering**](https://arxiv.org/abs/2410.07095)<br><sub>ICLR 2025</sub> | 2024-10 | 805 | [GitHub](https://github.com/openai/mle-bench) · ★ 1,812 |
| [**AndroidWorld: A Dynamic Benchmarking Environment for Autonomous Agents**](https://arxiv.org/abs/2405.14573)<br><sub>International Conference on Learning Representations</sub> | 2024-05 | 780 | [GitHub](https://github.com/google-research/android_world) · ★ 1,038 |
| [**AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents**](https://arxiv.org/abs/2407.18901)<br><sub>ACL 2024</sub> | 2024-07 | 717 | [GitHub](https://github.com/StonyBrookNLP/appworld) · ★ 571 |
| [**TravelPlanner: A Benchmark for Real-World Planning with Language Agents**](https://arxiv.org/abs/2402.01622)<br><sub>International Conference on Machine Learning</sub> | 2024-02 | 622 | [GitHub](https://github.com/OSU-NLP-Group/TravelPlanner) · ★ 577 |

</details>

<details markdown="1">
<summary><b>Top 12 of 2023</b> by citations</summary>

| Paper | Date | Citations | Code |
|:--|:--:|:--:|:--:|
| [**Reflexion: language agents with verbal reinforcement learning**](https://arxiv.org/abs/2303.11366)<br><sub>NeurIPS 2023</sub> | 2023-03 | 10581 | [GitHub](https://github.com/noahshinn/reflexion) · ★ 3,462 |
| [**Tree of Thoughts: Deliberate Problem Solving with Large Language Models**](https://arxiv.org/abs/2305.10601)<br><sub>Advances in Neural Information Processing Systems</sub> | 2023-05 | 8940 | [GitHub](https://github.com/princeton-nlp/tree-of-thought-llm) · ★ 6,093 |
| [**Generative Agents: Interactive Simulacra of Human Behavior**](https://arxiv.org/abs/2304.03442)<br><sub>Proceedings of the 36th annual acm symposium on user interface software and technology</sub> | 2023-04 | 8937 | [GitHub](https://github.com/joonspk-research/generative_agents) · ★ 22,459 |
| [**Toolformer: Language Models Can Teach Themselves to Use Tools**](https://arxiv.org/abs/2302.04761)<br><sub>Advances in Neural Information Processing Systems</sub> | 2023-02 | 8628 | — |
| [**Self-Refine: Iterative refinement with self-feedback**](https://arxiv.org/abs/2303.17651)<br><sub>NeurIPS 2023</sub> | 2023-03 | 7427 | [GitHub](https://github.com/madaan/self-refine) · ★ 857 |
| [**SWE-bench: Can Language Models Resolve Real-World GitHub Issues?**](https://arxiv.org/abs/2310.06770)<br><sub>ICLR 2024</sub> | 2023-10 | 5331 | [GitHub](https://github.com/SWE-bench/SWE-bench) · ★ 6,304 |
| [**Voyager: An Open-Ended Embodied Agent with Large Language Models**](https://arxiv.org/abs/2305.16291)<br><sub>Transactions on Machine Learning Research</sub> | 2023-05 | 4506 | [GitHub](https://github.com/MineDojo/Voyager) · ★ 7,359 |
| [**AgentBench: Evaluating LLMs as Agents**](https://arxiv.org/abs/2308.03688)<br><sub>International Conference on Learning Representations</sub> | 2023-08 | 3191 | [GitHub](https://github.com/THUDM/AgentBench) · ★ 3,845 |
| [**MemGPT: Towards LLMs as Operating Systems**](https://arxiv.org/abs/2310.08560) | 2023-10 | 2989 | [GitHub](https://github.com/letta-ai/letta) · ★ 25,667 |
| [**ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs**](https://arxiv.org/abs/2307.16789)<br><sub>International Conference on Learning Representations</sub> | 2023-07 | 2893 | [GitHub](https://github.com/OpenBMB/ToolBench) · ★ 5,777 |
| [**WebArena: A Realistic Web Environment for Building Autonomous Agents**](https://arxiv.org/abs/2307.13854)<br><sub>ICLR 2024</sub> | 2023-07 | 2678 | [GitHub](https://github.com/web-arena-x/webarena) · ★ 1,653 |
| [**Gorilla: Large Language Model Connected with Massive APIs**](https://arxiv.org/abs/2305.15334)<br><sub>Advances in Neural Information Processing Systems</sub> | 2023-05 | 2266 | [GitHub](https://github.com/ShishirPatil/gorilla) · ★ 13,093 |

</details>



## 🧪 Benchmarks

<p align="center">
  <img src="assets/benchmarks.png" width="92%" alt="Figure 3 from the companion survey: What Is AI4AI? A Taxonomy">
</p>

> **1285 papers** · Survey-curated collection, newest first. Cross-collection papers may appear in more than one section.

**[Browse all 1285 papers →](catalog/benchmarks.md)** · Latest 20 shown below.

| Paper | Date | Citations | Code |
|:--|:--:|:--:|:--:|
| [**Style or Signature? Emoji Fingerprints of AI Coding Agents in Pull Requests**](https://arxiv.org/abs/2612.06172) | 2026-12 | 0 | — |
| [**Waiting for Gödel: Do Self-Improving Agents Improve at Improving?**](https://arxiv.org/abs/2612.06167) | 2026-12 | 0 | — |
| [**CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows**](https://arxiv.org/abs/2612.06015) | 2026-12 | 0 | — |
| [**Cheap Date? Measuring The Cost of Agentic AI Romance Scam**](https://arxiv.org/abs/2612.06014) | 2026-12 | 0 | — |
| [**TraceMetis: Towards Agent Comprehensibility**](https://arxiv.org/abs/2612.05953) | 2026-12 | 0 | [GitHub](https://github.com/Tencent/TraceMetis) · ★ 48 |
| [**Diagnosing State Validity in Agent-Generated Code**](https://arxiv.org/abs/2612.05893) | 2026-12 | 0 | — |
| [**Trace-Aligned Diagnostics for Agentic AI Pipelines**](https://arxiv.org/abs/2612.05659) | 2026-12 | 0 | — |
| [**HarnessTax: How Much Does the Harness Matter for Coding Agents?**](https://arxiv.org/abs/2612.05657) | 2026-12 | 0 | — |
| [**TurnMaster: A Synthetic Spoken Dialogue Benchmark for Voicebot End-Of-Turn detection**](https://arxiv.org/abs/2612.05554) | 2026-12 | 0 | — |
| [**Evaluating Enterprise Agents From the Traces They Leave**](https://arxiv.org/abs/2612.05459) | 2026-12 | 0 | — |
| [**KACoBench: Kernel-Algorithm Co-Optimization for Neural Network Inference**](https://arxiv.org/abs/2612.05286) | 2026-12 | 0 | [Project](https://kacobench.github.io/) |
| [**RubricRobustness: Evaluating the Sensitivity of Rubrics-Based Benchmarks to Simple Perturbations**](https://arxiv.org/abs/2612.05184) | 2026-12 | 0 | — |
| [**GameStation: Benchmarking Multimodal Agents on Long-Horizon Modern Games**](https://arxiv.org/abs/2612.05164) | 2026-12 | 0 | — |
| [**How to Create a Benchmark: Benchmark Best Practices in the Agentic Era**](https://arxiv.org/abs/2612.05127) | 2026-12 | 0 | — |
| [**Agent Memory Scaling Laws for Verified Trainium Kernel Generation**](https://arxiv.org/abs/2612.04978) | 2026-12 | 0 | — |
| [**The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve**](https://arxiv.org/abs/2612.04951) | 2026-12 | 0 | — |
| [**When Small Tool-Using Agents Flag a Corrupted Result Yet Act On It:A Knowledge--Action Gap on Tabular and SQL Tools**](https://arxiv.org/abs/2612.04866) | 2026-12 | 0 | — |
| [**Beyond Motion Execution: Benchmarking Embodied Agents on Wet-Lab Operations and Procedures**](https://arxiv.org/abs/2612.05836) | 2026-12 | 0 | — |
| [**When the Price Matches but the Order Changes: How Purchase Agents Use Buyer Approval**](https://arxiv.org/abs/2612.05226) | 2026-12 | 0 | — |
| [**Strong at Mathematics, Unreliable at Judgment: An Experimental Study of AI in Optimization Research**](https://arxiv.org/abs/2612.05075) | 2026-12 | 0 | — |

## 🛠️ Harness Design

<p align="center">
  <img src="assets/harness-design.png" width="92%" alt="Evidence chain for reliable harness interventions">
</p>

> **1745 papers** · Survey-curated collection, newest first. Cross-collection papers may appear in more than one section.

**[Browse all 1745 papers →](catalog/harness-design.md)** · Latest 20 shown below.

| Paper | Date | Citations | Code |
|:--|:--:|:--:|:--:|
| [**FireAnt: Efficient on-device agentic phone control**](https://arxiv.org/abs/2612.06285) | 2026-12 | 0 | — |
| [**S$^2$Mem: From Sparse Cues to Decision-Relevant Memory in Vision-Language-Action Models**](https://arxiv.org/abs/2612.06133) | 2026-12 | 0 | [Project](https://jiahangbai.github.io/S2Mem/) |
| [**A Two-Stage LLM-Driven Generalized Framework for Joint Order-Rack Optimization in RMFS**](https://arxiv.org/abs/2612.06025) | 2026-12 | 0 | — |
| [**CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows**](https://arxiv.org/abs/2612.06015) | 2026-12 | 0 | — |
| [**TraceMetis: Towards Agent Comprehensibility**](https://arxiv.org/abs/2612.05953) | 2026-12 | 0 | [GitHub](https://github.com/Tencent/TraceMetis) · ★ 48 |
| [**ESTA-Mem: Compiling Multi-Agent Trajectories into Auditable Memory for High-Resolution Visual Reasoning**](https://arxiv.org/abs/2612.05939) | 2026-12 | 0 | — |
| [**Agentic AI over Edge-Cloud Networks: Task-Centric Microservice Orchestration under Communication Constraints**](https://arxiv.org/abs/2612.05769) | 2026-12 | 0 | — |
| [**SpikeRSI: Recursive Self-Improvement for Spiking Neural Network Design**](https://arxiv.org/abs/2612.05516) | 2026-12 | 0 | — |
| [**Can LLM Agents Program Model Safety? Exploring Autonomous Safety Control in Weight Space**](https://arxiv.org/abs/2612.05484) | 2026-12 | 0 | — |
| [**Weights2Fix: Training-free maintenance of infrastructure segmentation networks by an LLM agent that edits their weights**](https://arxiv.org/abs/2612.05434) | 2026-12 | 0 | [GitHub](https://github.com/aishaajmal-sydney/weights2fix) · ★ 0 |
| [**GAPMem: Boundary-First Graph-Constrained Preference Memory Formation for Personalized LLM Agents**](https://arxiv.org/abs/2612.05422) | 2026-12 | 0 | — |
| [**Counterexample-Aware Influence Routing for Budgeted LLM Reasoning**](https://arxiv.org/abs/2612.05356) | 2026-12 | 0 | — |
| [**ExAb-OPT: Reducing Exact-Payload Exposure in LLM-Based Optimization through Executable Abstraction**](https://arxiv.org/abs/2612.05290) | 2026-12 | 0 | — |
| [**PandaProbe: Agents That Learn from Mistakes by Revising Their Own Rules**](https://arxiv.org/abs/2612.05227) | 2026-12 | 0 | — |
| [**SHARK: A Sequential Head for Agentic Roadmaps over Evolving ToolKits**](https://arxiv.org/abs/2612.05225) | 2026-12 | 0 | — |
| [**CoPlan: Interactive Floorplan Co-Design with Structured Spatial Reasoning and Adaptive Memory**](https://arxiv.org/abs/2612.05197) | 2026-12 | 0 | — |
| [**MMSearchArt: Training Unified Multimodal Deep Research Agents with Scalable Synthetic Task Mixtures**](https://arxiv.org/abs/2612.05121) | 2026-12 | 0 | — |
| [**EDGAR: Experience- and Graph-Guided Recovery for Agentic Reasoning**](https://arxiv.org/abs/2612.05065) | 2026-12 | 0 | — |
| [**Agent Memory Scaling Laws for Verified Trainium Kernel Generation**](https://arxiv.org/abs/2612.04978) | 2026-12 | 0 | — |
| [**The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve**](https://arxiv.org/abs/2612.04951) | 2026-12 | 0 | — |

## 🧠 Model Design

<p align="center">
  <img src="assets/model-design.png" width="100%" alt="Model-side interventions across plan, execute, feedback, and repair">
</p>

> **825 papers** · Survey-curated collection, newest first. Cross-collection papers may appear in more than one section.

**[Browse all 825 papers →](catalog/model-design.md)** · Latest 20 shown below.

| Paper | Date | Citations | Code |
|:--|:--:|:--:|:--:|
| [**MiniMax-M4: Scaling Model Intelligence Under Compute Constraints**](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf)<br><sub>MiniMax Technical Report</sub> | 2026-12 | — | [GitHub](https://github.com/MiniMax-AI/MiniMax-M4) · ★ 1,081 |
| [**MMSearchArt: Training Unified Multimodal Deep Research Agents with Scalable Synthetic Task Mixtures**](https://arxiv.org/abs/2612.05121) | 2026-12 | 0 | — |
| [**Learning Along the Way: Student-State Supervision for Interactive Gigapixel Pathology Image Reasoning**](https://arxiv.org/abs/2612.05599) | 2026-12 | 0 | — |
| [**VAI-1.3: Sovereign Vietnamese LLMs through Frontier-Scale Post-Training**](https://arxiv.org/abs/2612.05507) | 2026-12 | 0 | — |
| [**When Action History Overrides Vision: Understanding and Mitigating Late-Layer Copying in Multimodal Game Agents**](https://arxiv.org/abs/2612.05412) | 2026-12 | 0 | — |
| [**CURE: Coupled User-Grouped Reinforcement Learning for Cross-Domain Recommendation with Non-Overlapping Users**](https://arxiv.org/abs/2612.04785) | 2026-12 | 0 | [GitHub](https://github.com/cpark88/CURE) · ★ 0 |
| [**Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates**](https://arxiv.org/abs/2612.06252) | 2026-12 | 0 | — |
| [**LoopEngine: Recursive Self-Improvement of Generalist Robot Policies from Deployment Rollouts**](https://arxiv.org/abs/2612.06147) | 2026-12 | 0 | [GitHub](https://github.com/BofangJia/LoopEngine) · ★ 7 |
| [**Fast-RUA: Post-Training a Real-Time Robot-Use Agent**](https://arxiv.org/abs/2612.06021) | 2026-12 | 0 | — |
| [**Grounded Policy Learning for Computer Use Agents**](https://arxiv.org/abs/2612.04357) | 2026-12 | 0 | — |
| [**From Solving Ability to Solvability: A Two-Stage Verifiable Reward-based Policy Optimization Framework for Math Word Problem Generation**](https://arxiv.org/abs/2612.03981) | 2026-12 | 0 | — |
| [**Target-Entropy Direct Preference Optimization**](https://arxiv.org/abs/2612.03195) | 2026-12 | 0 | — |
| [**LOCAL: Local-Curvature Advantage Logit Regression for Scalable Policy Optimization**](https://arxiv.org/abs/2612.04462) | 2026-12 | 0 | — |
| [**MolmoWeb2: Advancing Open Visual Web Agents with Reinforcement Learning**](https://allenai.org/papers/molmoweb2)<br><sub>Ai2 Technical Report</sub> | 2026-12 | — | [GitHub](https://github.com/allenai/molmoweb) · ★ 663 |
| [**Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving**](https://arxiv.org/abs/2612.02720) | 2026-12 | 0 | — |
| [**Lumine 2: An Open Generalist Agent for Completing Full-Length AAA Games**](https://arxiv.org/abs/2612.02332) | 2026-12 | 0 | [Project](https://lumine2-ai.org/) |
| [**World Decision Model: Decision-Aware World Modeling for Reliable Long-Horizon Agents**](https://arxiv.org/abs/2612.00802) | 2026-12 | 0 | — |
| [**Personalized Query Suggestion via Reinforcement Learning with a Production Search Engine in the Loop**](https://arxiv.org/abs/2612.02013) | 2026-12 | 0 | — |
| [**DR Tulu 2: Scaling Simulated Environments for Deep Research Agents**](https://arxiv.org/abs/2612.02821) | 2026-12 | 0 | [GitHub](https://github.com/allenai/dr-tulu2) · ★ 88 |
| [**Learning to Redirect and Stop: Self-Teaching Control for Reasoning Models**](https://arxiv.org/abs/2612.00480) | 2026-11 | 0 | — |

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

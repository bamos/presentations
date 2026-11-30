# Sources and figure credits

## Beam

The primary sources are the [Beam Model Technical Report](https://reflection.ai/documents/beam-model-tech-report)
and [Introducing Beam](https://reflection.ai/blog/introducing-beam).
Page links refer to the report PDF.

| Material | Source |
| --- | --- |
| Report release date and full author list | [arXiv v1](https://arxiv.org/abs/2611.26358v1), November 19, 2026; all 229 named authors match report §9, pp. 137–138 |
| Architecture, normalization, local/global layers | Report §2.1, pp. 6–8 |
| Pre-training scaling figure and token totals | Report Figure 3 and Table 3, [p. 11](https://reflection.ai/documents/beam-model-tech-report#page=11) |
| Mid-training mixtures and context lengths | Report §3 |
| Agentic tasks, rewards, effort control, and task count | Report §§4.1.1–4.1.4 |
| RL learning curves | Report Figure 17, [p. 32](https://reflection.ai/documents/beam-model-tech-report#page=32) |
| Software-engineering task embeddings | Report Figure 18, [p. 36](https://reflection.ai/documents/beam-model-tech-report#page=36); language legend cropped for the slide |
| University-mathematics pipeline and embeddings | Report Figures 22–23, [pp. 43–44](https://reflection.ai/documents/beam-model-tech-report#page=43) |
| Alignment task families | Report §4.2 |
| Teacher routing, hidden-state transport, chunked KL, and merge result | Report §4.3, especially [§4.3.2](https://reflection.ai/documents/beam-model-tech-report#page=62), Figures 30–31, and Table 15 |
| RL scale and inference-time routing replay | Report §4.4, including Figure 33 on [p. 67](https://reflection.ai/documents/beam-model-tech-report#page=67) |
| Opening benchmark table | Report §5.1, Tables 19–22; values transcribed in `figures/evaluations.json` |
| Token-efficiency checkpoint plot | Report Figure 40, [p. 78](https://reflection.ai/documents/beam-model-tech-report#page=78) |
| Mixed precision and distributed optimizer | Report §6.4.5 |
| Sandbox architecture | Report §6.6.1, Figure 45, [p. 90](https://reflection.ai/documents/beam-model-tech-report#page=90) |
| Safety SFT/RL mixtures and reasoning rewriting | Report §§7.2.2–7.2.3 |
| Opening token-efficiency comparison, staleness plot, and platform creation count | Introducing Beam |

The two bundled blog figures are the published
[token-efficiency comparison](https://cdn.sanity.io/images/sp40emik/production/421fc4392ddd11099de35443077d3a84506c82d4-1200x675.png)
and [staleness plot](https://cdn.sanity.io/images/sp40emik/production/588ef47c6e8ec182bfb47f96b1925feeb46822bc-2054x1366.png).
The pre-training scaling plots are redrawn from the report's vector positions,
with enlarged axes and legend labels, preserving the marker and fit locations. Other report
figures preserve their published graphics; the training pipeline, RL loop,
precision diagram, task-generation pipeline, and explanatory timelines are
presentation diagrams based on the corresponding report sections.

The counts have different scopes: approximately one million retained **agentic
RL tasks**; over 100 million rollouts across **training**, including derisking
and MOPD; and over one billion **platform-wide sandbox creation requests**.
The last count is not a per-rollout multiplicity or a count of unique tasks.

## Independent index

[Elie Bakouch's Pre-training Index](https://eliebak.com/pretraining-index),
November 27, 2026 snapshot. The 23 selected values in
`figures/pretraining-index.json` use the index's default weighting and
memorization filter (threshold 2), rounded to three decimals. The data
timestamp is November 26, 2026, 19:54 UTC. Solid/hatching distinguishes base
and post-trained checkpoints; Beam's entry is post-trained.

## Other models' training pipelines and length controls

The model names link to the mechanism sources, and release dates link separately
to launch/lifecycle sources. The dates describe model releases, not report uploads.

| Model | Mechanism source |
| --- | --- |
| Mistral Large 4 | [Technical report](https://www.alphaxiv.org/abs/2611.mistral-large-4.pdf), §§4.5.1–4.5.2 |
| Kimi K3 | [Technical report](https://arxiv.org/html/2607.24653v1), §§4.1.2–4.1.3 |
| DeepSeek V4.1 Flash | [Technical report](https://arxiv.org/html/2609.19969v1), §§5.1.4 and 5.2.4, Appendix C |
| Nemotron 3 Ultra | [Technical report](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Ultra-Technical-Report.pdf), §§3.3 and 3.5; teacher count is across the program |
| Nemotron 3.5 Super | Official [specialist-teacher](https://docs.nvidia.com/nemotron/latest/nemotron/super35/rl/teachers.html) and [MOPD](https://docs.nvidia.com/nemotron/latest/nemotron/super35/rl/mopd.html) documentation; [GenRM comparison implementation](https://github.com/NVIDIA-NeMo/Gym/blob/main/resources_servers/genrm_compare/utils.py) |
| MiMo-V2.6 | [Technical report](https://arxiv.org/html/2610.11959v1), §4.3.3; [MOPD model card](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-MOPD/blob/main/README.md) |
| Inkling | [July launch post](https://thinkingmachines.ai/news/introducing-inkling/), “RL at scale”; the later Inkling 2 post describes the original model's separate branches |
| Inkling 2 Small | [November launch post](https://thinkingmachines.ai/news/inkling-2-small/), joint RL and effort conditioning |
| Cognition SWE-2 | [Cognition launch post](https://cognition.com/blog/swe-2), linear cost combining inference dollars and rollout time |

The notes retain the distinctions between token costs, group-relative bonuses,
budget thresholds, and reference-code settings. These recipes are not a
controlled comparison on a common reward scale.

## Research and external diagrams

Full citation metadata and links are maintained in `styles/references.tex`.

- PPO: [Schulman et al., 2017](https://arxiv.org/abs/1707.06347).
  GRPO: [Shao et al., 2024](https://arxiv.org/abs/2402.03300), §§4.1.1–4.1.2.
- Deliberative alignment: [Guan, Joglekar, Wallace et al., 2024](https://arxiv.org/abs/2412.16339).
  The separate rewriting stage shown here is Beam's adaptation in report §7.2.2.
- Self-distillation: [OPSD](https://proceedings.mlr.press/v306/zhao26be.html),
  [SDFT](https://proceedings.mlr.press/v306/shenfeld26a.html), and
  [SDPO](https://proceedings.mlr.press/v306/hubotter26a.html).
  Their use as extensions to this safety pipeline is a proposed direction.
- Routing replay: [Ma et al.](https://arxiv.org/abs/2510.11370v3).
  The probability scatter, three-engine diagram, and Appendix B Table 5 are
  from that paper. The multi-turn timeline illustrates Beam report Figure 33.
- Distributed optimizer: [Megatron Core documentation](https://docs.nvidia.com/megatron-core/developer-guide/0.16.0/user-guide/features/dist_optimizer.html)
  and its original [data-flow image](https://docs.nvidia.com/megatron-core/developer-guide/0.16.0/_images/data_flow.png).
  FP32 main gradients refer to the documentation's BF16 example.
- Numerical issues: [Barron et al.](https://arxiv.org/abs/2610.31642v3), first
  released October 22, 2026, and [Amos](https://arxiv.org/abs/2611.18511), first
  released November 13, 2026. The latter supplies the numerical-issue table.
- Formal verification: supplied screenshot of *When Rounding Breaks Machine
  Learning*, Robert Joseph George and Sasha Rush, November 2026.
- Distillation background: [Hinton et al.](https://arxiv.org/abs/1503.02531),
  [Kim and Rush](https://aclanthology.org/D16-1139/),
  [Agarwal et al.](https://arxiv.org/abs/2306.13649), and
  [Gu et al.](https://openreview.net/forum?id=5h0qf7IBZZ).
- Hidden-state transport: [DeepSeek-V4, §5.2.2](https://arxiv.org/html/2606.19348v1#S5.SS2.SSS2).
- Student-sampled distillation: [Kevin Lu, Thinking Machines, October 27, 2025](https://thinkingmachines.ai/blog/on-policy-distillation/),
  “Implementation” and “Pseudocode”: teacher log probabilities at student-generated
  tokens, used in an importance-sampling RL loss. The sampled-token tradeoff
  slide distinguishes token-sampling variance and behavior-policy correction
  from the separate distribution shift in stale rollout contexts.

## Illustrative calculations and artwork

The payload example assumes 16,384 **output** positions, FP32 targets, 50 output
tokens/s, and ideal bandwidth of 10 GB/s. It uses Beam's hidden dimension 5,120
and vocabulary 151,936. Payloads are 9.96 GB of logits versus 336 MB of hidden
states; ideal transfers are about 1.0 s versus 34 ms. Generation takes about
5.5 minutes under the stated rate. These are arithmetic estimates, excluding
prompt/tool positions and runtime overhead, not deployment measurements.
Keeping one FP32 teacher log-probability per output position instead requires
65,536 bytes, approximately 66 decimal kB (64 KiB). This compares retained target
values; it does not remove teacher evaluation or vocabulary normalization.

The timeline's trainer slice uses a parameter-matmul FLOP proxy described in
the notes. It is not a measured latency fraction or a chronological loss trace.
The length-cost plot illustrates budget normalization, $\lambda(e)=\kappa/B(e)$,
so both effort settings incur total cost $\kappa$ at their respective budgets.
Report §4.1.2 describes a linear penalty and effort-controlled budget without
explicitly stating this normalization; it is an illustrative parameterization.
Tradeoffs are properties of that objective, not results of a reported Beam ablation.

The Beam mark follows the [publication artwork](https://bamos.github.io/images/publications/reflection2026beam.png).
The “all the things” illustration is supplied artwork from Allie Brosh's
*Hyperbole and a Half*. Institutional logos and the book/handshake icons are
reused from the [AdvGame presentation](https://github.com/bamos/presentations/tree/main/_presentations/2026.advgame).
The chart-going-up emoji is from [Twemoji v14.0.2](https://github.com/twitter/twemoji/blob/v14.0.2/assets/svg/1f4c8.svg),
copyright Twitter, Inc. and other contributors, licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

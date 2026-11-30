# Post-training Beam presentation

## Scope and workflow

- `beam-presentation.tex` is the single source for slides and speaker notes.
  Keep each `\talkslide` and its following `\speak` together. Use stable labels.
- Preserve the agreed sequence: model and training foundation; task curation;
  RL at scale; multi-teacher on-policy distillation; closing recap.
- Make exact requested edits directly. Apply established formatting decisions
  consistently across analogous slides. Preserve unrelated work and the author's
  informal speaking voice. Keep source changes and the rebuilt publication PDF
  staged; do not commit or push unless asked.
- When publishing updates, consolidate this talk's revisions into one clean
  presentation commit and push with an explicit `--force-with-lease`. Preserve
  unrelated commits and working changes; do not accumulate intermediate PDFs
  in the branch history.
- Keep the build self-contained. Bundle the figure dependencies used by the
  active deck, and keep generated outputs in ignored directories. Do not restore
  unused slides or historical assets during a polish pass.
- Cite the technical report, model documentation, or research for factual
  claims in slides and notes. Keep source URLs and precise locators
  in `SOURCES.md`, shared reference metadata, or notes. Identify estimates and
  illustrative diagrams; do not present them as measured results.
- Audit removed content as well as additions. A formatting change must not
  silently drop a qualification, result, or meaningful distinction.

## Typography and hierarchy

- Follow the minimal AdvGame style: white background, dark Source Sans Pro text,
  large left-aligned titles, quiet gray secondary text, and restrained accents.
  Do not add title bars, decorative subtitles, or summary slogans.
- Keep student blue, teacher teal, and trainer/loss amber consistent across
  related diagrams, using the shared palette from the full-vocabulary tile figure.
  Keep box labels dark; use the accents for fills and borders.
- Keep ordinary titles on one line when practical. Fix crowding by changing the
  layout or simplifying text, rather than shrinking a single peer element.
- Use `\detail{...}` for secondary explanations and dates. In comparisons, keep
  the column headings and item headings dark; only the explanatory text is detail.
- Keep titles, body text, and peer labels consistent in size and baseline.
  Avoid terminal periods on single slide statements. Keep mathematical symbols
  in math mode and use tight approximation notation.
  In bold statistics, use `\boldmath` so symbols and digits match the text weight.
  Use `\text{...}` inside math when a number should retain the surrounding sans-serif font.
- Match the opening and closing title typography. Keep the author regular weight,
  a presentations link at the bottom, and the Beam mark on the closing slide.
- Prefer figures and compact tables over prose. Put extended explanation,
  assumptions, and limitations in speaker notes without hiding facts essential
  to interpreting the visual.

## Spacing and diagrams

- Keep internal group spacing smaller than spacing between groups. Align peer
  headings, equations, captions, and table rows. Leave visible clearance around
  box text, arrows, dividers, and citations.
- Keep matrix dimension labels close to their grid edges, with comparable small
  gaps above the columns and beside the rows. Put individual row indices on the
  opposite edge when they would push a dimension label away. Check clearance
  from arrows and preserve the same placement across shared diagram builds.
- Use quiet horizontal and vertical rules to separate genuine groups or
  comparisons. Avoid gray heading banners and unnecessary enclosing boxes.
- Preserve geometry across builds. Overlay annotations on the unchanged base;
  fade inactive content and use an opaque white backing under expanded panels.
- Zoom callouts originate from the named component or annotation. Their borders,
  circles, and connectors share one accent and stroke width. Tangent connectors
  must meet rounded borders cleanly, without arrowheads or stray line fragments.
- Use straight horizontal/vertical arrows for simple flow. Prefer a vertical
  process to a wrapping flowchart. Trace each connector from its actual source
  to its destination and leave a visible shaft between shapes.
- Equation annotations use equal-length vertical leaders and aligned labels.
  Keep leaders clear of subscripts, brackets, and fraction bars. Do not substitute
  tiny ticks or slanted leaders for a consistent annotation system.
- In architecture diagrams, distinguish repeated layers from individual
  operations. Residual additions must show a continuous bypass and unambiguous
  joins. Put their label inside the relevant group when space permits.
- Use the supplied original Megatron optimizer diagram, with BF16/FP32 annotations
  and a linked source. Keep Megatron's example and Beam's precision choices
  clearly distinguished in the notes.
- Reuse the same asynchronous-loop geometry for RL and OPD. Preserve the base
  diagram's size and position for the sandbox breakout.

## Tables, comparisons, and navigation

- Use aligned columns, consistent row padding, and a restrained Beam highlight.
  Model names are regular linked text, without book icons or italics. Dates are
  gray detail text aligned at the right.
- Advantages and disadvantages use matching dark headings, quiet rules, and a
  clear gutter. Their explanatory lines use detail typography. Show tradeoffs
  as an overlay on the mechanism being discussed.
- Active tabs use a muted green label and underline; inactive tabs are gray.
  Keep tab geometry fixed across the corresponding sequence.
- Token efficiency begins in the tabbed RL overview. The length-penalty mechanism,
  tradeoffs, and model comparison are standalone slides. Resume tabs for mixed
  precision (including the distributed optimizer) and router replay;
  softmax/KL numerics are standalone again.
- The full-vocabulary overview retains its annotated timeline. Its two detail
  tabs are `1. Efficient hidden-state transport` and `2. Efficient KL computation`.
  Keep the generation/transport comparison as a fixed-layout annotation reveal.

## References and evidence

- Use the shared book-icon reference formatter for paper citations. When the
  title identifies the work, use the author/year form immediately below the title,
  with the same compact spacing as the deliberative-alignment and PPO/GRPO slides.
- Other slide-wide citations use the shared bottom baseline. Give each cited
  distillation paper its own line. Use full titles when requested; avoid duplicate
  title/citation text. Do not scatter one-off spacing adjustments across slides.
- Use `1M+ tasks` and `100M+ rollouts` consistently in slides and notes. Preserve the report's
  exact task, rollout, and platform-count scopes in the notes and sources.
- The pre-training index includes post-trained checkpoints. Do not label its
  Beam score as a Beam Base measurement. Preserve the snapshot date and legend.
- The linear-cost slide illustrates the published mechanism without prescribing
  a coefficient schedule. Do not infer causal effects from the full-run curves.
- Transport estimates use 16,384 output tokens, FP32 targets, assumed 50 tok/s,
  and assumed 10 GB/s. Keep payload, generation, and transfer units consistent.
  These assumptions are not deployment measurements or end-to-end speedups.
- Timeline widths use illustrative rollout geometry and a teacher-head matmul
  proxy for the trainer slice. Place the KL slice between the student forward
  and backward portions, and explain the proxy in notes. Temporary-logit
  memory is `O(CV)`; hidden states and output heads remain allocated.
- Top-k uses the same selected vocabulary for both distributions. The optional
  tail term gives a coarsened KL, not an unbiased full-vocabulary estimate.

## Build and review

- See `README.md` for setup. Run `make check` after edits and `make previews`
  for a full review. Use `make preview SLIDE='label ...'` for focused iteration.
- Review the entire fresh deck and notes for a thorough polish request. Check
  argument flow, mathematical meaning, attribution, dates, units, and formatting.
- Inspect all affected pages at slide size, then enlarge dense diagrams and
  tables. Inspect neighboring slides and build-to-build transitions too.
- Successful compilation is not visual verification. Re-render and re-inspect
  after the final layout edit. Check text bounds, undefined references, image
  clipping, label collisions, and notes/handout coverage.

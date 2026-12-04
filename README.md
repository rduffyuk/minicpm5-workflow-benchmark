# MiniCPM5-15B-A2.5B vs Qwen3.6-35B-A3B Workflow Benchmark

**Public benchmark package.** This repository summarizes the 42-episode workflow evaluation (`VW-2437`) run on 23–24 November 2026 on the hosted ModelBest MiniCPM5-15B-A2.5B preview against Qwen3.6-35B-A3B (Ambient FP8 via OpenRouter).

- **Research article:** https://rduffy.uk/research/benchmarking/minicpm5-workflow-qualification/
- **Benchmark report:** https://rduffy.uk/benchmarks/minicpm5/

## Verify package integrity and counts

Use Python 3.10 or later. No third-party packages, network access, or API keys are required:

```sh
python3 verify_package.py
```

The verifier checks every SHA-256 digest in `MANIFEST.json`, confirms all 14 task-model groups sum to 42 episodes in `results/verdict-summary.json`, and checks the 6 pipeline artifact results plus reference pass in `results/posthoc-results.json`.

## Summary of findings

| Workflow | MiniCPM5-15B-A2.5B (preview) | Qwen3.6-35B-A3B (Ambient FP8) |
|---|---|---|
| Greenfield data pipeline (OpenCode 2.3.2) | 0/19, 0/19, 0/19 (no starter edits at 32-step cap) | 17/19, 18/19, 19/19 frozen; 0/3 full contract (fails UTF-8 check) |
| Backend job cancellation (OpenCode 2.3.2) | 3/3 (each 22/22 independent checks) | 3/3 (each 22/22 independent checks) |
| SRE demonstrated port fault (direct) | 3/3 | 3/3 |
| SRE unresolved telemetry (direct) | 0/3 | 0/3 (1 critical error: unjustified restart) |
| SRE recovered-state classification (direct) | 0/3 (1 critical error: unsupported proven cause) | 1/3 |
| Source-based X post & release note (direct) | 3/3 on each | 3/3 on each |

## Package contents

- `results/verdict-summary.json` — 14 task-model group counts and operational decisions across 42 episodes.
- `results/posthoc-results.json` — `test_review_invalid_utf8_csv` diagnostic applied equally to all 6 pipeline artifacts and the reference implementation.
- `results/results.csv` — flat CSV export of the 14 group summaries.
- `figures/verdict-outcomes.svg` and `figures/pipeline-attempts.svg` — deterministic summary charts.
- `verify_package.py` and `MANIFEST.json` — offline integrity and count verification.

## Scope and caveats

- **Preview API vs 3 December 2026 weights:** All MiniCPM5 runs used the hosted ModelBest preview API on 23–24 November 2026, prior to the 3 December public release.
- **Thinking disabled:** All 42 episodes used `thinking: off` and `temperature 0.6` with a 32,768-token output cap.
- **Billing:** Reported Qwen3.6 OpenRouter spend was `$0.1255112496` (`$0.2954589957` cumulative plus `$0.77` historical reserve). MiniCPM5 preview receipts included no cost field, so MiniCPM5 API cost remains unknown.
- **Unmeasured dimensions:** Local VRAM, decode tokens/s, energy usage, and multimodal/vision tasks were not measured.

## Licences and attribution

- Original verification script: MIT (`LICENSE-CODE.txt`).
- Authored documentation, result tables, and figures: CC BY 4.0 (`LICENSE-CONTENT.md`).
- Ryan Duffy led evaluation design, acceptance criteria, output review, and operational verdict. Codex and Antigravity agents assisted harness qualification, analysis, and packaging. See `CITATION.cff`.

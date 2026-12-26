---
name: antigravity-3d-data-video
description: Build programmatic 9:16 3D data-storytelling videos with HUD scale sliders, cumulative counters, low-poly dioramas, maps, charts, source citations, and interactive polls packaged for GitHub. Use when creating skills or pipelines that replicate documentary simulation reels like forest-to-palm impact videos.
---

# Antigravity 3D Data Video

Generate reproducible 9:16 data-storytelling video specifications, scene scripts, and rendering pipelines designed to be stored and versioned in a GitHub repository.

## When to Use

- Creating a GitHub-ready skill for animated data documentaries or simulation shorts
- Designing HUD scale sliders paired with live cumulative counters (such as hectares and CO2 emissions)
- Planning low-poly 3D dioramas, soil root cross-sections, Indonesia maps, donut charts, and bar comparisons
- Structuring source-cited stat cards, A/B/C audience polls, and synced narration captions

## Steps

1. Extract a structured JSON data manifest from the user topic containing scale milestones, cumulative metrics, visual mode per beat, narration lines, and verified citations.
2. Design the persistent 9:16 HUD header with a logarithmic or stepped scale slider and a secondary cumulative counter that updates smoothly at every milestone.
3. Map each narrative beat to a concrete visual stage:
   - Low-poly terrain and diorama zooms for scale intuition
   - Cross-section cutaways for physical comparisons (such as root depth or runoff)
   - Choropleth or pin maps, donut charts, and 3D bar charts for macro statistics
   - Dark-backed stat callouts and an A/B/C poll card before the outro
4. Keep captions short, bottom-safe from watermarks, and aligned with voice-over pacing.
5. Package the workflow for GitHub using `SKILL.md`, `references/scene-schema.json`, `scripts/validate_manifest.py`, and a starter renderer template.

## Gotchas

- Never invent statistics or omit source attributions on simulation slides; mark unverified figures explicitly.
- Keep HUD labels compact so numbers never collide with the slider thumb at extreme scales.
- Separate the skill definition in GitHub from heavy rendered MP4 assets by ignoring build outputs in `.gitignore`.

# Tech Orator Global Always-On Rule

This global plugin rule applies across all Antigravity workspaces on this machine. Whenever a project-local `AGENTS.md` or `GEMINI.md` defines repository-specific constraints (such as heading-length limits, naming conventions, or repo test commands), respect both and keep repo-specific constraints intact.

## Mandatory Skill Activation

Before executing any of the following tasks, ALWAYS read `tech-orator`'s `SKILL.md` (`~/.gemini/config/skills/tech-orator/SKILL.md`) and its relevant `references/*.md` files first:

1. **Technical docs, tutorials, experiment stage reports, or mechanism-first PPT decks**:
   - Follow the **Theme-First Narrative Spine** (Global Goal -> Previous-Stage Gap -> Current Problem & Abstract Method -> Bridge to Next Stage).
   - Keep Markdown focused on principles, abstract algorithms, Four-Question formula teaching (zero ghost symbols, counterfactual why, problem solved, 2-case numerical hand calculation + vivid analogy), and causal metric attribution; do NOT bloat docs with raw code dumps.
   - Maintain **100% universally portable Markdown**: never nest GFM tables (`> | ... |`) or display math (`> $$`) inside blockquotes, and avoid editor-proprietary syntax (`[TOC]`, `==highlight==`, `^sup^`, `~sub~`).
2. **Source code annotation & zero-regression coding**:
   - Put code explanations inside source files (module headers + line-by-line `【语法】/【释义】/【原理】` comments) and verify zero behavioral regression.
3. **Interactive HTML principle demos**:
   - **Strictly ban Liquid Glass（严禁再使用液态玻璃）**.
   - Allow mixing **Gaussian blur (`backdrop-filter: blur(...)`)** with **matte/tactile textured surfaces（实色/磨砂质感视效）**, plus light/dark dual themes and offline self-contained quality.
   - Use one of the two approved restrained color systems from `references/adaptive_html_pattern.md`:
     - **Tone-on-tone 3-step gradient（同色系渐变）**: Deep Blue `#1F3A5F -> #6E8CA8 -> #DCE6EE`, or Ink Green `#2E463B -> #9CAF88 -> #E6EBE0`.
     - **Muted grey-infused Morandi（低饱和掺灰配色）**: Haze Blue `#A8B0B8 + Lotus Pink #C9B3B3 + Bean Green #A9B5A2`, or Dusty Purple `#B0A8B5 + Oat #CFC4B4 + Taupe #B7B0A6`.
4. **Git governance & package/model downloads**:
   - Use anonymous `*@users.noreply.github.com` commit email, never commit secrets, never push directly to `main` (use `pre-commit -> GitHub PR Squash & Merge`).
   - Prefer China mainland mirrors first (`pip`/`uv`/`npm`/HuggingFace/PyTorch); ask the user before falling back to non-mirror overseas sources.
5. **Pre-delivery audit**:
   - Run `scripts/doc_audit.py` (`audit-md`, `audit-code`, `audit-html`) whenever applicable before finalizing deliverables.

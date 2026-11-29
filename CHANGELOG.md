# Changelog

All notable changes to unboringspec. Versions follow [semantic versioning](https://semver.org); while the major
version is 0, a minor release can change behaviour or options. The JSON contracts have their own versions.

## 0.5.0

First release on PyPI: `uv tool install unboringspec`. What `main` does today:

**The review page**
- An attention-ranked page for a spec: what needs your call first (including the calls the analysis leaves to you),
  decisions as cards to approve or question, risks, open questions, and the scope and plan.
- Every claim cites the exact line it comes from, one click away.
- Diagrams: a system map, the main flow, the data model and the task graph (Mermaid).
- *What changed* between iterations of a spec, and *Your last review*, following up what you asked for.
- Your review goes back to your agent, which applies it with the framework's own commands; unboringspec never edits
  your spec.
- In English and Spanish (`--lang es`), light and dark, and themeable with an `unboring.css` in your project.

**The podcast**
- Two hosts, a guide and a skeptic, talk the spec through, in seven tones or one you describe.
- Voices are generated on your machine:
  - natural voices with Kokoro, in 8 languages;
  - otherwise the system voices: macOS, Windows (modern voices too), Linux.
- English product names and jargon are said in English, even in other languages.
- A cast of voices picked at random, with blends and pitch variants.
- Chapters: jump straight to what you must decide. The MP3 carries them as ID3 chapters too.
- A player with the speed always in sight.

**Frameworks and agents**
- Frameworks: spec-kit, OpenSpec, and generic Markdown specs.
- Agent mode through skills for Claude Code and GitHub Copilot (both tested end to end), Codex, Cursor and Gemini.
- API mode for CI with any model LiteLLM supports.
- Published contracts for the analysis and the podcast script (`insights.v1`, `podcast.v1`).

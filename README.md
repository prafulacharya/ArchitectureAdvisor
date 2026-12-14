# Architecture Advisor Agent

An AI assistant any Embitel Digital Solutions team can use to design a new project or to review and scale an existing one. It works in two modes:

- **Design (new projects):** Interview → Recommend → Deliver (decision record, diagram, starter repo, risks).
- **Review & Scale (existing projects):** Describe → Assess → Deliver (prioritized fixes, target architecture, migration plan).

![Two modes](docs/diagrams/architecture-advisor-two-modes.png)

## Ground rule: no client material

The agent works only from Embitel-owned knowledge. Describe your system in general terms. **Never paste client code, configs, diagrams, data or secrets.** The agent warns you and refuses input that looks like code, config or credentials.

## Status

Early version 1, under active development. Both modes are skeletons and run against an offline stub, so they don't call any AI service yet.

## Quick start (Windows, PowerShell)

```powershell
git clone https://github.com/prafulacharya/ArchitectureAdvisor.git
cd ArchitectureAdvisor
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
pytest
architecture-advisor review "Three services behind an API gateway; reports are slow and the cloud bill is rising."
```

If `Activate.ps1` is blocked, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, or call `.venv\Scripts\python.exe` directly.

## Configuration

Copy `.env.example` to `.env`. `LLM_PROVIDER` picks the AI service. Today only `echo`, an offline stub, is available. To add a real provider, write an adapter that implements `LLMClient` in `src/architecture_advisor/llm/` and register it in `factory.py`. The modes never call a provider directly, so nothing else changes.

## Layout

```
docs/diagrams/     How the two modes work (PNG, SVG, Mermaid)
src/architecture_advisor/
  modes/           design.py (Mode 1), review.py (Mode 2)
  llm/             Provider-agnostic LLM interface + offline echo stub
  guardrails.py    Blocks pasted code, config and secrets
  cli.py           Command-line entry point
knowledge/         Embitel-owned reference architectures, guides, checklists
templates/         Starter-repo templates
tests/             Pytest tests
```

## Contributing

| Area | Where |
| --- | --- |
| Agent logic, prompts, quality checks | `src/architecture_advisor/modes` |
| Reference architectures, decision guides, review checklist | `knowledge/` (read its README first) |
| Interface (Teams bot or web chat), outputs, starter templates | `templates/` and new interface code |

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Sales Enablement Manager Agent: See after which answer your customers go silent and send a better one. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Sales Enablement Manager: better answers to the questions buyers ask most

AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>See after which answer your customers go silent and send a better one.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/sales-enablement-manager-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of count_questions.py on five invented chats: which questions come up, how long people wait and where they go silent." width="100%"></picture></p>

</div>

**Sales Enablement Manager Agent** is a free, open-source AI agent skill. It counts which questions come up in your exported chats and after which answer customers go silent, with twenty replies written out. It also turns what sales reps actually face into talk tracks, reply templates and leave-behinds. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Twenty replies, each for chat and email</h3>

<img align="right" src="assets/row-1.svg" alt="Twenty replies, each for chat and email: quoted from the worked example" width="470">

A price alone ends a conversation, so each reply asks one thing back.

<br clear="all">

<h3>No name without written consent</h3>

<img align="right" src="assets/row-2.svg" alt="No name without written consent: a captured run" width="470">

A customer name or a leftover bracket in sales material is caught before it goes out.

<br clear="all">

<h3>One sample before the whole set</h3>

<img align="right" src="assets/row-3.svg" alt="One sample before the whole set: quoted from the worked example" width="470">

It plans five pieces and writes the first for approval before it makes the rest.

<br clear="all">

**What it won't do:** one deal's call brief or follow-up (use the [Account Executive Agent](https://github.com/bhaweshtibrewal/account-executive-agent)) or first-touch outreach (use the [Sales Development Representative Agent](https://github.com/bhaweshtibrewal/sales-development-representative-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**After which answer do your customers go silent?** Export a few chats and count:

```text
$ python3 scripts/count_questions.py --me Mira scripts/sample-chats/*.txt
reply  question                           chats  no answer  silent after  usual wait
    1  What does it cost?                     4          0             2         3 h
    3  Send me details                        1          0             1      28 min
    6  Is my data safe?                       1          1             0           -
```

Shortened. It never prints a name or a message. The number on the left is the reply to use: twenty are written out, each for
chat and for email. Run it inside `skills/sales-enablement-manager-agent/`.

- Counts the questions in your exported chats and shows where people go silent.
- Gives you twenty written replies, each in a short chat form and a longer email form.
- With reps, starts from them: an interview guide and a style file built from their own words.
- Ships a plan with one sample, then builds the rest after approval. Copy is approved before design.
- Writes talk tracks, objection sheets and one-page leave-behinds.
- Supports each account meeting with a meeting window: a preparation map as one table in order of work and a meeting-day kit for before, during and after.
- Keeps customer names out of writing unless that customer agreed in writing.
- Ships `scripts/name_guard.py` to flag unconsented names, personal greetings and unfilled placeholders.
- Writes competitor talk tracks with our wins first, their strengths last and every claim sourced, dated and fair.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/sales-enablement-manager-agent
cd sales-enablement-manager-agent/skills/sales-enablement-manager-agent
python3 scripts/count_questions.py --me Mira scripts/sample-chats/*.txt
cd "$(git rev-parse --show-toplevel)/examples"
python3 ../skills/sales-enablement-manager-agent/scripts/name_guard.py --names customers.txt leave-behind.md | grep -E "consent|placeholder"
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/sales-enablement-manager-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add sales-enablement-manager -- npx -y bhaweshtibrewal-crew --only sales-enablement-manager-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste, before any question. Then the skill reads `.crew/profile.md` (shared by every
crew member) and `.crew/sales-enablement-manager-agent.md` if they exist, asks at most 3 short questions with defaults and offers to save the
answers. They are your price and what is in it, how long it takes and where a private list of customer names is kept. Skip any question, or say "reconfigure" later. No secrets are stored, only
environment variable names.

## How it works

1. The skill is one folder: `skills/sales-enablement-manager-agent/SKILL.md`.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one small Python script (standard library, no network): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers or quotes.
- One next step per reply. A price never goes out alone.
- A customer's name goes into writing only with that customer's written consent. Without it: the story, no name.
- Never state a price, a time or a guarantee nobody has confirmed. A gap stays visible as `<...>`.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- Building reply templates for questions reps get every day.
- Writing a talk track or objection sheet for an offer.
- Making a one-page leave-behind.
- Preparing a field rep for an account meeting.
- Turning reps' own notes into a playbook.
- Checking whether customer names may appear in material.

## Example prompts

```text
Here are notes from a session with our three sales reps and two of their best follow-up messages. Draft a plan for
reply templates and a leave-behind with one sample template. Then run the name check on it.

Our rep meets a mid-sized account on Thursday with four people from their side. Build the preparation map and the
meeting-day kit. Keep the window open for 10 days after.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Sales Enablement Manager Agent is one folder in the open Agent Skills format (`skills/sales-enablement-manager-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install sales-enablement-manager-agent@bhaweshtibrewal` or copy `skills/sales-enablement-manager-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/sales-enablement-manager-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/sales-enablement-manager-agent
mkdir -p ~/.agents/skills && cp -R sales-enablement-manager-agent/skills/sales-enablement-manager-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Sales Enablement Manager Agent?

Sales Enablement Manager Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It counts which questions come up in your exported chats and after which answer customers go silent, with twenty replies written out. It also turns what sales reps actually face into talk tracks, reply templates and leave-behinds.

### Is Sales Enablement Manager Agent a Claude skill?

Yes. Sales Enablement Manager Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Sales Enablement Manager Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Sales Enablement Manager Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/sales-enablement-manager-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Sales Enablement Manager Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Sales Enablement Manager Agent installed?

Run `npx skills add bhaweshtibrewal/sales-enablement-manager-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Sales Enablement Manager Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install sales-enablement-manager-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/sales-enablement-manager-agent
/plugin install sales-enablement-manager-agent@sales-enablement-manager-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/sales-enablement-manager-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/sales-enablement-manager-agent
cp -R sales-enablement-manager-agent/skills/sales-enablement-manager-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/sales-enablement-manager-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/sales-enablement-manager-agent/SKILL.md  the workflow (Agent Skills format)
AGENTS.md                         the same workflow for other agents
skills/sales-enablement-manager-agent/references/   twenty replies, leave-behind, meeting kit, rep interview
skills/sales-enablement-manager-agent/scripts/   name_guard.py (names and gaps), count_questions.py (chats)
tests/                            plain-assert tests (python3 tests/run_all.py)
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/sales-enablement-manager-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/sales-enablement-manager-agent/issues/new?template=agent-got-it-wrong.yml&agent=Sales%20Enablement%20Manager%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/sales-enablement-manager-agent/edit/main/skills/sales-enablement-manager-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Sales Enablement Manager Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)

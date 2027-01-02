<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Chief Revenue Officer Agent: Know which accounts to write to this week, with a link or a day behind every yes. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Chief Revenue Officer: spend your week on the accounts that are worth it

AI CRO agent: an AI agent skill for any AI assistant or agent.

<h3>Know which accounts to write to this week, with a link or a day behind every yes.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.6.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/chief-revenue-officer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of first_accounts.py on invented accounts: three are worth a message this week, seven places stay empty, three need one answer first." width="100%"></picture></p>

</div>

**Chief Revenue Officer Agent** is a free, open-source AI agent skill. It ranks the accounts to write to this week and counts a yes without a link or a day as unknown. It also plans revenue motions and a privacy-safe CRM, keeps a sourced talk track register and reviews sales and support work without ever quoting a price. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>A guess is not a yes</h3>

<img align="right" src="assets/row-1.svg" alt="A guess is not a yes: a captured run" width="470">

A yes without a link or a day counts as unknown, whether it is yours or the AI's.

<br clear="all">

<h3>A first line for each reason</h3>

<img align="right" src="assets/row-2.svg" alt="A first line for each reason: quoted from the worked example" width="470">

It starts from what you know about them, not from your product.

<br clear="all">

<h3>No forecast until there is data</h3>

<img align="right" src="assets/row-3.svg" alt="No forecast until there is data: quoted from the worked example" width="470">

In month one it tracks weekly activity instead of inventing a revenue target.

<br clear="all">

**What it won't do:** follow-ups on one deal (use the [Account Executive Agent](https://github.com/bhaweshtibrewal/account-executive-agent)) or lead quality records (use the [Revenue Operations Analyst Agent](https://github.com/bhaweshtibrewal/revenue-operations-analyst-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**Which ten accounts do you write to this week?** It looks up five signals, writes the link beside each yes and runs one file:

```text
$ python3 scripts/first_accounts.py scripts/accounts.csv --today 2026-04-03 --words "monthly report, spreadsheet"
WRITE TO THESE THIS WEEK (3 of 10 places)
  1. AG-01  12 points: came to you, opened a second office 14 days ago, has the problem, can pay alone
...
ANSWER ONE QUESTION FIRST (they may belong in the list)
     AG-07  7 points now, up to 10: do they have the problem today?
            search: site:ag-seven.example ("monthly report" OR "spreadsheet")
...
A YES WITH NO PROOF, counted as unknown. Add the link or the day you saw it
     AG-11: problem_seen
```

A guess never gets a place in the list, whether it is yours or the AI's. It prints the search for the one fact that is missing, leaves places empty when nobody deserves them and after 20 contacts shows
which signals went with a reply in your own list. Run it inside `skills/chief-revenue-officer-agent/`.

The Chief Revenue Officer agent runs revenue for a founder with no sales team, and for a small team too.

1. **First accounts.** Five signals with points, a cut-off, a week for one person and a script that ranks the list.
2. **State check.** What is true today: sign-up, payments, pricing, proven integrations.
3. **Talk track register.** Every sentence sales and support may say, with its source and the condition that keeps it true.
4. **Revenue plan, with a team.** Motions, owners, first steps and the decisions the owner must take.
5. **CRM design.** A spreadsheet CRM with clear stages and strict privacy rules.
6. **Plans and reviews.** Tasks for the sales and customer success leads, then a review of what they return.
7. **Revenue metrics and forecast.** Coverage, stage conversion, win rate, cycle length and churn with formulas, plus a commit, best case and pipeline forecast. A deal with no next step counts as zero.
8. **First 90 days.** With an empty CRM it sets activity measures, not a revenue target.
9. **Weekly review.** Conversion by stage against the last four weeks, the forecast move with its why, support clocks and feedback.

It writes Markdown files in your project. It never sends a message or quotes a price.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/chief-revenue-officer-agent
cd chief-revenue-officer-agent/skills/chief-revenue-officer-agent
python3 scripts/first_accounts.py scripts/accounts.csv --today 2026-04-03 --words "monthly report, spreadsheet" | head -14
python3 scripts/first_accounts.py scripts/accounts.csv --today 2026-04-03 | grep -A 1 "NO PROOF"
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/chief-revenue-officer-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only chief-revenue-officer-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste, before any question. Then the skill reads `.crew/profile.md` (shared by every
crew member) and `.crew/chief-revenue-officer-agent.md` if they exist, asks at most 3 short questions with defaults and offers to save the
answers. They are how many first messages you can write in a week, where your leads arrive and which number you count. Skip any question, or say "reconfigure" later. No secrets are stored, only
environment variable names.

## How it works

1. The skill is one folder: `skills/chief-revenue-officer-agent/SKILL.md` plus 6 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one small Python script (standard library, no network): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers, customers, logos or quotes.
- Plan and review. Never send, post or call. A person sends every message after reading it.
- Every product sentence a buyer hears must be true today and carry its source.
- No price or discount the founder has not written down. One deal's price talk belongs to the Account Executive Agent.
- No target without a baseline. No forecast under ten closed deals.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "We open sign-ups next week. Which accounts should we chase first?"
- "Design our CRM. We use a spreadsheet, not a paid tool."
- "Run the weekly sales and customer review."
- "A prospect wants a discount for a big rollout. What do we do?"
- "Review these outreach drafts before they go to the founder."
- "What may our sales team say about security today?"

## Example prompts

```text
We sell a scheduling tool to clinics. Sign-ups open next Monday. Write the revenue plan and the first week's tasks
for sales and customer success.

Design a CRM in Google Sheets for a two-person sales team. Keep personal data rules strict.

A prospect asks for 30% off for 200 seats. Draft the reply and the decision item for the founder.

Run the pipeline review and the sales forecast for this week from crm.xlsx. Explain every move.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Chief Revenue Officer Agent is one folder in the open Agent Skills format (`skills/chief-revenue-officer-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/chief-revenue-officer-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install chief-revenue-officer-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/chief-revenue-officer-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only chief-revenue-officer-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/chief-revenue-officer-agent
mkdir -p ~/.agents/skills && cp -R chief-revenue-officer-agent/skills/chief-revenue-officer-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Chief Revenue Officer Agent?

Chief Revenue Officer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It ranks the accounts to write to this week and counts a yes without a link or a day as unknown. It also plans revenue motions and a privacy-safe CRM, keeps a sourced talk track register and reviews sales and support work without ever quoting a price.

### Does Chief Revenue Officer Agent work with my AI assistant?

Yes. Chief Revenue Officer Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Chief Revenue Officer Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Chief Revenue Officer Agent installed?

Run `npx skills add bhaweshtibrewal/chief-revenue-officer-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Chief Revenue Officer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install chief-revenue-officer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/chief-revenue-officer-agent
/plugin install chief-revenue-officer-agent@chief-revenue-officer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/chief-revenue-officer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/chief-revenue-officer-agent
cp -R chief-revenue-officer-agent/skills/chief-revenue-officer-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/chief-revenue-officer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/chief-revenue-officer-agent/SKILL.md          the workflow (Agent Skills format)
skills/chief-revenue-officer-agent/references/       playbooks, templates and checklists
AGENTS.md                         the same workflow for other agents
skills/chief-revenue-officer-agent/scripts/   the script the skill runs, with sample data beside it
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
pip install skills-ref && agentskills validate skills/chief-revenue-officer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/chief-revenue-officer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Chief%20Revenue%20Officer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/chief-revenue-officer-agent/edit/main/skills/chief-revenue-officer-agent/SKILL.md), change it and press the green button. GitHub makes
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

Chief Revenue Officer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)

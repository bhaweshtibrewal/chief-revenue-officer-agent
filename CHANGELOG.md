# Changelog

All notable changes to Chief Revenue Officer are listed here. Versions follow semantic versioning.

## v0.6.3

- `first_accounts.py` reads a file with semicolons or tabs and a file saved as UTF-16, the way many spreadsheets save it. Before, it said that every column was missing or that the file could not be read.

## v0.6.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.6.1

- The page has a new title: "Chief Revenue Officer: spend your week on the accounts that are worth it". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.6.0

- New: a yes needs a place. With the columns `problem_seen`, `trigger_seen` and `pays_seen`, `first_accounts.py` counts a yes without a link or a day as unknown and names it, so a guess never gets a place in the list.
- New: `--words` and a `site` column print the search to paste for each open question.
- `references/first-accounts.md` says for each signal where to look first, what to search and when it is a no, with a rule of thumb for who can pay alone at your price.
- Files without the new columns work as before, with a line that says each yes is taken on trust.

## v0.5.0

- New: `scripts/first_accounts.py` ranks a list of accounts by five signals, names the one fact to look up where it would
  change the answer, leaves places empty and after 20 contacts shows which signals went with a reply. Tests included.
- New: `references/first-accounts.md` has the points, the cut-off, the week for one person and a first line per signal.
- Changed: a founder with no sales team is the default. Plans for a sales lead and a success lead moved to a reference.
- `SKILL.md` is shorter and gives a first result before it asks anything.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `chief-revenue-officer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.

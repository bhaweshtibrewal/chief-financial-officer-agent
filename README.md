<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Chief Financial Officer Agent: Know the day your money runs out and which one change moves it most. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Chief Financial Officer: know how long your money lasts and what changes it

AI CFO agent for startups: an AI agent skill for any AI assistant or agent.

<h3>Know the day your money runs out and which one change moves it most.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/chief-financial-officer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of cash_out.py on an invented plan: the money is gone in 271 days, not in the 19.1 months of the usual sum. Then what one bad event does and what one change buys." width="100%"></picture></p>

</div>

**Chief Financial Officer Agent** is a free, open-source AI agent skill. It tells you on which day the money runs out, which event would bring that day closer and which single change moves it most. It also checks what a launch could cost and puts one spend decision at a time in front of you. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>How many customers keep you above zero</h3>

<img align="right" src="assets/row-1.svg" alt="How many customers keep you above zero: a captured run" width="470">

It says what you keep of each payment and how many new customers a month you need.

<br clear="all">

<h3>Every limit checked before launch</h3>

<img align="right" src="assets/row-2.svg" alt="Every limit checked before launch: quoted from the worked example" width="470">

Each provider's limit is set beside today's usage, so you see which one runs out first.

<br clear="all">

<h3>A question you answer with a letter</h3>

<img align="right" src="assets/row-3.svg" alt="A question you answer with a letter: quoted from the worked example" width="470">

Each decision comes with options, a recommendation, its cost and the source it was read from.

<br clear="all">

<h3>Numbers marked measured or planned</h3>

<img align="right" src="assets/row-4.svg" alt="Numbers marked measured or planned: quoted from the worked example" width="470">

Runway and margin say which figures were measured and which are planning guesses.

<br clear="all">

**What it won't do:** bookkeeping or tax filing (use a qualified accountant), raising money (use the [Investor Relations Agent](https://github.com/bhaweshtibrewal/investor-relations-agent)) or unpaid invoices, the ledger and renewals (use the [Finance Manager Agent](https://github.com/bhaweshtibrewal/finance-manager-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The skill turns your coding agent into the head of finance for one founder or a small company. It:

0. Walks dated bills, tax, contracts and payouts day by day and names the day the cash ends (`scripts/cash_out.py`).

1. Runs a cost exposure check before a launch: every provider limit, the unit cost of your main job and how many
   users fit before something stops or bills.
2. Frames each spend decision with options, a recommended pick and its risk in one line.
3. Builds a monthly finance pack where every figure has a source and a date.
4. Walks a seven-step readiness list (including tax at checkout and a refund and chargeback test) before the company takes its first payment.
5. Adds unit economics and runway: cost per active account, margin per plan, contribution after payment fees and months of runway, with base, slow and fast scenarios.
6. Keeps a list of plain questions for your accountant, including tax at checkout.
7. **Self-setup.** On first use it reads `.crew/profile.md` and `.crew/chief-financial-officer-agent.md`, works first and offers to save your answers after (never a secret, never over your edits).

The references folder holds the cost exposure template, the cash calendar, the spend decision template, the finance pack
with its scenario table and review check, a unit economics and runway guide and a worked example.

</details>

<details>
<summary><b>Repeat the run on this page</b></summary>

The run is captured from the files in this repo and shortened. To repeat it:

```bash
git clone https://github.com/bhaweshtibrewal/chief-financial-officer-agent
cd chief-financial-officer-agent/examples
python3 ../skills/chief-financial-officer-agent/scripts/cash_out.py plan.csv
```

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/chief-financial-officer-agent
cd chief-financial-officer-agent/examples
python3 ../skills/chief-financial-officer-agent/scripts/cash_out.py plan.csv | sed -n "3,6p;9,12p;15,19p"
python3 ../skills/chief-financial-officer-agent/scripts/cash_out.py plan.csv | tail -3
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/chief-financial-officer-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only chief-financial-officer-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

The skill works first and sets up later. It asks for the balance, what goes out and what comes in. After the first result it can save
your answers in `.crew/chief-financial-officer-agent.md`, next to `.crew/profile.md` (shared by every crew member), when you agree. Say "reconfigure"
later to change them. No secrets are stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/chief-financial-officer-agent/SKILL.md` plus reference files that load only when a step needs them and one standard-library script.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown plus one small standard-library Python script: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Quote a price or a limit from the provider's own page or the account, with the date you read it.
- Income that is not signed or not yet there is planning. Never present it as money.
- Spend nothing, sign up for nothing and contact no bank, investor or tax office.
- Tax and legal points are questions for an accountant or a lawyer, never answers from you.
- Never print a secret, a card number or bank details. Short, plain sentences.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "We open sign-up next week. What could strangers cost us, and what stops it?"
- "Do we need to move to a paid plan for this?"
- "Prepare the finance pack for last month."
- "We want to start charging. What has to be true first?"
- "Which tax or filing questions should we take to an accountant?"
- "How many months of runway do we have, and what is our margin per plan?"

## Example prompts

```text
We open sign-up on Monday. Run a cost exposure check on our providers.
Our database is close to its free limit. Write the spend decision.
Build the finance pack for last month from these bills and usage numbers.
Work out our burn rate, runway and gross margin per plan. Add base, slow and fast scenarios.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Chief Financial Officer Agent is one folder in the open Agent Skills format (`skills/chief-financial-officer-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/chief-financial-officer-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install chief-financial-officer-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/chief-financial-officer-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only chief-financial-officer-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/chief-financial-officer-agent
mkdir -p ~/.agents/skills && cp -R chief-financial-officer-agent/skills/chief-financial-officer-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Chief Financial Officer Agent?

Chief Financial Officer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It tells you on which day the money runs out, which event would bring that day closer and which single change moves it most. It also checks what a launch could cost and puts one spend decision at a time in front of you.

### Does Chief Financial Officer Agent work with my AI assistant?

Yes. Chief Financial Officer Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Chief Financial Officer Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Chief Financial Officer Agent installed?

Run `npx skills add bhaweshtibrewal/chief-financial-officer-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Chief Financial Officer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install chief-financial-officer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/chief-financial-officer-agent
/plugin install chief-financial-officer-agent@chief-financial-officer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/chief-financial-officer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/chief-financial-officer-agent
cp -R chief-financial-officer-agent/skills/chief-financial-officer-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/chief-financial-officer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/chief-financial-officer-agent/SKILL.md          the workflow (Agent Skills format)
AGENTS.md                         the same workflow for other agents
skills/chief-financial-officer-agent/scripts/cash_out.py   the day by day walk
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
pip install skills-ref && agentskills validate skills/chief-financial-officer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

<details>
<summary><b>More</b></summary>

## What the script does not see

`cash_out.py`: It does not see a bill you did not write down, tax on profit or currency moves. New customers and leaving are averages.

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/chief-financial-officer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Chief%20Financial%20Officer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/chief-financial-officer-agent/edit/main/skills/chief-financial-officer-agent/SKILL.md), change it and press the green button. GitHub makes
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

Chief Financial Officer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)

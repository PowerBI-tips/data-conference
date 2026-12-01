# Workshop Outline: Agentic Development to the MAX

## Session at a glance
- Power Conference 2026, Prague. Pre-conference workshop.
- December 2, 2026. 9:00 to 17:00. Times match the agenda in the root README.
- Clarion Congress Hotel Prague.
- Level 200 to 300. Intermediate and experienced.
- Rhythm: seven blocks. After setup, each block is about 30 minutes of teaching, then a 30-minute hands-on lab.
- Main talking points are for people new to agents.
- "Tip:" bullets are for medium and advanced users. Drop them in as you go.

## Who this is for
- Power BI developers who tried GitHub Copilot but have no structured workflow yet.
- Fabric developers and data engineers who want to see where MCP servers fit.
- Tech leads and architects who want hands-on evidence before recommending agentic tools.

## What attendees leave with
- A working skills.md blueprint for their own Power BI and Fabric projects.
- Hands-on time with GitHub Copilot and MCP across apps, modeling and reporting.
- A decision map: where agents speed you up, where they add risk.
- Prompt templates and code snippets they can use the next day.

## Pre-work and prerequisites (send before the day)
- Laptop
  - Admin rights to install software. A personal laptop is strongly recommended.
  - Windows 11 for Labs 1, 3, and 4, which use Power BI Desktop.
  - Mac users can do Labs 2, 5, and 6 on their own machine (Fabricator has an Apple Silicon build).
- Accounts and licenses
  - GitHub account with GitHub Copilot. Pro minimum. Pro+ recommended for heavy agent use, downgrade after.
  - Copilot "MCP servers in Copilot" policy enabled (business and enterprise accounts need an admin to turn it on).
  - Power BI / Fabric account in a tenant that allows Fabric apps and Power BI Desktop for Apps.
  - Access to a shared Fabric workspace on Fabric capacity, with Build permission on the workshop semantic model.
  - Optional: Claude or Codex subscription.
- Installs
  - Power BI Desktop, November 2026 release or later.
  - Preview feature on: Settings > Preview features > Power BI Desktop for Apps.
  - VS Code, latest version, with GitHub Copilot Chat and permission to install extensions and agent plugins.
  - Rayfin Fabricator, latest release: https://spatney.github.io/rayfin-fabricator/
  - Node.js 22.12 or later, npm, Git. Node 22.12 is the minimum for every lab.
  - This repo cloned with Git, ideally to C:\repos\data-conference. Lab 3 expects that path.
  - Optional, to save lab time: the Skills for Fabric powerbi-authoring plugin in VS Code (Lab 3 section 1 walks through it) and the report CLI for Lab 4 (npm install -g @microsoft/powerbi-report-authoring-cli@latest).
  - Do not install the Power BI Modeling MCP extension for VS Code. The powerbi-authoring plugin starts the same server, and two servers with the same tools make the agent pick the wrong one.
  - GitHub Copilot CLI is optional. Lab 3 shows it as a second way to install the plugin.
- Quick self-check before arriving
  - Open Power BI Desktop and sign in.
  - Open VS Code, open Copilot Chat, switch to Agent mode.
  - Launch Fabricator and finish its setup screen.
  - Run node --version and git --version.

## Materials (provided by instructor)
- Workshop repo with lab instructions, prompts and starter files: https://github.com/PowerBI-tips/data-conference
- Sample semantic model published to the workshop Fabric workspace.
- The Contoso 1M PBIP (report plus semantic model as text files) in lab3/model.
- Brand theme JSON for the report lab: lab4/assets/ContosoPrague.json.
- Starter skills.md blueprint and prompt library (coming soon).
- Slide decks and a printed or PDF cheat sheet of commands and prompts.
- Catch-up files: a finished Overview page in lab4/reference/ and the local mode change in lab6/reference/local-mode/.

## Labs
1. Lab 1: Building an App in Power BI Desktop (Schedule Builder). Block 2, 10:15 to 10:45. [lab1/README.md](lab1/README.md)
2. Lab 2: Session Takeaway Card Maker. Block 3, 11:30 to 12:00. [lab2/README.md](lab2/README.md)
3. Lab 3: MCP servers to shape the model. Block 4, 13:30 to 14:00. [lab3/README.md](lab3/README.md)
4. Lab 4: PBIP build reports. Block 5, 14:30 to 15:00. [lab4/README.md](lab4/README.md)
5. Lab 5: Build from a Rayfin template in VS Code (Semantic Directory). Block 6, 15:30 to 16:00. [lab5/README.md](lab5/README.md)
6. Lab 6: IBCS Trainer game. Block 7, 16:30 to 17:00. [lab6/README.md](lab6/README.md)

## Schedule
- 9:00 to 9:30: Block 1. Setup, Wi-Fi, self-check, and getting started with agents (part 1)
- 9:30 to 10:45: Block 2. Agents and Power BI Desktop apps. Lab 1 at 10:15 to 10:45
- 10:45 to 11:00: Break
- 11:00 to 12:00: Block 3. Rayfin Fabricator app. Lab 2 at 11:30 to 12:00
- 12:00 to 13:00: Lunch
- 13:00 to 14:00: Block 4. Desktop models with MCP. Lab 3 at 13:30 to 14:00
- 14:00 to 15:00: Block 5. Shaping PBIP with agents. Lab 4 at 14:30 to 15:00
- 15:00 to 16:00: Block 6. Building with Rayfin inside VS Code. Lab 5 at 15:30 to 16:00
- 16:00 to 17:00: Block 7. Wrap up and final thoughts. Lab 6 at 16:30 to 17:00
- Total: 8 hours, including a 15-minute break and a 1-hour lunch.

## 9:00 to 9:30: Block 1. Setup, Wi-Fi, self-check, and getting started with agents (part 1)
- Wi-Fi details on screen.
- Run the self-check list together.
  - Power BI Desktop signed in.
  - VS Code Copilot Chat in Agent mode.
  - Fabricator launched and set up.
- Pair anyone who is blocked with a helper or a neighbor.
- How the day runs: 30 minutes of lecture, then 30 minutes of hands-on lab.
- Tip: Open the workshop repo in VS Code now so it is cached before the first lab.
- Welcome and intros
  - Who we are. Why this workshop.
  - Quick room poll: who has used Copilot? Who has used an agent that edits files?
- The honest framing
  - Most people use agentic tools at 10% of their potential.
  - The gap is usually no structure and no mental model.
  - Today is about both.
- How to think about an agent (for brand-new users)
  - An agent is a model that can take actions, not just answer.
  - It works in a loop: plan, act, check the result, repeat.
  - Think of it as a fast junior developer. Clear asks get good work.
  - You stay the reviewer. You approve, it executes.
  - Chat answers questions. Agents change things. Know which mode you are in.

## 9:30 to 10:45: Block 2. Agents and Power BI Desktop apps
- The four building blocks
  - Agent: the model plus the loop that decides the next step.
  - Harness: the app the agent runs inside.
    - Examples today: Power BI Desktop for Apps, Rayfin Fabricator, VS Code with Copilot Chat, Copilot CLI.
    - The harness controls files, permissions, approvals and which model you use.
  - Tools: actions the agent can call.
    - Read and write files, run terminal commands, search.
    - MCP servers add tools for other systems, like a Power BI semantic model.
  - Skills: written know-how the agent loads when relevant.
    - Usually a SKILL.md or skills.md file.
    - Teaches the agent how to do a task your way.
- How they fit together
  - You give intent. The harness hands it to the agent.
  - The agent reads skills to know how. It calls tools to act.
  - Skills teach. MCP servers do.
- Where agents earn their keep (first look at the decision map)
  - Great: scaffolding, repetitive edits, documentation, first drafts.
  - Careful: production models, security, anything you cannot easily undo.
- Tip: Same model, different harness, different results. The harness and its context matter as much as the model.
- Tip: Pick the model per task. A fast cheap model for edits, a stronger one for planning.
- Tip: Keep a clean context. Start a new chat when the task changes.
- Tip: Git is your undo button. Commit before every big agent turn.
- What a report app is
  - A Fabric app built by an agent on top of a semantic model.
  - Lives next to reports. It does not replace them.
  - Built in Power BI Desktop for Apps, a separate app you launch from Power BI Desktop.
  - Powered by Fabric Apps (Rayfin) under the hood. No CLI needed here.
- Setup
  - Power BI Desktop November 2026 or later.
  - Turn on Settings > Preview features > Power BI Desktop for Apps.
  - Sign in to Power BI.
  - Open an entry point: New > Report app, or Home ribbon > New report app.
  - First launch prompts the install. Then sign in to Power BI and GitHub.
- Connecting to GitHub Copilot
  - Needs a GitHub account with a Copilot license.
  - Copilot is the agent. Power BI Desktop for Apps is the harness.
- The semantic model
  - Must be published to the Power BI service. Local models are not supported.
  - You need Build permission. App users need Read.
  - Import or DirectQuery reports: Publish and open first.
  - Live-connected reports open straight in with the model attached.
  - An app can use more than one model.
- Tour the UI
  - Start page with the chat bar.
  - Get data to attach a semantic model.
  - Upload files or images as context.
  - Interactive dropdown for tool permissions.
  - Model picker.
  - App pane with local preview. View mode and manual edit.
- Where files are saved
  - Each app is a local project folder.
  - Set a default under Settings > General > Default folder location.
  - Or pick Location next to the app name before the first prompt.
  - OneDrive folders are not supported. Use a plain local folder.
  - That folder is real code. You can open it later in VS Code.
- Publishing
  - Publish to a workspace on Fabric capacity.
  - Share with people who have Read on the model.
- Tip: Write a short spec first (users, pages, key measures). Paste it as the first prompt.
- Tip: Model quality drives app quality. Good names and descriptions on measures pay off here.
- Tip: Check the right model is attached before the first prompt if the app was already open.

### 10:15 to 10:45: Lab 1. Building an App in Power BI Desktop (Schedule Builder)
- Steps and data: [lab1/README.md](lab1/README.md), lab1/data/.
- Goal
  - Use the agent inside Power BI Desktop for Apps to build a working Power Conference 2026 Schedule Builder from the conference session data.
- Steps
  - Check prerequisites, then open New > Report app with a project name and a local folder outside OneDrive.
  - Check lab1/data/sessions.csv (34 sessions, Czech text readable), publish it or use the instructor model, and attach it with Get data.
  - Write a short spec, then send the starter prompt and read the agent's plan.
  - Test the schedule: Wednesday precons, the Thursday grid, filters, search, My Schedule, and conflicts.
  - Send two follow-up prompts: a conflict badge with alternatives, and a speaker panel.
  - Make one manual edit in Edit mode and find the project folder on disk.
- Done when
  - The app shows 34 sessions, each once, with Czech titles correct.
  - My Schedule adds, removes and orders bookmarks and flags overlaps.
  - Two follow-ups are visible, and one label was edited by hand.
- Stretch goals
  - Add the general schedule blocks from schedule-extras.json.
  - Export My Schedule as JSON and ICS.
  - Publish to the workshop workspace.
  - Scrape the session page and compare it to lab1/data/sessions.json.

## 10:45 to 11:00: Break

## 11:00 to 12:00: Block 3. Rayfin Fabricator app
- What Rayfin is
  - Microsoft's backend-as-a-service for Fabric apps.
  - Gives an app database, APIs, auth, storage, functions and hosting.
  - Stays inside your organization's Fabric boundary.
- What Fabricator is
  - A desktop workbench for Rayfin apps. Chat, preview and publish in one window.
  - A personal project by Sachin Patney. Not an official Microsoft product.
  - Runs on your existing GitHub Copilot account. Or bring your own models.
- Installing
  - Download from the latest GitHub release.
  - Windows 10/11 installer, current-user install. macOS Apple Silicon DMG.
  - Windows SmartScreen may warn: More info > Run anyway.
  - First-launch setup has three steps.
    - Connect GitHub Copilot (required).
    - Install the tools: Node.js 22.12+, npm, Git (required). GitHub CLI optional.
    - Sign in to Azure (optional, needed for the gallery, migration and Publish).
- Capabilities tour
  - New project starts from the Universal App template.
  - Chat to build. Pick a model. Reference files or images. Review diffs.
  - Live preview runs on your machine with a local backend (rayfin-local).
  - Point and Edit: click a part of the app and ask for a change.
  - Code and History: every successful turn is saved as a version.
  - Terminal for commands.
  - Blueprint: architecture and data model map.
  - Advisor: grades app health and suggests fixes.
  - Security check for risky code.
  - Supporting items: MCP servers, skills, secrets.
  - Fabric IQ and Work IQ research.
  - App gallery: see apps you can open in Fabric, start from community examples.
  - Publish to Microsoft Fabric and share in your org.
  - Migrate a Power BI report (experimental, turn on in Settings > Experiments).
- Tip: Start with outcome, users and data in the first prompt. Small first pass, then iterate.
- Tip: Use Point and Edit plus a marked-up screenshot instead of long text descriptions of UI changes.
- Tip: Add your own skills and MCP servers to Fabricator so every project inherits your standards.
- Tip: Report migration needs Build on the model and a shared workspace (not My workspace).

### 11:30 to 12:00: Lab 2. Session Takeaway Card Maker
- Steps, card backgrounds and data: [lab2/README.md](lab2/README.md), lab2/assets/, lab2/data/.
- Goal
  - Use Rayfin Fabricator to build a static Session Takeaway Card Maker that turns a session title, a speaker name, and three takeaway bullets into a branded PNG for LinkedIn or X.
- Steps
  - Install Fabricator (or confirm the pre-work install) and finish setup: Copilot and tools. Azure sign-in is optional.
  - Create the project and copy the four card backgrounds and styles.json into public/card-styles/.
  - Write a short spec, then send the starter prompt.
  - Test the card: four styles, LinkedIn 1200 by 627 and Square 1080 by 1080, exact-size PNG export.
  - Use Point and Edit to change the speaker name.
  - Open Code > History, then read one Advisor finding.
- Done when
  - The card previews on the photo backgrounds and exports a PNG at the exact pixel size.
  - The app has no backend and no database.
  - You have at least two versions in History.
- Stretch goals
  - Accent color and a speaker headshot.
  - A session picker from lab2/data/.
  - A caption you can paste.
  - Publish to the workshop workspace.
  - Bonus: a carousel ZIP and saved drafts.

## 12:00 to 13:00: Lunch

## 13:00 to 14:00: Block 4. Desktop models with MCP
- What MCP is
  - Model Context Protocol. A standard way to give agents tools.
  - The MCP server does the work. The agent decides when to call it.
- The Power BI Modeling MCP server (microsoft/powerbi-modeling-mcp)
  - Local server: works with Power BI Desktop, PBIP/TMDL files and Fabric workspaces. Supports transactions.
  - Hosted server: Fabric workspaces only, nothing to install, no transactions.
  - Pick one. Do not register both at once.
- Skills for Fabric
  - Open source skills from Microsoft for Fabric and Power BI: https://github.com/microsoft/skills-for-fabric
  - Two plugins from the fabric-collection marketplace: fabric-skills and powerbi-authoring.
  - This workshop uses powerbi-authoring only. It holds the semantic-model-authoring and powerbi-report-cli skills and registers the local server as powerbi-modeling-mcp.
  - Do not install fabric-skills today. Its own powerbi-modeling-mcp points at the hosted endpoint.
- Setup in VS Code
  - Turn on chat.plugins.enabled.
  - Command Palette: Chat: Install Plugin from Source, enter https://github.com/microsoft/skills-for-fabric, pick powerbi-authoring, then Developer: Reload Window.
  - Or in Copilot CLI: copilot plugin marketplace add microsoft/skills-for-fabric, then copilot plugin install powerbi-authoring@fabric-collection.
  - Check it: Chat: Open Customizations > Plugins, type / in a new Agent chat, MCP: List Servers, then ask the agent about the skill.
  - The server needs Node.js 22.12+ and npx. Read the EULA and let the agent call accept_eula once.
  - If you installed the Power BI Modeling MCP extension earlier, disable it.
- Connect to a model
  - Open the model in Power BI Desktop and leave it open.
  - Prompt: Connect to '[File Name]' in Power BI Desktop
  - PBIP prompt: Open semantic model from PBIP folder '[path to definition folder]'
  - Fabric prompt: Connect to semantic model '[name]' in Fabric workspace '[workspace]'
- Ask questions first (read only)
  - List the tables and measures in this model.
  - Explain the relationships.
  - Which measures have no description?
  - Run a DAX query and explain the result.
- Start shaping the model
  - Add descriptions to measures.
  - Create a measure from a business definition.
  - Rename columns to friendly names.
  - Organize measures into display folders.
  - Check confirmation prompts before every write.
- Tip: Back up the model before an agent writes to it. Commit to git first.
- Tip: Use transactions on the local server for multi-step changes. Review before commit.
- Tip: Build permission only allows DAX queries. Write needs Write permission.
- Tip: Business and enterprise Copilot accounts need the MCP policy turned on by an admin.

### 13:30 to 14:00: Lab 3. MCP servers to shape the model
- Steps, the Contoso model and data: [lab3/README.md](lab3/README.md), lab3/model/, lab3/data/.
- Goal
  - Connect the agent to a model and improve it through MCP.
- Steps
  - Install the powerbi-authoring plugin before lab time and pass the four checks.
  - Open lab3/model/Contoso 1M.pbip, point DataFolder at lab3/data, refresh, and commit.
  - Connect to Contoso 1M in Desktop with MCP tools only, read only.
  - Read first: largest tables (sales and order rows, 223,974 rows each; 93,470 orders) and a plan.
  - Shape with transactions: Sales Measures, then descriptions, then hide keys and mark the date table.
  - Verify in a matrix in Desktop, then read the git diff.
  - Draft a skills.md from the prompts that worked.
- Done when
  - Sales Measures has the base measures, and Orders totals 93,470 with no filter.
  - date is marked as a date table, and keys are hidden.
  - git diff shows the TMDL change without cache.abf.
- Stretch goals
  - A time intelligence calculation group.
  - A modeling guidelines review.
  - Fix the YearMonth types.

## 14:00 to 15:00: Block 5. Shaping PBIP with agents
- Why PBIP
  - Saves the report and model as folders of text files.
  - PBIR stores each page and visual as its own JSON file.
  - Agents can read, diff and edit text. They cannot edit a PBIX.
  - Convert: File > Save as > Power BI project.
- The Desktop Bridge
  - Lets agents talk to a running Power BI Desktop.
  - Reload the report after edits without restarting.
  - Take screenshots so the agent can check its own work.
  - Setting: File > Options > Security > Desktop Bridge (on by default).
  - The powerbi-report-cli skill drives it through the report CLI: powerbi-report-author preview --host desktop.
- The edit and verify loop
  - Agent edits PBIR files on disk.
  - powerbi-report-author validate checks the files.
  - The Bridge reloads the report and takes a screenshot.
  - Agent looks, fixes and repeats.
- The powerbi-report-cli skill
  - Part of the powerbi-authoring plugin installed in Lab 3. Nothing new to install in VS Code.
  - A mode dispatcher with four modes: planning, design, authoring and management.
  - Authoring mode reads references/authoring.md and edits an existing local report.
  - Runs the powerbi-report-author CLI: npm install -g @microsoft/powerbi-report-authoring-cli@latest
- Three layers, one workflow
  - Model: powerbi-modeling-mcp and semantic-model-authoring.
  - Report: powerbi-report-cli editing PBIR.
  - Verify: validate, then the Desktop Bridge.
- Your own skills.md blueprint
  - Naming rules, theme rules, measure standards.
  - Approved visuals and layout rules.
  - What the agent must never do.
- Tip: Save in Desktop before handing off. The skill will not reload over unsaved Desktop edits.
- Tip: Do not save in Desktop after the agent edits until Desktop has reloaded. Desktop would write over the agent's files.
- Tip: Keep the PBIP in git. Review PBIR diffs like code.

### 14:30 to 15:00: Lab 4. PBIP build reports
- Steps, the theme and reference files: [lab4/README.md](lab4/README.md), lab4/assets/, lab4/reference/.
- Goal
  - Use Skills for Fabric to let the agent build report pages, visuals, and a theme directly in the PBIP files, then check its own work in Power BI Desktop.
- Steps
  - Re-check the powerbi-authoring plugin from Lab 3 and install the report CLI before lab time.
  - Open the Contoso 1M project with the Lab 3 measures (or the fallback) and commit.
  - Read first: the report, the model and lab4/contoso-visual-column-mappings.md.
  - Plan, approve, then build an Overview page with five visuals. Validate, reload and screenshot.
  - Check the numbers in Desktop: Orders 93,470 with no year selected.
  - Apply the Contoso Prague theme.
  - Break the layout by hand and let the agent fix it on a grid.
  - Time left: scrim backgrounds and four scrim pages.
- Done when
  - The Overview page, the theme and the layout fix show in Desktop.
  - git diff shows changes under Contoso 1M.Report only.
- Stretch goals
  - Design mode brief, then a Stores page.
  - Your own scrim layout.
  - Screenshot every page and review.
  - A Contoso companion skill in .github/skills/.
  - A report developer custom agent.

## 15:00 to 16:00: Block 6. Building with Rayfin inside VS Code
- Why move to VS Code
  - Full control of the code, extensions and git.
  - Same Rayfin project, a different harness.
  - Better for teams, reviews and CI.
- Setup
  - Node.js 22.12+, Git.
  - VS Code with GitHub Copilot Chat in Agent mode.
  - The Rayfin agent files come with the scaffold: AGENTS.md, Rayfin skills under .agents/skills/, and a rayfin MCP server in .mcp.json. Reinstall with npx rayfin init ai-files install.
- Core Rayfin commands
  - Scaffold: npm create @microsoft/rayfin@latest my-app
  - Scaffold from the template gallery: npm create @microsoft/rayfin@latest -- my-app --template https://github.com/microsoft/awesome-rayfin --template-name "Semantic Directory"
  - In Windows PowerShell, use npm.cmd so the -- separator reaches the Rayfin CLI.
  - Run locally: npm run dev. Check the template's scripts first. In some templates, such as IBCS Trainer, npm run dev deploys to Fabric before it starts Vite.
  - Deploy and connect to a workspace: npx rayfin login, then npx rayfin up --workspace-uri "<workspace URL>"
- Project tour
  - Data model defined with TypeScript decorators, when the template uses Rayfin data.
  - Frontend, usually React, Vite and Tailwind.
  - Config and environment files written by rayfin up.
  - Skills and agent instructions added by the scaffold.
- Working with the agent in VS Code
  - Agent mode, not Ask mode.
  - Read first: ask the agent to explain the code before it edits.
  - Approve tool calls and terminal commands.
  - Review diffs before keeping changes. Run the tests and the type check.
  - Commit after each working step.
- Rayfin templates to know (awesome-rayfin gallery)
  - Universal App: lean starter that turns on what you ask for.
  - Finance Analytics: config-driven FP&A app, runs on sample data or a live model.
  - Semantic Directory: searchable directory of measures and fields. Lab 5.
  - IBCS Trainer: a canvas game that teaches IBCS chart rules. Lab 6.
  - Power BI Fixer: best-practice analyzer for models and reports.
  - Field Technician, Angular Dashboard, Slide Deck and more.
  - Org App migration template: microsoft/fabric-org-app-template.
- Tip: Open a Fabricator project folder in VS Code. Same project, two harnesses.
- Tip: Read the template's own skills and AGENTS.md first. They tell you how the template wants to be extended.

### 15:30 to 16:00: Lab 5. Build from a Rayfin template in VS Code (Semantic Directory)
- Steps and the folder map: [lab5/README.md](lab5/README.md), lab5/semantic-directory-map.md.
- Goal
  - Start from an official Rayfin template, let the agent learn the codebase before it edits anything, and ship small features you can check in the browser and in tests.
- Steps
  - Scaffold the Semantic Directory template before lab time, commit it untouched, and run npm run dev.
  - Tour the app in Demo mode: search, a measure, Model health, Path finder, Impact analysis, Export.
  - Check the agent files, then have the agent explain the code with file paths and no edits.
  - Build with the agent: a rebrand in src/app.config.ts, a health rule for visible columns with no description (4 of 27, score 99), and a TMDL export with tests.
  - Time left: load the Lab 3 Contoso 1M model as a second demo bundle, still offline, and save a project skill.
- Done when
  - The app runs locally with the Demo chip and no sign-in.
  - The new health rule and the TMDL export work, and npm test and npx tsc -b pass.
  - git log shows one commit per feature.
- Stretch goals
  - Needs Fabric: deploy with rayfin up, and point it at the Lab 3 model in a workspace.
  - Offline: review the demo DAX, a Power Conference theme, stronger TMDL tests, compare with Finance Analytics, and a Copy DAX button.

## 16:00 to 17:00: Block 7. Wrap up and final thoughts
- Recap the day
  - Apps from Power BI Desktop.
  - Apps in Fabricator.
  - Models through MCP.
  - Reports through PBIP, skills and the Bridge.
  - Apps from templates in VS Code.
- The decision map
  - Accelerates: scaffolding apps, documentation, bulk renames, measure drafts, visual layout, themes.
  - Needs a human: security and RLS, production deployments, business logic sign-off.
  - Breaks: vague prompts, huge contexts, unsaved Desktop work, missing permissions.
- Stress-testing the limits
  - Where agents went wrong today and why.
  - How to recover: git history, versions, backups.
- Your skills.md blueprint walkthrough
  - What goes in it.
  - Where it lives in a repo.
  - How to grow it after every project.
- Prompt library walkthrough
  - The prompts from each lab, cleaned up and ready to reuse.
- Next steps
  - Links to docs and templates.
  - Where to follow updates.
- Tip: Version your skills like code. Review them with your team.
- Tip: Measure the win. Time a task with and without the agent.

### 16:30 to 17:00: Lab 6. IBCS Trainer game
- Steps, screenshots and the local mode reference: [lab6/README.md](lab6/README.md), lab6/assets/, lab6/reference/.
- Goal
  - Use your agent to understand a real Rayfin template, cut it loose from Fabric so it runs on your laptop, and add a new IBCS rule and new game features without any database or API calls.
- Timing
  - The whole lab takes 60 to 90 minutes. In the room, do what fits in the 30 minutes. The rest is extra for people who finish early or want to keep going at home.
- Steps
  - Scaffold the IBCS Trainer template and commit it untouched. Do not run npm run dev, because it deploys to Fabric.
  - Play the game file with npx vite and learn the rules each level teaches.
  - Have the agent explain the code and the data path, with no edits.
  - Add a local only mode: local sign-in, runs saved in localStorage, and an npm run dev:local script.
  - Add a new IBCS rule as level 10.
  - Make good charts worth more in the score.
  - Run the checks: tsc, tests, lint, build, and a Network tab with no Fabric calls.
- Done when
  - npm run dev:local runs the full app with no Fabric sign-in, no workspace, and no backend.
  - A finished run is saved under ibcs-trainer:runs, and level 10 teaches your rule.
- Stretch goals (all client side, no Fabric data, no API calls)
  - Countdown timer, earned hearts, streak multiplier.
  - Local high-score table.
  - Difficulty levels, sound and mute, pause and help keys.
  - A results card saved as a PNG.
  - Achievements.

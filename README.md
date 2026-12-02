# Get your MCP and Skills.md here: Agentic Development to the MAX

Full-day pre-conference workshop at Power Conference 2026, Prague, for intermediate and experienced Power BI and Fabric practitioners (level 200 to 300). It runs on December 2, 2026, from 9:00 to 17:00, at the Clarion Congress Hotel Prague. The day is for Power BI developers who have tried GitHub Copilot but do not yet have a structured workflow, Fabric developers and data engineers who want to see where MCP servers fit, and tech leads and architects who want hands-on evidence before recommending agentic tools. The day is seven blocks. After setup, each block is a lecture followed by a hands-on lab, moving through apps, semantic models, and reports.

## What you'll learn

- How agents, harnesses, skills, and tools fit together. You give the intent. The harness runs the agent. Skills teach the agent how you work. Tools, including MCP servers, do the work.
- How to build a report app in Power BI Desktop for Apps with GitHub Copilot.
- How to build an app in Rayfin Fabricator, and how to scaffold a Rayfin app in VS Code from a template.
- How to use MCP servers to explore a semantic model and shape it.
- How to shape a PBIP report with an agent. That covers the Desktop Bridge, Skills for Fabric, pages, visuals, and theme files.
- What you take home: a skills.md blueprint, prompt templates, and a decision map for when to use which tool.

## Agenda

Lab numbers follow the blocks: Lab 1 in Block 2, Lab 2 in Block 3, Lab 3 in Block 4, Lab 4 in Block 5, Lab 5 in Block 6, and Lab 6 in Block 7.

### Block 1. 9:00 to 9:30. Setup, Wi-Fi, Self-Check, and Getting Started with Agents (Part 1)

- Cover and Wi-Fi.
- Room self-check: Power BI Desktop signed in, VS Code Copilot Chat in Agent mode, and Fabricator installed.
- How the day runs: 30 minutes of lecture, then 30 minutes of hands-on lab.
- Getting started with agents.

### Block 2. 9:30 to 10:45. Agents and Power BI Desktop Apps

- Four building blocks: agent, harness, tools, and skills.
- Anatomy of a skill and a tool call.
- Guidelines and a mental model.
- Anatomy of a Fabric app.
- Setup, connecting GitHub Copilot, and a published semantic model.

**Lab 1. 10:15 to 10:45. Building an App in Power BI Desktop (Schedule Builder).** Steps and the scraped dataset are in [lab1/README.md](lab1/README.md) (`lab1/data/`).

### Break. 10:45 to 11:00

### Block 3. 11:00 to 12:00. Rayfin Fabricator App

- Build and refine.
- What Rayfin is (Fabric apps).
- Security example (Fabric UDFs).
- Installing Fabricator.
- Capabilities tour and tip wrap-up.

**Lab 2. 11:30 to 12:00. Session Takeaway Card Maker.** Steps, card backgrounds, and data are in [lab2/README.md](lab2/README.md) (`lab2/assets/`, `lab2/data/`).

### Lunch. 12:00 to 13:00

### Block 4. 13:00 to 14:00. Desktop Models with MCP

Model development with MCP servers: the Power BI Modeling MCP, connecting to Desktop models, and shaping measures and metadata safely.

**Lab 3. 13:30 to 14:00. MCP servers to shape the model.** Steps, the Contoso model, and data are in [lab3/README.md](lab3/README.md) (`lab3/model/`, `lab3/data/`).

### Block 5. 14:00 to 15:00. Shaping PBIP with Agents

PBIP project format, report pages, visuals, themes, and verifying with the Desktop Bridge.

**Lab 4. 14:30 to 15:00. PBIP build reports.** Steps, the theme, and reference files are in [lab4/README.md](lab4/README.md) (`lab4/assets/`, `lab4/reference/`).

### Block 6. 15:00 to 16:00. Building with Rayfin inside VS Code

Scaffold from the official Rayfin template gallery ([microsoft/awesome-rayfin](https://github.com/microsoft/awesome-rayfin)), then build and customize in VS Code with Copilot Chat in Agent mode.

**Lab 5. 15:30 to 16:00. Build from a Rayfin template in VS Code (Semantic Directory).** Steps for the Rayfin Semantic Directory template are in [lab5/README.md](lab5/README.md) (`lab5/semantic-directory-map.md`).

### Block 7. 16:00 to 17:00. Wrap Up and Final Thoughts

- Recap and decision map.
- Skills and prompt library walkthrough.
- Next steps, versioning skills, and measuring the win.

**Lab 6. 16:30 to 17:00. IBCS Trainer game.** Steps, screenshots, and the local mode reference for the Rayfin IBCS Trainer game are in [lab6/README.md](lab6/README.md) (`lab6/assets/`, `lab6/reference/`).

## Prerequisites

Bring a laptop with admin rights so you can install software. A personal laptop is recommended.

- Windows 11 for Labs 1, 3, and 4, which use Power BI Desktop. Mac users can do Labs 2, 5, and 6 on their own machine.
- GitHub Copilot Pro or Pro+. Pro+ is the better fit for heavy agent use. You can downgrade after the workshop.
- VS Code (latest), with permission to install extensions.
- Power BI Desktop (latest, November 2026 release or later). Turn on Settings > Preview features > Power BI Desktop for Apps.
- Node.js 22.12 or later, and Git. This is the minimum for every lab.
  > **Note:** On Windows, you can install Node.js 24 with `winget install -e --id OpenJS.NodeJS.24`. Open a new terminal after it finishes so `node` is on your PATH.
- This repo cloned with Git, ideally to `C:\repos\data-conference`. Lab 3 expects that path, and Labs 3 and 4 use git commits as the undo.
- [Rayfin Fabricator](https://spatney.github.io/rayfin-fabricator/). Rayfin Fabricator is a personal project by Sachin Patney, not an official Microsoft product.
- Access to a Fabric capacity workspace, with Build permission on the workshop semantic model.

Business and enterprise Copilot accounts need an admin to turn on the "MCP servers in Copilot" policy. Lab 3 installs the Skills for Fabric `powerbi-authoring` plugin in VS Code. The plugin starts the local Power BI Modeling MCP server (`powerbi-modeling-mcp`), and Labs 4 and 5 reuse it. Do not also install the Power BI Modeling MCP extension for VS Code: two servers with the same tools make the agent pick the wrong one. Lab 4 adds the `powerbi-report-author` CLI with npm. GitHub Copilot CLI is optional.

## Labs

Each lab builds on the one before. Labs 1 and 2 teach the basic loop: spec, starter prompt, small first pass, then one change at a time. Lab 3 adds MCP servers and skills. Lab 4 reuses them on the report. Labs 5 and 6 take the same habits into Rayfin app code in VS Code.

1. **Lab 1: Building an App in Power BI Desktop (Schedule Builder).** Block 2, 10:15 to 10:45. Use the agent in Power BI Desktop for Apps to build a Schedule Builder from the scraped conference sessions. Windows. Steps and data: [lab1/README.md](lab1/README.md).
2. **Lab 2: Session Takeaway Card Maker.** Block 3, 11:30 to 12:00. Build a static card maker in Rayfin Fabricator that exports a branded PNG for LinkedIn or X. Windows or macOS. Steps and assets: [lab2/README.md](lab2/README.md).
3. **Lab 3: MCP servers to shape the model.** Block 4, 13:30 to 14:00. Install the Skills for Fabric `powerbi-authoring` plugin, connect the agent to the Contoso 1M model in Power BI Desktop through `powerbi-modeling-mcp`, and add measures, descriptions, hidden keys, and a marked date table. Windows. Steps and files: [lab3/README.md](lab3/README.md).
4. **Lab 4: PBIP build reports.** Block 5, 14:30 to 15:00. Reuse the plugin's `powerbi-report-cli` skill to build an Overview page, apply a theme, and fix a layout by editing PBIR files, then check the numbers in Desktop. Windows. Steps and files: [lab4/README.md](lab4/README.md).
5. **Lab 5: Build from a Rayfin template in VS Code (Semantic Directory).** Block 6, 15:30 to 16:00. Scaffold the Rayfin Semantic Directory template, have the agent learn the code, and add a health rule and a TMDL export with tests. Runs offline. Windows or macOS. Steps: [lab5/README.md](lab5/README.md).
6. **Lab 6: IBCS Trainer game.** Block 7, 16:30 to 17:00. Scaffold the Rayfin IBCS Trainer game, make it run fully offline, add a new IBCS rule, and add game features with no database or API calls. Windows or macOS. Steps and files: [lab6/README.md](lab6/README.md).

## Materials

Lab 1 is in the repo: steps and prompts in [lab1/README.md](lab1/README.md), scraped conference files in `lab1/data/`. Lab 2 is in the repo: steps and prompts in [lab2/README.md](lab2/README.md), card backgrounds in `lab2/assets/`, and session files in `lab2/data/`. Lab 3 is in the repo: steps and prompts in [lab3/README.md](lab3/README.md), the Contoso PBIP in `lab3/model/`, and CSV files in `lab3/data/`. Lab 4 is in the repo: steps and prompts in [lab4/README.md](lab4/README.md), the theme and scrims in `lab4/assets/`, column mappings in `lab4/contoso-visual-column-mappings.md`, a finished page in `lab4/reference/`, and the measures fallback in `lab4/fallback/`. Lab 5 is in the repo: steps and prompts for the Rayfin Semantic Directory template in [lab5/README.md](lab5/README.md), and the folder map in `lab5/semantic-directory-map.md`. Lab 6 is in the repo: steps and prompts for the Rayfin IBCS Trainer game in [lab6/README.md](lab6/README.md), screenshots in `lab6/assets/`, and the local mode reference in `lab6/reference/`. Also coming soon: a starter skills.md blueprint, a prompt library, brand theme JSON, and a slide deck or command cheat sheet. The instructor will publish a sample semantic model to the workshop Fabric workspace. Labs 4 and 6 include catch-up files if you fall behind: a finished page in `lab4/reference/` and the local mode change in `lab6/reference/local-mode/`.

## Useful links

- [Rayfin Fabricator](https://spatney.github.io/rayfin-fabricator/)
- [awesome-rayfin templates](https://github.com/microsoft/awesome-rayfin)
- [Power BI Modeling MCP](https://github.com/microsoft/powerbi-modeling-mcp)
- [Skills for Fabric](https://github.com/microsoft/skills-for-fabric)
- [Fabric org app template](https://github.com/microsoft/fabric-org-app-template)

## Contact

Mike Carlo, PowerBI.tips (https://powerbi.tips)

# Workshop Outline: Agentic Development to the MAX

## Session at a glance
- Power Conference 2026, Prague. Pre-conference workshop.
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
  - Admin rights to install software. A personal laptop is strongly recommended for installation of software needs.
  - Windows 11 for Labs 1, 3, and 4, which use Power BI Desktop.
- Accounts and licenses
  - GitHub account with GitHub Copilot. Pro minimum. Pro+ recommended for heavy agent use, downgrade after.
  - Copilot "MCP servers in Copilot" policy enabled (business and enterprise accounts would need an admin to turn it on, We recommend using a personal github account).
  - Power BI / Fabric account in a tenant that allows Fabric apps and Power BI Desktop for Apps.
  - Access to a shared Fabric workspace on Fabric capacity, with Build permission on the workshop semantic model.
- Installs
  - Power BI Desktop, November 2026 release or later.
  - Preview feature on: Settings > Preview features > Power BI Desktop for Apps.
  - VS Code, latest version, with GitHub Copilot Chat and permission to install extensions and agent plugins.
  - Rayfin Fabricator, latest release: https://spatney.github.io/rayfin-fabricator/
  - Node.js 22.12 or later, npm, Git. Node 22.12 is the minimum for every lab.
    - On Windows, install Node.js 24 with: winget install -e --id OpenJS.NodeJS.24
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
- Starter prompts from labs.
- Slide decks and a printed or PDF cheat sheet of commands and prompts.

## Labs
1. Lab 1: Building an App in Power BI Desktop (Schedule Builder). [lab1/README.md](lab1/README.md)
2. Lab 2: Session Takeaway Card Maker. [lab2/README.md](lab2/README.md)
3. Lab 3: MCP servers to shape the model. [lab3/README.md](lab3/README.md)
4. Lab 4: PBIP build reports. [lab4/README.md](lab4/README.md)
5. Lab 5: Build from a Rayfin template in VS Code (Semantic Directory). [lab5/README.md](lab5/README.md)
6. Lab 6: IBCS Trainer game. [lab6/README.md](lab6/README.md)

## Estimated Schedule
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


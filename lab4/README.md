# Lab 4: PBIP build reports

Your agent builds report pages, visuals, and a theme by editing the PBIP report files, using Microsoft's Skills for Fabric.

## Goal

Lab 4: PBIP build reports.

Task: You and your agent build a report page on the Contoso model by editing PBIR files with the Skills for Fabric report skill.

Flow: Check the skill, then Read the report, then Build the page, then Theme and align, then Verify in Desktop.

**Goal:** Use Skills for Fabric to let the agent build report pages, visuals, and a theme directly in the PBIP files, then check its own work in Power BI Desktop.

**Builds on:** Lab 3. You use the same `Contoso 1M` project and the `Sales Measures` you added, the same `powerbi-authoring` plugin, the same read-first prompt, and git as the undo.

**New in this lab:** PBIR, the text format for the report half of a PBIP, and the plugin's second skill, `powerbi-report-cli`. The skill adds a full loop: plan, you approve, build, validate, reload Desktop, and review a screenshot. You also write your first real `SKILL.md`, the file version of the `skills.md` draft from Lab 3.

The project is `lab3/model/Contoso 1M.pbip`, the same one you shaped in Lab 3. The report has one blank page. The model has the `Sales Measures` table you added. That is the starting point.

When the lab is done, an attendee can:

- Show the `powerbi-report-cli` skill from the Lab 3 `powerbi-authoring` plugin in the chat, and prove the agent can read it.
- See a new page named Overview, next to the Page 1 you used in Lab 3.
- Read a title, a year slicer, four KPI cards, a bar chart by product category, and a line chart over time on that page.
- See every visual bound to real fields: `Sales Measures`, `product[CategoryName]`, `date[Year]`, and `date[Date]`.
- See the Contoso Prague colors from a custom theme JSON file.
- Show the agent a messy layout and get a clean grid back.
- Show every change as a git diff of PBIR JSON files.

## Time and pace

This lab is the hands-on part of Block 5 (14:00 to 15:00) on Wednesday 2 December 2026. Lab time is 14:30 to 15:00 (30 minutes). You start from the Contoso model you shaped in Lab 3, reuse the Skills for Fabric plugin you installed there, and leave with a new report page, a custom theme, and a git diff of JSON files you can read and undo.

Do sections 1 and 2 before 14:30, during the lecture or the break. Section 2 installs the report CLI and re-checks the plugin from Lab 3. Do not leave it for lab time.

Suggested pace, once sections 1 and 2 are done:

- Minutes 0 to 5: section 3. Lab 3 measures are in place, the project is open, and git has a clean commit. No prompt yet.
- Minutes 5 to 8: section 4. The agent has read the report and the model. Nothing changed.
- Minutes 8 to 20: sections 5 and 6. A plan, then the Overview page with five visuals, validated and reloaded in Desktop.
- Minutes 20 to 25: section 7. The Contoso Prague theme is applied.
- Minutes 25 to 30: sections 8 and 10. The agent fixes a layout you broke, and you check the done list.
- Time left over: section 9 puts a scrim background behind the Overview page, or builds four new pages, one per scrim.
- If you are behind at minute 18: copy the finished page from `lab4/reference/` (see section 6), then go straight to the theme in section 7. Skip sections 8 and 9 and the stretch goals.

> **Note:**
> Commit before the first change. Git is the undo for this lab. The agent writes JSON files on disk. There is no transaction like the MCP server had in Lab 3. A bad edit is fixed with `git restore`, not with a rollback.

## Who does what

| Piece | Where it comes from | What it does in this lab |
| --- | --- | --- |
| `powerbi-report-cli` skill | Skills for Fabric, `powerbi-authoring` plugin, installed in Lab 3 | The main skill. In authoring mode it reads and writes PBIR files, looks up visual roles and formatting with the `powerbi-report-author` CLI, validates every change, reloads Power BI Desktop, and takes screenshots to check the page. It also has planning, design, and management modes. |
| `semantic-model-authoring` skill | Skills for Fabric, `powerbi-authoring` plugin | Model work: measures, DAX, relationships. You used it in Lab 3. Not used in this lab. |
| `powerbi-modeling-mcp` server | Registered by the `powerbi-authoring` plugin, installed in Lab 3 | The same server you used in Lab 3. Only needed here if you use the Lab 3 measures fallback. |
| `powerbi-report-author` CLI | npm, `@microsoft/powerbi-report-authoring-cli`, installed in section 2 | The tool the skill runs: `validate`, `catalog`, and `preview --host desktop` for reload and screenshots. |
| Power BI Desktop Bridge | Built into Power BI Desktop | The local connection the CLI uses to reload Desktop and capture a page. |
| `lab4/contoso-visual-column-mappings.md` | This repo | Contoso knowledge the Microsoft skill does not have: the exact field names, which columns to avoid, and the numbers to check. You point the agent at it in the prompts. |

## Files in this folder

| File | What it is |
| --- | --- |
| `lab4/README.md` | These steps. |
| `lab4/contoso-visual-column-mappings.md` | Which Contoso fields go in which visual role, which columns to avoid, and the expected numbers. Checked against the Lab 3 TMDL and the CSV files. |
| `lab4/assets/ContosoPrague.json` | The custom theme for section 7. |
| `lab4/assets/img/` | Screenshots used in these steps. |
| `lab4/assets/scrims/` | Four scrim background images for section 9 (1920 by 1080), `scrim-positions.json` with every box position, and `make_scrims.py`, the script that made the images from `src-dark.jpg`. |
| `lab4/reference/contosoOverview/` | The finished Overview page. It passes `powerbi-report-author validate`. Use it if you fall behind. |
| `lab4/fallback/Sales Measures.tmdl` | The Lab 3 measures as a TMDL file, for anyone who did not finish Lab 3. |

## 1. Before you start

- [ ] Lab 3 section 1 is done: the `powerbi-authoring` plugin is installed.
- [ ] The report CLI is installed, and all five checks in **Check that the skill is loaded** pass. Both are in section 2, next.
- [ ] Lab 3 is done, or you used the fallback below. The file `lab3/model/Contoso 1M.SemanticModel/definition/tables/Sales Measures.tmdl` exists, and it holds Sales Amount, Margin, Margin %, and Orders.
- [ ] `Contoso 1M.pbip` refreshed with data at least once. If this is a fresh clone, do Lab 3 section 2 first (`DataFolder` and refresh).
- [ ] Power BI Desktop, current build. PBIR is the default report format. If **File > Options and settings > Options > Preview features** still lists **Store reports using enhanced metadata format (PBIR)**, turn it on and restart Desktop.
- [ ] The Desktop Bridge is on: **File > Options and settings > Options > Security > Desktop Bridge > Enable external tool access to Power BI Desktop through secure local APIs**. It is on by default.
- [ ] VS Code has the repo root folder (`data-conference`) open, not the `lab4` folder, so the agent can see `lab3/model` and `lab4`.
- [ ] Git works in the repo.

> **Note:**
> Older Desktop builds had the Desktop Bridge setting under Preview features instead of Security. Your company can also turn it off with a policy. Without the Bridge, the skill cannot reload Desktop or take screenshots. You close and reopen Desktop instead. Everything else in this lab still works.

### Fallback if Lab 3 is not finished

Use this only if `Sales Measures.tmdl` does not exist.

1. Close Power BI Desktop.
2. Copy `lab4/fallback/Sales Measures.tmdl` into `lab3/model/Contoso 1M.SemanticModel/definition/tables/`.
3. Open `lab3/model/Contoso 1M.SemanticModel/definition/model.tmdl`. Under the line `ref table store`, add a new line `ref table 'Sales Measures'`, with no indent, the same as the line above it. Save.
4. Open `Contoso 1M.pbip` in Desktop. In the Data pane you see `Sales Measures` with Sales Amount, Total Cost, Margin, Margin %, Orders, and Customers in a Sales folder.

> **Note:**
> The fallback has the six base measures from Lab 3, not Sales YoY. This lab does not need Sales YoY. If Desktop shows an error about the TMDL when it opens, restore `model.tmdl` with git, delete the copied file, and run the Lab 3 section 5 measures prompt instead. That takes about four minutes.

## 2. Re-check Skills for Fabric and install the report CLI

You installed the `powerbi-authoring` plugin from Skills for Fabric in Lab 3. It holds two skills. Lab 3 used `semantic-model-authoring` and the plugin's `powerbi-modeling-mcp` server. This lab uses the other skill, `powerbi-report-cli`. There is nothing new to install in VS Code. You add one CLI, then check that everything is still loaded.

Do this section before 14:30, during the lecture or the break. The CLI install downloads files.

> **Note:**
> Skipped Lab 3, or on a new machine? Do Lab 3 section 1 first: **Install Skills for Fabric in VS Code**, then **Check that the skill and the server are loaded**. Come back here when those checks pass.

### Install the report CLI

The skill runs the `powerbi-report-author` CLI. The skill can install it on its own the first time, but conference Wi-Fi and approval prompts make that slow. Install it now. The CLI needs Node.js 20 or later. The workshop minimum is 22.12, which you checked in Lab 3. This is the install line from the skill itself:

> **Note:** On Windows, you can install Node.js 24 with `winget install -e --id OpenJS.NodeJS.24`. Open a new terminal after it finishes so `node` is on your PATH.

```powershell
npm install -g @microsoft/powerbi-report-authoring-cli@latest
powerbi-report-author --version
```

### Check that the skill is loaded

Do these checks before you go on. They take about three minutes, and they save you from a build prompt that runs without the skill. An agent without the skill will still edit PBIR files. It just guesses, and you will not know until Desktop breaks.

**Check 1: the plugin is still enabled**

1. Run **Chat: Open Customizations** from the Command Palette (`Ctrl+Shift+P`) and select **Plugins**.
2. `powerbi-authoring` is listed and its switch is on.
3. Select it. Under **Skills** you see `powerbi-report-cli` and `semantic-model-authoring`.

**Check 2: the report skill shows in chat**

1. Start a new chat. Pick **Copilot** as the session target and **Agent** in the agent picker.
2. Type `/` in the chat input. `powerbi-report-cli` is in the list. Press `Esc`.

**Check 3: the MCP server is running**

1. Run **MCP: List Servers**.
2. You see one Power BI server, `powerbi-modeling-mcp`, the same one from Lab 3. If it says stopped, select it and choose **Start Server**.

This lab only needs the server if the measures fallback in section 1 fails and you run the Lab 3 measures prompt instead. If this check fails, you can still build the report.

**Check 4: the report CLI works**

1. Open a new terminal in VS Code (`` Ctrl+Shift+` ``). A new terminal picks up the PATH change from the npm install.
2. Run:

```powershell
node --version
powerbi-report-author --version
```

3. `node --version` prints `v22.12` or later, the workshop minimum.
4. `powerbi-report-author --version` prints a version number. If it says the command is not found, the npm install did not finish, or the terminal is older than the install.

**Check 5: ask the agent**

The checks above prove the skill is installed. This one proves the agent can read it. In the new chat from Check 2, send this prompt:

```text
/powerbi-report-cli
Before we do any work: which Skills for Fabric skills do you have loaded in this session?
Read the powerbi-report-cli SKILL.md and tell me:
- which plugin it came from
- the four modes it lists
- the first thing it tells you to do before you act on a request
- which mode you would use to add a page to an existing local PBIP report, and which reference file you would read first
Do not change, create, or delete any file. Do not run any terminal command.
```

**Why this prompt works**

Starting with `/powerbi-report-cli` invokes the skill by name, which is the check the VS Code skills docs recommend. The first question asks what is loaded, so you see both skills from the plugin. The bullets ask for facts that only live inside the skill file. An agent that is guessing cannot get them right, so a correct answer proves it read the file. The last question is the exact choice you make in section 4 and section 5, so you know the agent will pick the right mode later. "Do not change, create, or delete any file" keeps this a read.

A good answer looks like this:

- It names `powerbi-report-cli` and `semantic-model-authoring`, from the `powerbi-authoring` plugin.
- It lists four modes: `planning`, `design`, `authoring`, and `management`.
- It says the skill is a mode dispatcher. The first step is to pick the mode that matches the request, then read that mode's reference file end to end before acting.
- For a new page in an existing local report, it picks `authoring` and reads `references/authoring.md`.
- The answers match the skill file, not general Power BI advice. If the modes are wrong or the answer is vague, the agent guessed. Expand the tool activity in the chat to see what it read, then start a new chat and send the prompt again.

If the agent says it has no Power BI skills, or it describes a skill that does not match the list above, stop and use the list below.

**If a check fails**

- **`powerbi-authoring` is missing or off.** Go back to Lab 3 section 1 and follow **If a check fails** there. The causes and fixes are the same: `chat.plugins.enabled`, the plugin switch, **Developer: Reload Window**, and a new chat.
- **`powerbi-report-cli` is not in the `/` list.** Check the chat is set to **Copilot** and **Agent**. Run **Developer: Reload Window**, then start a new chat.
- **`powerbi-report-author` is not found.** Run the npm install above again, close the terminal, and open a new one. Check `node --version` is 22.12 or later.
- **A second Power BI server shows in MCP: List Servers.** If you also have the Power BI Modeling MCP extension, disable it. Keep `powerbi-modeling-mcp` from the plugin.
- **Your organization blocks plugins with a policy.** Ask the instructor. The fallback is to copy the folder `plugins/powerbi-authoring/skills/powerbi-report-cli` from the repository into `.github/skills/powerbi-report-cli` at the root of this repo, then start a new chat and run Check 2 and Check 5 again.

![Copilot Chat in Agent mode](assets/img/copilot-agent-mode.png)

![Example of a skill list in Copilot Chat](assets/img/vscode-copilot-skill-list.png)

## 3. Open the project and commit

1. Open `lab3/model/Contoso 1M.pbip` in Power BI Desktop. Leave it open.
2. If Desktop shows unsaved changes, select **File > Save**. From here on, the files on disk must be the latest version.
3. In a VS Code terminal at the repo root, commit, so you have a clean point to diff and restore:

```powershell
git add -A
git commit -m "Lab 4 start"
```

4. Start a new Copilot chat in **Agent** mode.

> **Note:**
> The skill will not reload Desktop while Desktop has unsaved changes. It stops and tells you. That protects your work. Save in Desktop before you ask the agent for a change, and do not save in Desktop after the agent edits until Desktop has reloaded. Desktop saves what it has in memory, and that would write over the agent's files.

## 4. Read first

Send this prompt. It changes nothing.

```text
Use the powerbi-report-cli skill in authoring mode.
Read the report in lab3/model/Contoso 1M.Report and the model in lab3/model/Contoso 1M.SemanticModel.
Also read lab4/contoso-visual-column-mappings.md. It lists the Contoso field names and the columns to avoid.
Do not change, create, or delete any file. Do not reload Desktop.

Tell me:
- whether the report is PBIR, and which files prove it
- each page in order, with its display name, its folder name, and the visuals on it
- which semantic model the report is bound to, from definition.pbir
- which theme is applied, from report.json
- every measure on Sales Measures, with its format string
- whether powerbi-report-author is installed, and its version

If the Sales Measures table does not exist, stop and say so.
```

**Why this prompt works**

Naming `powerbi-report-cli` and authoring mode sends the agent straight to the part of the Microsoft skill that reads and writes local PBIR, instead of its planning or publishing modes. The mappings file is loaded now, so the Contoso names are in the chat before the first edit. "Do not change, create, or delete any file" makes this turn a read, the same way Lab 3 started. Each bullet points at one file you can check yourself. The CLI check catches a missing install before the build, when it is cheap to fix. The stop line catches a missing Lab 3.

You want: PBIR (there is a `definition/pages/pages.json`), one page named Page 1 in folder `62b533c230b61e797fd2`, bound by path to `../Contoso 1M.SemanticModel`, base theme `CY25SU12` and no custom theme, the Lab 3 measures, and a CLI version number.

## 5. Build the Overview page

> **Note:**
> Checkpoint: before you send the plan prompt, make sure Check 5 in section 2 (**Check that the skill is loaded**) passed in this chat. If you started a new chat since then, type `/` and confirm `powerbi-report-cli` is still in the list.

Two prompts. First the plan, then the build. Read the plan before you approve it.

### Plan

```text
Use the powerbi-report-cli skill in authoring mode. This is an edit to an existing local report, not a new report.
Use lab4/contoso-visual-column-mappings.md for every field name.
Plan a new page in lab3/model/Contoso 1M.Report. Do not write any file yet.

Page: name contosoOverview, display name Overview, 1280 by 720. Leave Page 1 as it is.

Visuals:
- a text box title: Contoso Sales Overview
- a dropdown slicer on date[Year]
- one card visual with Sales Amount, Margin, Margin %, and Orders
- a bar chart of Sales Amount by product[CategoryName], sorted high to low
- a line chart of Sales Amount by date[Date]

Give me one table with: visual name, visual type, each role and its field, x, y, width, height.
Look up the visual types and roles with powerbi-report-author catalog. Do not guess them.
Use a 32 px margin and a 16 px gap. Title and slicer on the top row, the card under them, the two charts side by side under the card.
For every field, say which TMDL file it is in. If a field is not in the TMDL, say so instead of guessing.
```

**Why this prompt works**

"An edit to an existing local report" keeps the skill in authoring mode. For a brand new report it would switch to planning mode and ask for a full spec first, which is good practice but too long for 30 minutes. The five visuals come with exact fields from the mappings file, so there is nothing to guess. Asking for the CLI catalog lookup makes the agent use Microsoft's metadata for visual types and roles, which is what the skill is built to do. The table of roles and positions is a wireframe you can read in ten seconds, and the layout sentence turns "make it look nice" into a grid. Asking where each field lives in the TMDL catches a typo such as `Category Name` before it becomes a broken visual. Nothing is written until you say so.

Check the plan:

- Five visuals. The types are `textbox`, `slicer`, `cardVisual`, `clusteredBarChart`, and `lineChart`.
- Roles: the card uses `Data`, the slicer uses `Values`, the charts use `Category` and `Y`.
- Every field comes from `Sales Measures.tmdl`, `product.tmdl`, or `date.tmdl`, with the table names spelled exactly: `Sales Measures`, `product`, `date`.
- Nothing is wider than 1280 or lower than 720.

If a field is wrong, say which one and ask for the plan again. Do not build a plan you would not sign.

### Build

```text
I approve the plan. Build it in lab3/model/Contoso 1M.Report with the powerbi-report-cli skill in authoring mode.

Create the page folder contosoOverview with its page.json, and one folder with a visual.json for each visual.
Make each folder name equal to the name inside its file.
Add contosoOverview to the end of pageOrder in pages.json, and make it the activePageName.

Do not touch Page 1, report.json, the theme, or anything in the SemanticModel folder.

Then follow the skill's completion steps: validate with powerbi-report-author, reload Power BI Desktop with the Desktop host, take a screenshot of the Overview page, and review it.
If Desktop has unsaved changes, stop and tell me. Do not reload over them.
Report the validate result, and anything you saw in the screenshot that looks wrong.
```

**Why this prompt works**

"I approve the plan" is the approval the skill waits for, and it ties the build to the table you just read. Folder names equal to `name` is a rule both Desktop and the validator expect. The page goes at the end of `pageOrder`, so Page 1 stays first and keeps its Lab 3 matrix. The "do not touch" line protects the model and the theme, which is the next section. The last lines ask for the skill's own loop: validate, reload, screenshot, review. That is what makes this different from editing JSON by hand. The agent sees the page it built. The unsaved-changes line repeats the skill's hard stop, so you know why it paused if it does.

Watch the agent work. It reads the skill's reference files, runs `powerbi-report-author catalog` and `validate`, writes new JSON files, then runs `powerbi-report-author preview --host desktop` to check Desktop, reload, and capture the page. Approve the terminal commands when VS Code asks.

![Review the agent's PBIR changes, then Keep](assets/img/copilot-pbir-review.png)

Review the file changes, then select **Keep**. If something looks wrong, select **Undo** and ask again.

![Undo a change](assets/img/copilot-undo-change.png)

## 6. Check it in Desktop

The skill reloaded Desktop and looked at a screenshot. Now you look at the numbers. A screenshot proves the page draws. It does not prove the numbers are right.

1. Desktop shows the Overview page. Page 1 is still there.
2. The card shows Sales Amount, Margin, Margin %, and Orders. With no year selected, Orders is 93,470 and Sales Amount is about 223.6 million.
3. Pick 2025 in the year slicer. The card and both charts change.
4. The bar chart has 8 categories, largest at the top. Computers is first, at about 96.1 million. Games and Toys is last.
5. The line chart runs from May 2016 through December 2025.
6. In the terminal, run `git status`. You see a new `contosoOverview` folder and a changed `pages.json`, and nothing under `Contoso 1M.SemanticModel`.

If the agent could not reload Desktop (no Bridge, or a policy blocks it), close Power BI Desktop, select **Don't save**, and open `lab3/model/Contoso 1M.pbip` again.

> **Note:**
> If Desktop reloads and the visuals show no data, select **Refresh** on the Home ribbon once. If they still show nothing, close and reopen Desktop without saving.

> **Note:**
> The line chart binds `date[Date]` as a plain column. If Desktop shows it as a Year, Quarter, Month, Day hierarchy instead of a continuous date axis, that is the auto date/time setting from Lab 3. The numbers are still right.

If a visual shows an error or a grey box, send this. First replace the two parts in square brackets: the visual name from the plan table (for example `salesByCategory`), and the message Desktop shows, or a short description of what you see.

```text
On the Overview page, the [visual name] visual shows this in Desktop: [message or description].
Use the powerbi-report-cli skill in authoring mode. Find the cause in that visual.json, in the TMDL, and in lab4/contoso-visual-column-mappings.md.
Fix only that visual. Then validate, reload Desktop, and screenshot the Overview page again.
```

**Why this prompt works**

It hands the agent what you saw, which may be more than its screenshot showed. The three places to look are where a broken binding comes from: the visual JSON, the model, and the Contoso names. The validator checks structure, not whether a field exists in the model, so the TMDL check is the one that matters for a grey box. "Fix only that visual" stops a fix from turning into a rebuild of the page.

**If you are behind at minute 18:** close Desktop without saving, then send this:

```text
Copy the folder lab4/reference/contosoOverview into lab3/model/Contoso 1M.Report/definition/pages/.
Add contosoOverview to the end of pageOrder in pages.json and make it the activePageName.
Change nothing else. Then run powerbi-report-author validate on the report.
```

**Why this prompt works**

The finished page already passes the validator and its fields match the Lab 3 model, so the only work is the copy and one line in `pages.json`. Closing Desktop first means it cannot save over the new page. "Change nothing else" keeps Page 1 and your Lab 3 matrix as they are. Open the PBIP again and go to section 7.

## 7. Apply a theme

A theme is a JSON file with colors and text styles. `lab4/assets/ContosoPrague.json` uses the workshop colors: navy, teal, and gold. Save in Desktop first if you changed anything by hand, so the files are current.

```text
Use the powerbi-report-cli skill in authoring mode.
Apply the custom theme lab4/assets/ContosoPrague.json to lab3/model/Contoso 1M.Report. Follow the skill's theming reference.

Copy the file into StaticResources/RegisteredResources/. Do not change the colors in it.
Keep the base theme. In report.json, change only themeCollection and resourcePackages.
The file name, the name inside the theme file, and both references in report.json must match exactly, including .json.

Show me the report.json diff. Then validate, reload Desktop, and screenshot all pages.
```

**Why this prompt works**

The theme file already exists, so the agent does not design colors. Its job is the wiring, which is where themes break. The matching-name line is the rule the Microsoft validator enforces: a theme whose `name` does not match its references fails `validate` and may not load. "Change only themeCollection and resourcePackages" keeps report settings safe, and the diff shows you exactly what changed in the one file every page depends on. A theme touches every page, so the screenshot covers all pages, not just Overview.

In Desktop, the bars and the line turn navy (`#1B3A57`), the first color in the theme. In VS Code, `StaticResources/RegisteredResources/ContosoPrague.json` now exists inside the report folder.

> **Note:**
> A theme only changes visuals that use the default colors. If you set a color on a visual by hand, that color stays. The visuals the agent built have no colors of their own, so they all follow the theme.

## 8. Let the agent fix the layout

This part comes from the FabCon lab. It shows the job agents are good at: tedious, exact edits across many files.

1. In Desktop, on Overview, drag the bar chart and the line chart a little out of place. Make one shorter. Move the card so it no longer lines up with the title.
2. Select **File > Save** in Desktop. This time you want Desktop's copy on disk.
3. Send this:

```text
Use the powerbi-report-cli skill in authoring mode. Align the visuals on the Overview page in lab3/model/Contoso 1M.Report.

First show me the wireframe: each visual with its x, y, width, height, and the row you put it in.
Then fix the positions on one grid: 32 px margin, 16 px gap, same y and height for visuals in the same row, nothing overlapping, nothing off the page.

Change only position. Do not change fields, titles, sort, or formatting.
Then validate, reload Desktop, and screenshot the Overview page.
```

**Why this prompt works**

The wireframe comes first, so you can see how the agent grouped the visuals into rows before it moves anything. The grid rules are numbers, not taste, so you get the same answer on every page and in every report. "Change only position" keeps the diff small. You should see `x`, `y`, `width`, and `height` change and nothing else. The screenshot at the end lets the agent confirm the grid looks right, not only that the numbers add up.

In the FabCon version of this lab, the agent also drew its wireframe as an SVG file. Ask for `Save the wireframe as lab4/screens/wireframe.svg` if you want one.

![An agent-drawn wireframe from the FabCon lab](assets/img/copilot-pbir-wireframe.png)

4. Review the diff. Only `position` blocks should change. Select **Keep**.
5. Check Desktop. The charts line up again.

## 9. Report backgrounds (scrims)

Do this section if you have time left after section 8. It is not on the done list.

A scrim is a background image with a pattern of boxes drawn on top of it. You set it as the page background, then place each visual inside a box. The boxes give the page a clean grid with even padding, and Desktop does not have to draw any shapes. These scrims use the Dark Conference Style image from Lab 2 with white boxes at 80% opacity and small rounded corners.

All four images are 1920 by 1080 and live in `lab4/assets/scrims/`. They use a 40 px outer margin and a 24 px gap between boxes. The top 90 px are left empty for the report title.

Every box position is also in `lab4/assets/scrims/scrim-positions.json`. It lists each layout and each box by id (for example `kpi1` to `kpi4` and `main`), with x, y, width and height for both a 1920 by 1080 page and a 1280 by 720 page. Point the agent at this file so it reads the positions instead of guessing where visuals go.

### Image size and page size

Every scrim is 1920 by 1080 pixels, a 16:9 image. The Power BI default page is 1280 by 720, which is also 16:9, so a scrim fits it, but every box then lands on a fraction of a pixel.

The clean way is to make the page the same size as the image: 1920 by 1080. Then one pixel in the image is one pixel on the page, and the box numbers go straight into each visual's position with no math. You do not change the page size yourself. The prompts below tell the agent to set each scrim page to 1920 by 1080 when it builds or edits the page. In the PBIR files that is `width` 1920 and `height` 1080 in the page's `page.json`, with `displayOption` set to `FitToPage`, which is how the `powerbi-report-cli` skill writes a new page.

> **Note:**
> The skill keeps the size of an existing page unless you approve a resize. That is why the prompts say "set the page to 1920 by 1080" in plain words. Without that line the agent keeps 1280 by 720 and the boxes no longer match.

The 1280 by 720 numbers are in the tables and in the positions file as a fallback. Use them only if you want to keep a page at the default size. They are the 1920 numbers times 2/3, rounded.

Each table below lists the boxes as x, y, width, height. The box names match the `id` values in the positions file.

### KPIs on top, main visual below

`scrim-kpi-main.png`: four KPI boxes in a row, one large box under them. This one fits an Overview page: four KPI cards and a main chart.

![KPIs on top and a main visual below](assets/scrims/scrim-kpi-main.png)

| Box | At 1920 by 1080 | At 1280 by 720 |
| --- | --- | --- |
| `kpi1` | 40, 90, 442, 180 | 27, 60, 294, 120 |
| `kpi2` | 506, 90, 442, 180 | 337, 60, 295, 120 |
| `kpi3` | 972, 90, 442, 180 | 648, 60, 295, 120 |
| `kpi4` | 1438, 90, 442, 180 | 959, 60, 294, 120 |
| `main` | 40, 294, 1840, 746 | 27, 196, 1226, 497 |

### Three columns

`scrim-three-columns.png`: three equal columns, full height.

![Three columns](assets/scrims/scrim-three-columns.png)

| Box | At 1920 by 1080 | At 1280 by 720 |
| --- | --- | --- |
| `left` | 40, 90, 597, 950 | 27, 60, 398, 633 |
| `center` | 661, 90, 598, 950 | 441, 60, 398, 633 |
| `right` | 1283, 90, 597, 950 | 855, 60, 398, 633 |

### One third and two thirds

`scrim-third-two-thirds.png`: a narrow box on the left for slicers or a list, a wide box on the right for the main visual.

![One third and two thirds](assets/scrims/scrim-third-two-thirds.png)

| Box | At 1920 by 1080 | At 1280 by 720 |
| --- | --- | --- |
| `left` | 40, 90, 605, 950 | 27, 60, 403, 633 |
| `right` | 669, 90, 1211, 950 | 446, 60, 807, 633 |

### Single panel

`scrim-single-panel.png`: one large box that fills the page under the title. Good for one big visual, such as a map or a matrix.

![Single panel](assets/scrims/scrim-single-panel.png)

| Box | At 1920 by 1080 | At 1280 by 720 |
| --- | --- | --- |
| `main` | 40, 90, 1840, 950 | 27, 60, 1226, 633 |

### The positions file

`lab4/assets/scrims/scrim-positions.json` holds every box from the tables above, so the agent reads the numbers instead of measuring the image. Here is the start of it:

```json
{
  "imageSize": { "width": 1920, "height": 1080 },
  "margin": 40,
  "gap": 24,
  "titleBand": { "x": 0, "y": 0, "width": 1920, "height": 90 },
  "visualInset": 8,
  "layouts": {
    "scrim-kpi-main": {
      "file": "lab4/assets/scrims/scrim-kpi-main.png",
      "boxes": [
        {
          "id": "kpi1",
          "page1920x1080": { "x": 40, "y": 90, "width": 442, "height": 180 },
          "page1280x720": { "x": 27, "y": 60, "width": 294, "height": 120 }
        }
      ]
    }
  }
}
```

What each field means:

| Field | Meaning |
| --- | --- |
| `imageSize` | The size of every scrim image, 1920 by 1080. Set the page to this size. |
| `margin`, `gap` | The 40 px outer margin and the 24 px gap between boxes. For reference only. The box numbers already include them. |
| `titleBand` | The empty strip across the top, 90 px high. The title text box, and a slicer if the page has one, go here. `titleBand1280x720` at the end of the file is the same strip on a 1280 by 720 page. |
| `visualInset` | Move each visual 8 px in from every edge of its box, so it does not sit on the rounded corners. |
| `layouts` | One entry per scrim, keyed by the file name without `.png`: `scrim-kpi-main`, `scrim-three-columns`, `scrim-single-panel`, `scrim-third-two-thirds`. |
| `file` | The path to the image in this repo. |
| `boxes` | The boxes in that scrim. Each has an `id` and its position for both page sizes. |
| `id` | The name of the box: `kpi1` to `kpi4` and `main`; `left`, `center`, `right`; `main`; `left`, `right`. Use these names in your prompts. |
| `page1920x1080` | The box as top-left `x`, `y`, plus `width` and `height`, on a 1920 by 1080 page. This is the main path. |
| `page1280x720` | The same box on a 1280 by 720 page. |

How the agent uses it, for each visual:

1. Read the layout for the page, for example `layouts.scrim-kpi-main`.
2. Take the box you named in the prompt, for example `kpi1`, and its `page1920x1080` block.
3. Inset it by `visualInset`: x + 8, y + 8, width - 16, height - 16.
4. Write those four numbers into `position` in that visual's `visual.json`.
5. Put the title text box inside `titleBand`.

For example, `kpi1` is 40, 90, 442, 180, so the card in it gets x 48, y 98, width 426, height 164. If two visuals share one box, the agent splits the inset area and leaves a 16 px gap between them.

### Set a scrim by hand

To see how it works in Desktop before you ask the agent:

1. Open the page and click an empty spot on the canvas, so no visual is selected.
2. In the **Format** pane, open **Canvas background**.
3. Under **Image**, select **Browse** and pick the scrim file.
4. Set **Image fit** to **Fit**.
5. Set **Transparency** to **0%**.

Use **Canvas background**, not **Wallpaper**. Wallpaper is the area outside the page and does not line up with your visuals. This only sets the image. The page size is set by the agent in the prompts below.

> **Note:**
> If you try it by hand, select **Undo** or close Desktop without saving before you send the prompt below, so the agent starts from your committed files.

### Put a scrim behind the Overview page

This moves your Overview page onto `scrim-kpi-main` and makes it 1920 by 1080. Commit first. Then send:

```text
Use the powerbi-report-cli skill in authoring mode. Edit the Overview page in lab3/model/Contoso 1M.Report.
Follow the skill's page formatting reference for the canvas background image, and its image reference for registering the file. Do not guess the JSON.

1. Set the Overview page to 1920 by 1080 to match the scrim image. I approve this resize.
2. Set lab4/assets/scrims/scrim-kpi-main.png as the canvas background of the Overview page only. Image fit Fit, transparency 0. Do not use the wallpaper.
   Copy the file into StaticResources/RegisteredResources/ and register it in report.json. Add it to the existing RegisteredResources package, next to ContosoPrague.json. Do not remove or rename the theme entry.
3. Place the visuals with lab4/assets/scrims/scrim-positions.json. Use layouts.scrim-kpi-main, the page1920x1080 values, and inset every visual by visualInset (8 px) inside its box.
   - Replace the one card with four card visuals in boxes kpi1 to kpi4, in this order: Sales Amount, Margin, Margin %, Orders.
   - Put the bar chart and the line chart side by side in box main. Split the inset area with a 16 px gap between them.
   - Put the title and the year slicer in titleBand: title on the left, slicer on the right. Make their text white so it reads on the dark image.
   - Turn off the background, border, and shadow on every visual inside a box, so the white box shows through.
4. Do not touch Page 1, the theme file, or anything in the SemanticModel folder.

First show me the wireframe: each visual, its box id, and its x, y, width, height. Wait for my approval.
After I approve, build it, then validate, reload Desktop, and screenshot the Overview page. Tell me if any visual sits outside its box.
```

**Why this prompt works**

The resize line is said in plain words because the skill keeps an existing page size unless you approve a change. At 1920 by 1080 the page matches the image, so the positions file numbers go in as they are. Pointing the agent at the skill's page formatting and image references matters here. A page background image uses a nested `image` block and a file registered in `report.json`, and a flat or unregistered version fails without an error, so the agent should copy the skill's pattern, not write JSON from memory. "Canvas background, not wallpaper" names the exact Desktop setting. Adding the image next to the theme entry stops the agent from overwriting the theme you wired up in section 7. Box ids from the positions file replace "put it near the top", and the inset keeps visuals off the rounded corners. Turning off visual backgrounds lets the 80% white box show through, which is the whole point of a scrim. The wireframe step lets you check the positions before any file changes, and the last line asks the agent to compare its screenshot against the boxes.

Check it in Desktop:

- The page is bigger than before, and the dark image fills it edge to edge.
- The white boxes line up with the visuals. The first card sits at x 48, y 98, 426 by 164.
- The four KPIs sit in the four top boxes, and the two charts share the large box.
- The title and the slicer are readable on the dark band at the top.
- `git status` shows a new png in `StaticResources/RegisteredResources/`, and changes to `report.json` and the Overview page only.

> **Note:**
> After this prompt the Overview page has four cards, not one card with four measures, and it is 1920 by 1080. The numbers in section 6 still apply. Check that Orders still reads 93,470 with no year selected.

### Build four pages, one per scrim

This prompt builds four new pages, one on each scrim, and leaves Page 1 and Overview alone. Every field in it is from `lab4/contoso-visual-column-mappings.md` and the six base measures from Lab 3.

| Page | Scrim | What goes in the boxes |
| --- | --- | --- |
| Summary | `scrim-kpi-main` | Four cards: Sales Amount, Margin, Margin %, Orders. A line chart of Sales Amount by `date[Date]` in `main`. A year slicer in the title band. |
| Products | `scrim-three-columns` | Bar chart by `product[CategoryName]`, bar chart by `product[Brand]`, table by `product[SubCategoryName]`. |
| Trend | `scrim-single-panel` | One column chart of Sales Amount and Margin by `date[Year]`. |
| Geography | `scrim-third-two-thirds` | Slicers for `customer[Continent]` and `date[Year]` on the left. A column chart of Sales Amount by `store[CountryName]` on the right. |

Commit first. Then send:

```text
Use the powerbi-report-cli skill in authoring mode. This is an edit to an existing local report, not a new report.
Report: lab3/model/Contoso 1M.Report. Field names: lab4/contoso-visual-column-mappings.md. Box positions: lab4/assets/scrims/scrim-positions.json.
Follow the skill's references for adding a page, the page canvas background image, and registering an image. Look up visual types and roles with powerbi-report-author catalog. Do not guess the JSON.

Add four new pages after Overview in pageOrder, in this order. Make each folder name equal to the name inside its page.json.
- scrimSummary, display name Summary, scrim layout scrim-kpi-main
- scrimProducts, display name Products, scrim layout scrim-three-columns
- scrimTrend, display name Trend, scrim layout scrim-single-panel
- scrimGeography, display name Geography, scrim layout scrim-third-two-thirds

Rules for every page:
1. Page size 1920 by 1080, to match the scrim images. Use FitToPage.
2. Canvas background: the layout's file from scrim-positions.json. Image fit Fit, transparency 0. Not the wallpaper.
3. Copy each scrim png into StaticResources/RegisteredResources/ and register it in report.json, in the existing RegisteredResources package next to ContosoPrague.json. If a scrim is already registered, reuse it and do not add a second copy. Do not remove or rename the theme entry.
4. Positions: take the box by id from the layout, use its page1920x1080 values, and inset the visual by visualInset (8 px) on every side. If two visuals share a box, split the inset area with a 16 px gap.
5. A title text box in titleBand on the left, 40 px from the page edge, white text.
6. Turn off the background, border, and shadow on every visual inside a box, so the white box shows through.
7. Use only the fields below. Measures come from Sales Measures. If a field is not in the TMDL, stop and tell me.

Summary (scrim-kpi-main):
- Title: Contoso Sales Summary
- Dropdown slicer on date[Year] in titleBand, on the right, 40 px from the page edge, white text
- kpi1: card with Sales Amount
- kpi2: card with Margin
- kpi3: card with Margin %
- kpi4: card with Orders
- main: line chart of Sales Amount by date[Date]

Products (scrim-three-columns):
- Title: Sales by Product
- left: clustered bar chart of Sales Amount by product[CategoryName], sorted high to low
- center: clustered bar chart of Sales Amount by product[Brand], sorted high to low
- right: table with product[SubCategoryName], Sales Amount, Margin %, Orders, sorted by Sales Amount high to low

Trend (scrim-single-panel):
- Title: Sales and Margin by Year
- main: clustered column chart of Sales Amount and Margin by date[Year]

Geography (scrim-third-two-thirds):
- Title: Sales by Store Country (Online is a store, not a country)
- left: list slicer on customer[Continent] at the top, list slicer on date[Year] under it
- right: clustered column chart of Sales Amount by store[CountryName], sorted high to low

Do not touch Page 1, Overview, the theme file, or anything in the SemanticModel folder.

First show me the plan: one table per page with visual name, visual type, box id, each role and its field, and x, y, width, height after the inset. Say which TMDL file each field is in. Wait for my approval.
After I approve, build all four pages. Then validate with powerbi-report-author, reload Power BI Desktop with the Desktop host, and screenshot each of the four pages.
Check every screenshot: each visual sits inside its white box, nothing overlaps, and the title is readable on the dark band. Report the validate result and anything that looks wrong, page by page.
If Desktop has unsaved changes, stop and tell me. Do not reload over them.
```

**Why this prompt works**

It gives the agent three files to read, each with one job: the skill knows PBIR, the mappings file knows Contoso, and the positions file knows the boxes. That leaves nothing to guess. "An edit to an existing local report" keeps the skill in authoring mode. The seven rules apply to all four pages, so you write them once and the agent applies them the same way each time. Page size 1920 by 1080 matches the images, so the `page1920x1080` numbers go straight into each `visual.json` with only the 8 px inset. The page names start with `scrim` and the display names are new, so nothing clashes with Overview or with the Stores page in the stretch goals. "Reuse it and do not add a second copy" follows the skill's own image rule and covers the case where you already ran the Overview prompt. Every visual names its box id and its fields, so the plan is a checklist you can read against this README. Asking which TMDL file each field is in catches a typo before it becomes a grey box. The screenshot check at the end makes the agent compare what it built against the boxes, not only against the validator.

Check in Desktop:

- Four new pages after Overview: Summary, Products, Trend, Geography. Page 1 and Overview look the same as before.
- Each page is 1920 by 1080, and the dark image with white boxes fills it.
- Every visual sits inside a white box with a small even gap. On Summary the first card is at x 48, y 98, 426 by 164. On Trend the chart is at x 48, y 98, 1824 by 934.
- Summary: Orders is 93,470 and Sales Amount is about 223.6 million with no year selected. Pick 2025 and all five visuals change.
- Products: the category bar chart has 8 bars, Computers first at about 96.1 million, Games and Toys last. The brand chart has 11 bars. The table has 32 subcategories, largest first.
- Trend: columns for 2016 through 2025. 2026 has no sales, so it is empty or missing.
- Geography: 9 store countries, one of them Online. The Continent slicer shows Australia, Europe, and North America.
- `git status` shows four new page folders, the scrim pngs in `StaticResources/RegisteredResources/`, and changes to `pages.json` and `report.json`. Nothing under `Contoso 1M.SemanticModel`.

> **Note:**
> Four pages is a lot of JSON. Expect the build to take several minutes, and expect the agent to ask you to approve many terminal commands. If you are short on time, ask for one page first, for example "Build only scrimSummary now", then send "Now build the other three" after you check it.

## 10. Done when

You are done when every line below is true. Stretch goals are not required.

- [ ] `powerbi-authoring` is installed in VS Code, and `powerbi-report-cli` shows in the chat.
- [ ] The agent read the report, the model, and the mappings file before it changed anything, and it found `Sales Measures`.
- [ ] You read a plan with visual types, roles, fields, and positions before the build.
- [ ] The agent validated, reloaded Desktop, and reviewed a screenshot after the build.
- [ ] Desktop shows an Overview page with a title, a year slicer, a card with four measures, a bar chart by category, and a line chart over time.
- [ ] Orders is 93,470 with no year selected, and every visual changes when you pick a year.
- [ ] The Contoso Prague theme is applied. The bars and the line are navy, and `ContosoPrague.json` is in `StaticResources/RegisteredResources/`.
- [ ] The agent fixed a layout you broke, and the diff changed only `position`.
- [ ] `git diff --stat` against your Lab 4 start commit shows changes under `Contoso 1M.Report` only.

## Stretch goals

Do these only after section 10 is true. Each one is a new prompt. Commit first.

### Design first, then build a Stores page

The `powerbi-report-cli` skill has a design mode that writes a design brief and edits nothing. Use it, then build from the brief.

```text
Use the powerbi-report-cli skill in design mode. Do not edit any file.
Write a design brief for a second page, display name Stores, in lab3/model/Contoso 1M.Report.
It answers: which store countries sell the most, and which brands drive it.
Use only fields from lab4/contoso-visual-column-mappings.md, such as store[CountryName], customer[Continent], product[Brand], and the Sales Measures.
Keep the theme and the grid from the Overview page. At most five visuals.
```

**Why this prompt works**

Design mode decides what the page should look like and stops there, so you can disagree before any JSON is written. The business question gives the agent a reason to choose one chart over another. The field list keeps it inside the Contoso model. The visual limit keeps the page readable.

When you like the brief, send:

```text
I approve the brief. Build it with the powerbi-report-cli skill in authoring mode as page contosoStores, display name Stores, after Overview in pageOrder. Make the folder name equal to the name inside page.json. Use only fields from lab4/contoso-visual-column-mappings.md. Do not touch the other pages, the theme, or the SemanticModel folder. Then validate, reload Desktop, and screenshot the Stores page.
```

**Why this prompt works**

The approval ties the build to the brief you just read. It repeats the rules from the Overview build (authoring mode, folder name equal to `name`, the mappings file, and the do-not-touch list), so the new page follows the same pattern. The validate, reload, and screenshot loop closes the turn the same way as section 5.

Watch for `Online` in `store[CountryName]`. It is a store, not a country.

### Make your own scrim layout

Section 9 has four layouts. Add a fifth, then build a page on it.

1. Open `lab4/assets/scrims/make_scrims.py`. Each layout is a list of boxes as (left, top, right, bottom) in the `layouts` dictionary.
2. Ask the agent:

```text
In lab4/assets/scrims/make_scrims.py, add a layout named scrim-kpi-two-charts: the same four KPI boxes as scrim-kpi-main, then two equal boxes side by side under them, with the same margin and gap.
Run the script with Python to make the png. Then add the layout to lab4/assets/scrims/scrim-positions.json in the same shape as the others, with page1920x1080 and page1280x720 values for each box, and box ids kpi1 to kpi4, left, and right.
Show me the new json entry before you save it.
```

**Why this prompt works**

The script already knows the margin, gap, corner radius, and 80% white, so a new layout is a few numbers, not a new design. Writing the positions file in the same shape means the section 9 prompts work on it with only the layout name changed. Seeing the json entry first lets you check the boxes against the image before you build on them. To use it, send the Summary part of the four-page prompt again with `scrim-kpi-two-charts` and a chart in each of `left` and `right`. The script needs Pillow (`pip install pillow`).

### Screenshot every page and review them

```text
Use the powerbi-report-cli skill in authoring mode.
Do not change any file.
Take a screenshot of every page in lab3/model/Contoso 1M.Report from Power BI Desktop and review each one.
List anything that looks wrong: an error icon, clipped text, an empty visual, overlapping visuals, or a title that does not match the chart.
```

**Why this prompt works**

It uses the skill's review step on its own, as a read-only check. All pages includes Page 1, so you see whether your Lab 3 matrix still renders under the new theme. The list of problems tells the agent what "wrong" means, so the review is specific. Nothing is fixed until you ask.

### Write a Contoso companion skill

The Microsoft skill knows PBIR. It does not know your model. Turn the mappings file and what went wrong today into a small skill of your own that sits next to it.

```text
Create a skill at .github/skills/contoso-report-rules/SKILL.md.
Frontmatter: name contoso-report-rules, and a description that says to use it with powerbi-report-cli whenever a report in lab3/model is edited.
Body:
- the field names and the columns to avoid, taken from lab4/contoso-visual-column-mappings.md
- the numbers to check after a change
- one rule for each mistake you made in this chat that I had to correct
Do not repeat anything the powerbi-report-cli skill already covers, such as PBIR layout or validation.
Keep it under 80 lines. Show me the file before you save it.
```

**Why this prompt works**

It builds the kind of skill this workshop is about: narrow, named, and tied to one project. The description tells the agent when to load it, and the pairing with `powerbi-report-cli` keeps the two skills from competing. Rules come from real mistakes in this chat, which is how skills get better. "Do not repeat" keeps your skill short, so it stays in sync when Microsoft updates theirs.

> **Note:**
> The skill folder name must match the `name` in the frontmatter, in lowercase with hyphens. VS Code skips a skill whose name does not follow that rule, without an error.

### A report developer agent

A skill holds knowledge. A custom agent holds a role. Save this as `.github/agents/powerbi-report-developer.agent.md` and pick it in the chat agent menu.

```markdown
---
name: Power BI Report Developer
description: Builds and edits report pages in a local PBIP project.
tools: [read, edit, search, runCommands]
---

You are a Power BI report developer working in a local PBIP project.

- Use the powerbi-report-cli skill in authoring mode for report files.
- Read the report and model files before any change.
- Never guess a table, column, or measure name. Find it in the TMDL first.
- Never edit the SemanticModel folder. Model changes go through the Power BI Modeling MCP server.
- Show a plan and wait for approval before writing files.
- After every change, validate, reload Desktop, and review a screenshot.
```

Then send the section 8 prompt without its first line. The agent should load the skill on its own.

> **Note:**
> The file location and the frontmatter fields for custom agents change between VS Code releases. If the agent does not show in the menu, check the current [custom agents docs](https://code.visualstudio.com/docs/copilot/customization/custom-agents).

## If something fails

- **`powerbi-report-cli` is not in the chat.** Go back to **Check that the skill is loaded** in section 2 and run the checks in order. The list under **If a check fails** covers the usual causes.
- **The agent wants a full report spec before it builds.** It went into planning mode. Say: `This is an edit to an existing local report. Use authoring mode. I approve the plan above.`
- **`powerbi-report-author` is not found.** Run the npm install in section 2, then open a new terminal so the PATH updates. Check `node --version` is 22.12 or later.
- **The agent stops with unsaved changes in Desktop.** That is the skill protecting your work. Decide which copy you want. To keep the agent's files, close Desktop without saving and reopen the PBIP. To keep Desktop's, save in Desktop and ask the agent again.
- **The agent cannot reach Desktop.** The Bridge is off, Desktop is not running, or a policy blocks it. Close and reopen Desktop yourself. The validate step still works.
- **Two Power BI MCP servers are running.** If you also have the Power BI Modeling MCP extension, disable it. Keep `powerbi-modeling-mcp` from the plugin.
- **The new page is not in Desktop.** Desktop did not reload, or you saved in Desktop before it reloaded, and Desktop wrote over `pages.json`. Run `git status`. If `pages.json` lost `contosoOverview`, restore it with git or send the build prompt again.
- **A visual shows an error or a grey box.** A field name is wrong. Common ones: `Category Name` instead of `CategoryName`, `Sales` instead of `Sales Measures`, `Date` instead of `date`. Send the fix prompt in section 6.
- **Desktop will not open the project.** It names a file and a property in the error. Send that text to the agent. If you are short on time, run `git restore "lab3/model/Contoso 1M.Report"` and `git clean -fd "lab3/model/Contoso 1M.Report"` to go back to your start commit.
- **The theme did not apply, or validate fails on the theme.** The names do not match. The file is `ContosoPrague.json`, the `name` inside it is `ContosoPrague.json`, and `report.json` uses `ContosoPrague.json` in both places.
- **The months sort April, August, December.** The agent used `date[Month]`. This model has no sort-by column on it. Use `date[Date]` or `date[Year]`, as the mappings file says.
- **The agent edited a `.tmdl` file.** Tell it to revert that file. Report work stays in `Contoso 1M.Report`. Model work goes through MCP, as in Lab 3.

Ask the instructor for the finished copy if you fall behind. The finished Overview page is in `lab4/reference/contosoOverview/`.

## Next lab

[Lab 5: Build from a Rayfin template in VS Code](../lab5/README.md) takes the same habits (read first, small prompts, tests or validation before done, a project skill) into an app codebase. Its section 6 reads this `Contoso 1M` model again with `powerbi-modeling-mcp`.

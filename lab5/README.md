# Lab 5: Build from a Rayfin template in VS Code

Your agent learns and extends the Semantic Directory, a Rayfin app from Microsoft's template gallery.

## Goal

Lab 5: Build from a Rayfin template in VS Code.

Task: You and your agent extend the Semantic Directory template, a searchable directory of a Power BI semantic model.

Flow: Scaffold the template, then Tour the demo, then Agent reads the code, then Build features, then Bring in the Lab 3 model.

**Goal:** Start from an official Rayfin template, let the agent learn the codebase before it edits anything, and ship small features you can check in the browser and in tests.

**Builds on:** Lab 2 (Rayfin apps, now in VS Code instead of Fabricator), Lab 3 (the read-first turn, the `Contoso 1M` model, and the line versus order trap), and Lab 4 (prove the change before you call it done, and save what you learned as a skill).

**New in this lab:** scaffolding a project from a template, the instruction file `AGENTS.md` that the Rayfin CLI adds for the agent, and tests as the proof that a change works.

The template is `templates/semantic-directory` in awesome-rayfin. Out of the box it explores a bundled sample model called Contoso Sales. That is the starting point.

When the lab is done, an attendee can:

- Run the Semantic Directory on their own laptop with no sign-in, and show the Demo chip.
- Search the model, open a measure and read what it is built from, and use Model health, Path finder, and Impact analysis.
- Show the agent's explanation of where the demo data lives and how Demo mode and Live mode differ.
- See the app renamed for Power Conference Prague.
- See a new Model health rule for visible columns without a description, backed by a passing test.
- Download the model's measures as a TMDL file from the Export menu.
- Show every change as a git diff.

## Time and pace

This lab is the hands-on part of Block 6 (15:00 to 16:00) on Wednesday 2 December 2026. Lab time is 15:30 to 16:00 (30 minutes). You scaffold a real Rayfin app from [microsoft/awesome-rayfin](https://github.com/microsoft/awesome-rayfin), run it on your laptop against a bundled Contoso Sales demo model, and have your agent read the code before it adds features. The core lab needs no sign-in, no Fabric workspace, and no connection to powerbi.com.

Do section 2 before 15:30, during the lecture. It downloads the template and installs packages. Do not leave it for lab time.

The 30 minutes cover sections 1 to 5 and the done list. Sections 6 and 7 and the stretch goals take the whole lab to 60 to 90 minutes. Finish them after the workshop if you run out of time.

Suggested pace, once section 2 is done:

- Minutes 0 to 5: section 3. The app runs at `http://localhost:5173` in Demo mode, and you have opened a measure, the Model health tool, and the Path finder.
- Minutes 5 to 10: section 4. The agent has explained the project and the data flow. Nothing changed.
- Minutes 10 to 26: section 5. A rebrand, a new health rule with a test, and a new TMDL export.
- Minutes 26 to 30: section 8. Check the done list and look at `git diff`.
- Time left over: section 6 swaps in your Lab 3 Contoso model, still offline. Section 7 saves a project skill.
- If you are behind at minute 18: finish the health rule in section 5, skip the TMDL export, and go to the done list.

> **Note:**
> The bundled demo is not the Lab 3 model. It is a smaller Contoso Sales star schema written by hand in `scripts/build-demo-data.mjs`, with tables named `Sales`, `Product`, `Customer`, `Store`, `Date`, `Geography`, and `Measures`. Lab 3 uses `sales`, `order rows`, `orders`, and others, in lower case. Section 6 swaps your Lab 3 model in.

> **Note:**
> Commit before the first change. Git is the undo for this lab. The agent edits TypeScript files on disk, and a bad edit is fixed with `git restore`.

## Who does what

| Piece | Where it comes from | What it does in this lab |
| --- | --- | --- |
| Semantic Directory template | `templates/semantic-directory` in [microsoft/awesome-rayfin](https://github.com/microsoft/awesome-rayfin) | The app you extend. React 19, TypeScript, Vite, and Tailwind CSS v4. |
| `npm create @microsoft/rayfin` | npm package `@microsoft/create-rayfin`, a thin wrapper around `rayfin init` | Copies the template into a new folder and installs packages. Scaffolding does not need a Rayfin sign-in. |
| Rayfin agent files | Added by `rayfin init` when it scaffolds | `AGENTS.md`, a `rayfin` MCP server entry in `.mcp.json`, and Rayfin skills under `.agents/skills/`. The template itself ships none of these. |
| GitHub Copilot Chat in Agent mode | VS Code | Reads the code, edits files, runs `npm test` and `npx tsc -b`. |
| `powerbi-modeling-mcp` and `semantic-model-authoring` | Skills for Fabric, the `powerbi-authoring` plugin from Lab 3 | Section 6 only. Reads your Lab 3 Contoso model in Power BI Desktop. |
| `lab5/semantic-directory-map.md` | This repo | A short map of the template's folders and the files each section touches. You can point the agent at it. |

## Files in this folder

| File | What it is |
| --- | --- |
| `lab5/README.md` | These steps. |
| `lab5/semantic-directory-map.md` | Where things live in the Semantic Directory code, checked against the template source. |

The app itself is not in this repo. You scaffold your own copy in section 2, outside the repo folder.

## What is in the template

Checked from the template source in awesome-rayfin (commit `845b3fc`, 24 November 2026).

Rayfin services, from `rayfin/rayfin.yml`:

| Service | Setting | What it means here |
| --- | --- | --- |
| `auth` | on, Fabric sign-in only | Used only in Live mode. In Demo mode there is no sign-in screen at all. |
| `data` | off | No Rayfin database. Nothing to provision. |
| `storage` | off | No file storage. |
| `functions` | off | No server functions. |
| `staticHosting` | on, `dist` folder, `npm run build:fabric` | How `rayfin up` would host the built app in Fabric. Stretch goal only. |

How the app decides between Demo and Live:

- `src/services/rayfin-auth.service.ts` reads five `VITE_*` values. If any is missing, the app skips sign-in and boots straight into the bundled demo.
- `src/lib/model-config.ts` checks `src/fabric.generated.ts`. The template ships all-zero GUIDs there, which means no model is connected.
- Live mode runs DAX `INFO.VIEW` queries from `src/queries/metadata/*.dax` through `@microsoft/fabric-app-data`, and only when the app runs inside the Fabric portal. That is the only part of the app that talks to Power BI. You do not use it in the core lab.

The demo model, from `src/catalog/data/catalog.dataset.json`:

- 7 tables: `Sales`, `Product`, `Customer`, `Store`, `Date`, `Geography`, `Measures`.
- 24 measures on `Measures`, in display folders Sales, Profitability, Volume, Customers, Time Intelligence, and Targets. Every measure has DAX, a description, and a format string.
- 40 columns. 13 are hidden: the key columns, `Customer[Email]`, and `Date[MonthNumber]`. 27 are visible.
- 4 visible columns have no description: `Product[Color]`, `Store[OpenDate]`, `Geography[State]`, and `Geography[Continent]`. Section 5 uses these.
- 6 relationships, all active: `Sales` to `Product`, `Customer`, `Store`, and `Date`, plus `Customer` and `Store` to `Geography`.

## 1. Before you start

Work through this list before you scaffold. Fix a gap now.

- [ ] Windows 11 or macOS. The core lab runs on both. Section 6 with MCP needs Power BI Desktop, so Windows. Section 6 also has a file-only route that works on a Mac.
- [ ] Node.js 22.12 or later, the workshop minimum. The template README also accepts 20.19 or later, because that is what Vite 8 needs, but use 22.12 or later so every lab runs on the same version. Check with `node -v`.
  > **Note:** On Windows, you can install Node.js 24 with `winget install -e --id OpenJS.NodeJS.24`. Open a new terminal after it finishes so `node` is on your PATH.
- [ ] Git. The scaffolder fetches the template from GitHub, and git is your undo. Check with `git --version`.
- [ ] VS Code with GitHub Copilot Chat in Agent mode, signed in. This is the same setup as Labs 3 and 4.
- [ ] Internet access for the scaffold and `npm install`. After that, the demo runs without a network.
- [ ] A local folder for the app that OneDrive does not sync, for example `C:\Labs` or `~/Labs`. Do not scaffold inside the `data-conference` repo folder.
- [ ] For section 6 only: Lab 3 done or at least `lab3/model` on disk, and the `powerbi-authoring` plugin from Lab 3 still installed.

> **Note:**
> You do not need a Fabric workspace, a Fabric capacity, an Entra app registration, or a published semantic model for sections 1 to 7. Those are only for the Live mode stretch goals.

## 2. Scaffold the app

1. Open a terminal in your labs folder, for example `C:\Labs`.
2. Run the scaffold command. It names the folder `semantic-directory-lab` and picks the Semantic Directory from the gallery without asking:

```bash
npm create @microsoft/rayfin@latest -- semantic-directory-lab --template https://github.com/microsoft/awesome-rayfin --template-name "Semantic Directory"
```

3. In Windows PowerShell, use `npm.cmd` instead of `npm`. Some npm and Node versions in PowerShell drop the `--` separator, and the flags never reach the Rayfin CLI:

```powershell
npm.cmd create @microsoft/rayfin@latest -- semantic-directory-lab --template https://github.com/microsoft/awesome-rayfin --template-name "Semantic Directory"
```

4. If the CLI asks a question, accept the default. Do not add a workspace. Do not sign in. Scaffolding does not need a Rayfin sign-in, and this lab does not deploy.
5. Read the end of the output. You want a project created in `semantic-directory-lab`, and a list of installed Rayfin agent files.
6. Open the folder and make sure the packages are installed. Running `npm install` again is safe if the scaffolder already did it:

```bash
cd semantic-directory-lab
npm install
```

7. Commit the untouched template so every later change shows up in `git diff`:

```bash
git init
git add -A
git commit -m "Semantic Directory template, untouched"
```

If `git init` says the folder is already a repository, skip it and run the other two lines.

8. Start the app:

```bash
npm run dev
```

9. Open `http://localhost:5173` in your browser. Vite prints the address. If 5173 is busy, Vite picks the next port, and the template already allows 5174 and 5175.
10. Open the folder in VS Code: `code .`

Check before section 3:

- The page title reads **Contoso Sales Directory**, with a search box under it.
- A **Demo data** banner says you are exploring a sample Contoso Sales model.
- A small chip reads **Demo**. Hover it for the tooltip.
- There was no sign-in page.

> **Note:**
> `npm run dev` first runs `rayfin env --framework vite` (the `predev` script). With no `rayfin/.env` file, it has nothing to write, and the app stays in Demo mode. That is expected. If `predev` fails on your machine, run `npx vite` to start the same dev server.

<!-- Screenshot: landing page, Contoso Sales Directory, Demo chip and banner -->

## 3. Tour the app

Click through the app before you open a single file. You need to know what it does before you ask the agent to change it.

1. **Landing.** The title, a search box, a constellation of the model, and three buttons under **Explore the model**: **Model health**, **Path finder**, and **Impact analysis**.
2. **Search.** Type `margin`. Results show measures such as Gross Margin %, Margin Target %, and Margin vs Target, with the reason each one matched. Use the filter chips **All**, **Measures**, **Dimensions**, and **Tables** to narrow the list.
3. **A measure.** Open **Gross Profit**. You see:
   - **What is it**: the description, the business topic (its display folder, Profitability), and the format.
   - **Built from**: the measure DNA. Gross Profit is `[Total Sales] - [Total Cost]`, so it shows those two measures and the columns under them.
   - **Formula**: the exact DAX.
   - A family strip, **Slice by** suggestions, and **Questions it can answer**.
4. **A column.** Search `Category` and open `Product[Category]`. You see the table it rolls up to and **Measures that use this field**.
5. **A table.** Open the `Sales` table. You see **Structure** (10 columns), **Connects to**, and Direct Lake as its storage mode.
6. **Model health.** Open it from the landing page or the command palette. Every check should pass on the demo, with a score of 100 and grade A. The checks are: measures missing a description, tables with no relationship, measure names that collide with a column, measures missing a format string, and inactive relationships (information only).
7. **Path finder.** Pick `Customer` and `Product`. The path goes through `Sales`, because both are dimensions of that fact.
8. **Impact analysis.** Pick **Total Sales**. Many measures sit downstream of it, such as Net Sales, Gross Profit, and Sales YTD. This is the view you want before you change a base measure.
9. **Export.** On a results page, choose **Export** in the header. You can download a data dictionary as CSV or Markdown. With no model name set, the file is `semantic-model-dictionary.csv` or `.md`.
10. **Command palette.** Press Ctrl K, or Cmd K on a Mac. Every tool, both exports, copy link, light or dark, and go home are there.
11. **Light and dark.** Use the toggle in the header. The choice is stored in your browser.

Look at the address bar while you click. The view lives in the hash, for example `#tool=health` or `#sel=measure%3Agross%20profit`. **Copy link to this view** shares exactly what you see.

> **Note:**
> One demo measure is worth a second look. **Order Count** is `DISTINCTCOUNT(Sales[SalesKey])`, and its description says it counts distinct order lines. That is the same line versus order trap you checked in Lab 3, where Orders had to be 93,470 and not 223,974. The stretch goal **Review the demo DAX** asks the agent to find it.

<!-- Screenshot: Gross Profit detail, Built from and Formula -->

<!-- Screenshot: Model health, score 100, grade A -->

## 4. Have the agent learn the codebase

### Check the agent files

The template itself ships no `AGENTS.md`, no Copilot instructions, and no skills. The Rayfin CLI adds them when it scaffolds. Check that you have them:

1. In the VS Code Explorer, look for `AGENTS.md` at the project root, `.mcp.json` at the root, and folders under `.agents/skills/`, such as `rayfin` and `rayfin-connectors`.
2. Open `AGENTS.md`. It tells the agent to load `.agents/skills/rayfin/SKILL.md` and the `rayfin` MCP server before it writes Rayfin code, and to use the MCP tools `search_docs`, `get_doc`, `list_docs`, and `discover_packages` for Rayfin docs.
3. Open a new chat, set it to **Agent**, and type `/`. If `rayfin` shows in the list, the skills are loaded.
4. Run **MCP: List Servers** from the Command Palette. If `rayfin` is there, start it.

If the files are missing, run `npx rayfin init ai-files install` in the project folder, then commit.

If `rayfin` is not in **MCP: List Servers**, VS Code did not pick up `.mcp.json`. VS Code reads workspace servers from `.vscode/mcp.json`. Create that file with this content, which is the same server the CLI wrote:

```json
{
  "servers": {
    "rayfin": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@microsoft/rayfin-mcp", "start"]
    }
  }
}
```

Most of this lab is plain React and TypeScript, so the Rayfin skill and server matter less than they would for a data model. They matter for the Live mode stretch goals.

### Read first

Send this in Agent mode. This turn changes nothing.

```text
Read this project before we change anything. Do not edit, create, or delete any file. Do not run npm install or rayfin commands.

Start with README.md, package.json, rayfin/rayfin.yml, fabric.yaml, and AGENTS.md if it exists.
If .agents/skills/rayfin/SKILL.md exists, read it too.

Then explain, in short sections:
1. The project structure: what lives in src/catalog, src/components/catalog, src/hooks, src/queries, src/services, src/lib, and scripts.
2. Where the demo data lives, which script generates it, and which npm script runs that script.
3. How the app decides between Demo mode and Live mode. Name the files and the exact checks.
4. In Live mode, how metadata reaches the UI: which DAX files, which hook, which client.
5. Where the Model health rules are defined, and how the health view renders them.
6. Where the Export menu builds the CSV and Markdown data dictionary.
7. Which Rayfin services rayfin.yml turns on, and which are off.

Quote file paths for every claim. If you are not sure, say so. Do not guess.
Finish with the three files you would touch to add a new Model health rule.
```

**Why this prompt works**

It forbids edits and installs, so the first turn is a pure read, the same as the read-first turn in Lab 3. The file list at the top points the agent at the files that define this app, and the optional skill line uses the Rayfin context only if it is there. Each question has a right answer in the code, so you can check the reply against section 3 and the map file. Asking for file paths stops a generic React answer. The last line sets up section 5.

Check the reply. You want these answers, or something close:

- Demo data: `src/catalog/data/catalog.dataset.json`, written by `scripts/build-demo-data.mjs`, run with `npm run build:demo`.
- Demo or Live: `bootstrapAuth()` in `src/services/rayfin-auth.service.ts` returns `null` when any of the five `VITE_*` values is missing, and `isModelConfigured()` in `src/lib/model-config.ts` treats the all-zero GUIDs as not configured.
- Live metadata: `src/queries/metadata/measures.dax`, `tables.dax`, `columns.dax`, and `relationships.dax`, which call `INFO.VIEW.MEASURES()` and the others. `src/hooks/use-catalog-metadata.ts` runs them against the `model` connection.
- Health rules: `src/catalog/model/health.ts`, rendered by `src/components/catalog/health-view.tsx`, tested in `src/catalog/model/health.spec.ts`.
- Export: `src/catalog/export/data-dictionary.ts`, `src/lib/export-actions.ts`, and `src/components/catalog/export-menu.tsx`.
- Services: `auth` and `staticHosting` on. `data`, `storage`, and `functions` off.

If the agent says it edited a file, run `git status`, restore the file, and send the prompt again.

## 5. Build with your agent

Send these one at a time. After each one, check the browser (Vite reloads the page), run the checks, and commit before the next prompt.

### Rebrand for Prague

A warm-up. One file, and you see the result at once.

```text
Rebrand the app for the Power Conference Prague workshop. Change only src/app.config.ts.

- name: Power Conference Directory
- shortName: PC Directory
- tagline: Search {model} at Power Conference Prague 2026. Measures, columns, tables, and how they connect.
- demoBanner.body: You're exploring a sample Contoso Sales model for the Prague workshop. Connect your own Fabric workspace and semantic model to go live.

Keep nameTemplate as {model} Directory, so the title still reads Contoso Sales Directory.
Keep modelName empty, so the demo still names itself.
Do not use em dashes or en dashes in the new text.
Do not touch any other file. When done, run npx tsc -b and report the result.
```

**Why this prompt works**

The template keeps all of its branding in `src/app.config.ts`, and the prompt limits the change to that one file. It gives the exact strings, so there is nothing to invent. Keeping `nameTemplate` and an empty `modelName` protects the title logic in `calm-landing.tsx`, which fills `{model}` from the demo bundle's name. The type check proves the edit still compiles.

Check:

- The search line under the title mentions Power Conference Prague 2026.
- The **Demo data** banner mentions the Prague workshop.
- `git diff --stat` shows only `src/app.config.ts`.

Commit: `git commit -am "Rebrand for Prague"`.

### A new health rule: columns without a description

This is the main build. It follows the pattern the agent found in section 4: one rule in `health.ts`, one test in `health.spec.ts`, and no UI change, because the health view renders every rule it gets.

```text
Add one new rule to the Model health scorecard in src/catalog/model/health.ts.

Rule:
- id: column-no-description
- label: Visible columns missing a description
- severity: medium
- weight: 10
- offenders: every visible column (isHidden is false) whose description is empty or only spaces. Show each one as Table[Column], using the column's table and displayName.
- population: the number of visible columns
- hint: Add a short description so report authors know what each field holds.
- pass: Every visible column has a description.

Follow the existing pattern exactly: compute the offenders next to the other rules, then add one makeRule call to the rules array. Do not change the existing rules, their weights, or the scoring formula. Do not change health-view.tsx.

Then add tests to src/catalog/model/health.spec.ts, using the helpers in src/catalog/test-fixtures.ts:
1. A visible column with no description is an offender. A hidden column with no description is not.
2. A column with a description is not an offender.

The existing test that expects a clean model to score 100 uses a column with no description, so the new rule will break it.
Fix that test by giving its column a description. Do not loosen the expected score. Tell me you changed it.

Run npm test and npx tsc -b. Report both results.
Then tell me, from src/catalog/data/catalog.dataset.json, which visible demo columns have no description and what the new demo score should be.
```

**Why this prompt works**

Every field of the rule is named, so the agent copies the shape of the five rules that already exist instead of inventing a new system. Visible columns only matches how the other rules treat measures and tables. `Table[Column]` makes offenders easy to find in the app. The two tests pin the behavior that matters: hidden columns are skipped. The existing "clean model scores 100" test in `health.spec.ts` builds a column with no description, so the prompt tells the agent how to fix it honestly instead of weakening the test. Leaving `health-view.tsx` alone works because the view groups whatever rules come back. The last line asks the agent to predict the demo result, so you can check its math against the browser.

Check in the browser:

1. Open **Model health**.
2. Under **Issues affecting the score**, you see **Visible columns missing a description**, Medium, with 4 of 27.
3. Show the items. You want `Geography[Continent]`, `Geography[State]`, `Product[Color]`, and `Store[OpenDate]`.
4. The score drops from 100 to 99. The penalty is 10 times 4 divided by 27, about 1.5 points, and the score is rounded. The grade stays A.

Check in the terminal:

- `npm test` passes, including the new tests.
- `npx tsc -b` finishes with no errors.

Commit: `git commit -am "Health rule: visible columns missing a description"`.

### Export measures as TMDL

The existing export writes a data dictionary. This one writes the measures as TMDL, the same text format you diffed in Lab 3, so you can paste a measure into another model.

Words in angle brackets in this prompt, such as `<name>` and `<dax>`, describe values the code fills in. Leave them as they are when you paste.

```text
Add a third export format: the model's measures as TMDL.

Where it goes:
- src/catalog/export/: a new pure function measuresToTmdl(catalog) that returns a string. No React in that file.
- src/lib/export-actions.ts: extend DictionaryFormat with "tmdl", and download the file as <stem>.tmdl with the mime type text/plain. Use the same stem as the other exports.
- src/components/catalog/export-menu.tsx: a third option named TMDL, under CSV and Markdown, with the hint Measures as TMDL.
- src/pages/catalog-page.tsx: a matching command palette action, next to the two dictionary exports.

What measuresToTmdl writes:
- Read catalog.measures. Skip hidden measures.
- Group by the measure's table. For each table, write one line: table <name>, then a blank line.
- For each measure, indented with one tab:
  - if it has a description, one line per description line, starting with ///
  - measure <name> = <dax>
  - then, indented with two tabs, formatString: <formatString> if there is one, and displayFolder: <displayFolder> if there is one.
- Quote a table or measure name in single quotes when it contains anything other than letters, digits, or underscores. Double any single quote inside the name.
- If the DAX has line breaks, put it on the lines after measure <name> =, indented with three tabs.
- If a measure has no DAX, write the measure line with = 0 and a /// line that says the DAX was not available. Do not invent DAX.

Add a test file next to the new function with at least these cases: a name with a space is quoted, a description becomes /// lines, and a hidden measure is skipped.

Run npm test and npx tsc -b. Report both results.
Do not change the CSV or Markdown output.
```

**Why this prompt works**

It names one file per layer, which matches how the template splits pure logic (`src/catalog/export/`), browser actions (`src/lib/`), and UI (`src/components/`). The TMDL rules are spelled out, including quoting and multi-line DAX, so the agent does not guess at the format. The measure fields it uses, `dax`, `description`, `formatString`, and `displayFolder`, are real fields on `MeasureMeta` in `src/catalog/model/types.ts`. "Do not invent DAX" covers measures with no expression. The tests and the type check prove it works before you click anything.

Check in the browser:

1. Choose **Export** in the header, then **TMDL**. A file named `semantic-model-dictionary.tmdl` downloads.
2. Open it. The first line is `table Measures`, followed by 24 measures.
3. Find Gross Margin %. You want something like this, with tabs for the indent:

```tmdl
table Measures

	/// Gross profit as a share of revenue.
	measure 'Gross Margin %' = DIVIDE([Gross Profit], [Total Sales])
		formatString: 0.0%
		displayFolder: Profitability
```

The description text comes from the demo data, so yours may differ slightly. The quotes around `Gross Margin %` and the `formatString` and `displayFolder` lines should match.

4. Press Ctrl K and type `tmdl`. The new palette action is there.

Commit: `git commit -am "Export measures as TMDL"`.

> **Note:**
> The TMDL file is a snippet, not a full model. It is good for reading, diffing, and copying a measure into a PBIP by hand. Do not drop it into a semantic model folder and expect Desktop to load it without review.

## 6. Bring in your Lab 3 Contoso model, still offline

Time left over? Point the directory at the model you shaped in Lab 3. Nothing is published. The agent reads the model on your machine and writes a new demo bundle, so the app still runs with no sign-in and no powerbi.com connection.

The new data goes in a new script, so the original Contoso Sales demo is one command away: `npm run build:demo`.

Pick one route:

- **MCP route (Windows, Lab 3 done).** Open `lab3/model/Contoso 1M.pbip` in Power BI Desktop. In VS Code, open the `semantic-directory-lab` folder, check that `powerbi-modeling-mcp` from the `powerbi-authoring` plugin is running (**MCP: List Servers**), and use the prompt below as written.
- **File route (any OS).** Add the `data-conference` repo folder to the VS Code workspace (**File > Add Folder to Workspace**). In the prompt below, replace the two lines that start with `Read the model with` and `If the semantic-model-authoring skill` with this one line:

```text
Read the TMDL files under lab3/model/Contoso 1M.SemanticModel/definition in the data-conference repo. Do not edit them.
```

**Why this prompt works**

It swaps the live MCP read for a read of the same model on disk, and keeps the Lab 3 rule: read only, no edits. Everything else in the prompt stays the same.

The full prompt, for the MCP route:

```text
Build a second demo bundle for this app from my Lab 3 Contoso 1M model. Do not change the model.

Read the model with the powerbi-modeling-mcp tools only, connected to Contoso 1M in Power BI Desktop. Do not edit TMDL files.
If the semantic-model-authoring skill is loaded, use it for how to read the model.
Read: tables, columns (name, data type, hidden, description, display folder), measures (name, table, DAX, description, display folder, format string, hidden), and relationships (from table and column, to table and column, active or not).

Leave out every table named LocalDateTable_* or DateTableTemplate_*, and every relationship that touches one.

Then, in this app:
- Copy scripts/build-demo-data.mjs to scripts/build-lab3-data.mjs. Keep the output file and the dataset shape exactly the same.
- Replace TABLES, COLUMNS, MEASURES, and RELATIONSHIPS with what you read. Use the model's real names, including the spaces in order rows and currency exchange. storageMode is Import for every table.
- Set source.model to Contoso 1M (Lab 3) and source.workspace to Local Power BI Desktop.
- Replace SOURCE_SYSTEMS with one system: id ContosoCSV, label Contoso Data Generator CSV, what: CSV files in lab3/data. Set each table's sourceSystem to ContosoCSV and physicalSource to its CSV file name, for example sales.csv.
- Set FRESHNESS, QA_TIEOUT, and GLOSSARY to empty arrays. Keep ADOPTION, but set every number to 0 and every list to empty.
- Add an npm script build:lab3 that runs node scripts/build-lab3-data.mjs.
- Do not change scripts/build-demo-data.mjs or any file in src/.

Run npm run build:lab3, then npx tsc -b and npm test. Report the counts the script prints and both results.
If tsc or a test fails because of empty arrays, tell me which file expects data. Do not change src/ to fix it without asking.
```

**Why this prompt works**

The read uses the same MCP server and the same rules as Lab 3: MCP tools only, no TMDL edits, no model change. Leaving out the local date tables keeps the 10 hidden auto date tables out of the directory. Copying the generator instead of editing it keeps the original demo safe, and keeping the dataset shape means no UI code has to change. The fake demo extras (freshness, tie-out, glossary) are emptied rather than invented. The last line stops the agent from changing app code quietly to make a test pass.

Check in the browser (Vite reloads after the JSON file changes):

1. The title reads **Contoso 1M (Lab 3) Directory**. The Demo chip stays, because no live model is connected. That is correct.
2. Search finds the eight data tables: `currency exchange`, `customer`, `date`, `order rows`, `orders`, `product`, `sales`, and `store`. No `LocalDateTable` shows up.
3. If you finished Lab 3, the `Sales Measures` table holds Sales Amount, Total Cost, Margin, Margin %, Orders, Customers, and Sales YoY. Open **Margin**. **Built from** shows Sales Amount and Total Cost. If you did not finish Lab 3, there are no measures, and that is also correct.
4. **Model health**, **Inactive relationships** lists one item: `sales` to `date`. That is `sales[DeliveryDate]`, the inactive relationship from the Lab 3 README.
5. **Path finder** from `sales` to `orders`. There is no direct relationship between them, so the path goes through `customer` or `store`.
6. **Visible columns missing a description**, your rule from section 5, lists many columns. Lab 3 added descriptions to tables and measures, not to columns. That is your next Lab 3 prompt.

Go back to the original demo any time with `npm run build:demo`. Commit when you are happy: `git add -A && git commit -m "Lab 3 Contoso bundle"`.

## 7. Save a project skill

The prompts in this lab teach the agent how this codebase is put together. Save that as a skill, so the next chat starts with it.

```text
Write a project skill for this repo. Do not change any other file.

Create .agents/skills/semantic-directory/SKILL.md with YAML front matter:
- name: semantic-directory
- description: one sentence that says when to use it: adding features, health rules, exports, or demo data to this Semantic Directory app.

Body, short and specific to this repo:
- A map: where demo data, health rules, exports, live DAX queries, and branding live. File paths only from this repo.
- Do and don't: keep pure logic in src/catalog with no React, add a test next to every new function, run npm test and npx tsc -b before saying done, do not touch src/fabric.generated.ts by hand, do not change Live mode files for a Demo mode feature, no em dashes in UI text.
- Recipes, one short list each: add a Model health rule, add an export format, regenerate a demo bundle.
- The prompts we sent in this chat, in order, with one line on why each is shaped that way.

Keep it under 120 lines. Then type / in a new chat and tell me if semantic-directory shows up.
```

**Why this prompt works**

It writes one skill with a name and a description of when to use it, the same shape as the `skills.md` in Lab 3 and the Rayfin skills the CLI installed. It goes in `.agents/skills/`, next to those Rayfin skills. The map and the recipes come from what the agent has already read in sections 4 to 6, so they are facts about this code, not general React advice. The line limit keeps it a skill and not a second README.

Check: open the file, read the recipes, and commit it.

## 8. Done when

You are done when every line below is true. Sections 6 and 7 and the stretch goals are not required.

- [ ] `semantic-directory-lab` was scaffolded from awesome-rayfin with `--template-name "Semantic Directory"`, and the untouched template is the first commit.
- [ ] `npm run dev` serves the app at `http://localhost:5173` with the Demo chip and no sign-in.
- [ ] You opened Gross Profit and read **Built from** and **Formula**, and you used Model health, Path finder, and Impact analysis.
- [ ] The agent explained Demo mode and Live mode with file paths, without editing a file.
- [ ] The tagline and the demo banner mention Power Conference Prague, and only `src/app.config.ts` changed for that.
- [ ] Model health shows **Visible columns missing a description** with 4 of 27, and the score is 99.
- [ ] **Export** has a TMDL option, and the file starts with `table Measures`.
- [ ] `npm test` and `npx tsc -b` both pass.
- [ ] `git log` shows one commit per feature.

## Stretch goals

Do these only after section 8 is true. The first two need Microsoft Fabric and a connection to powerbi.com. The rest stay on your laptop.

> **Note:**
> Live mode and deployment are not offline. `npx rayfin login` signs you in to Fabric with Entra ID. `npx rayfin up` creates a Rayfin item in a Fabric workspace and hosts the app at `https://<app>.<region>.fabricapps.net`. In Live mode, the app sends DAX `INFO.VIEW` queries, and later member value queries, to your semantic model through the Fabric portal. You need a Fabric workspace where you are allowed to create items, and read access to the semantic model. Model metadata is read with `INFO.VIEW`, which is not affected by row level security. Member values skip columns protected by row level security.

### Deploy to Fabric with rayfin up

Steps from the template README. Run them in the project folder:

1. Sign in: `npx rayfin login`. A Microsoft account picker opens.
2. Copy your workspace URL from the Fabric portal. It is the page that ends in `/groups/<id>/list`.
3. Deploy: `npx rayfin up --workspace-uri "<your Fabric workspace URL>"`. This regenerates `src/fabric.generated.ts`, runs `npm run build:fabric`, deploys the app as a Rayfin item, and writes the backend settings the app reads.
4. Check it and copy the hosting URL: `npx rayfin up status`.
5. First deploy only: add the hosting URL under `services.auth.allowedRedirectUris` in `rayfin/rayfin.yml`, then run the same `rayfin up` command again. Sign-in only completes for redirect URIs the backend trusts.
6. Open the app from the workspace item list in the Fabric portal, not from the bare URL. Sign-in goes through the Fabric iframe.

Then ask the agent to explain what changed:

```text
I just ran npx rayfin login and npx rayfin up. Do not change any file.
List every file that changed or appeared since my last commit, using git status.
For each one, say what wrote it (rayfin up, rayfin env, or fabric-app-data), what it holds, and whether it belongs in git.
Check rayfin/.gitignore and the root .gitignore and tell me if any file with a key or an id is not ignored.
Do not print secret values in the chat.
```

**Why this prompt works**

`rayfin up` writes several files at once, and you should know which ones hold workspace ids and keys before you commit. The prompt is read-only and works from `git status`, so the agent reports facts. The template's `rayfin/.env.example` already says `rayfin/.env` and `rayfin/.deployments.json` are per user and must not be committed. The last line keeps keys out of the chat log.

### Point it at the Lab 3 Contoso model in a workspace

1. Publish `Contoso 1M` from Power BI Desktop to a Fabric workspace. Or use the sample model the instructor published, if you have Build permission on it.
2. In the Fabric portal, open the semantic model and copy its URL.
3. Bind it under the alias `model`, which is the connection name the app queries:

```bash
npx fabric-app-data add semanticModel model --from-url "<your semantic model's Fabric URL>"
```

4. Run `npx rayfin up --workspace-uri "<your Fabric workspace URL>"` again. It regenerates `src/fabric.generated.ts` from `fabric.yaml` and redeploys.
5. Open the app from the Fabric portal. The chip reads **Live**, and the directory shows the published model.

```text
The app is now bound to a live semantic model in fabric.yaml. Do not change any file.
Explain, with file paths, exactly what happens from page load to the first search result in Live mode:
which auth call runs, which DAX files are sent, in what order, how the results are normalized, and what the app shows if the model cannot be reached.
Then compare the live catalog to the Lab 3 bundle from section 6: which fields does the live path fill that the bundle did, and which only the bundle had (families, source systems, trust)?
```

**Why this prompt works**

You now have the same model in two forms, a local bundle and a live connection, and the prompt asks the agent to compare them from the code. The README says the demo bundle stands in as a fallback when the live model cannot be reached, and the agent should find where that happens. The question about which fields only the bundle has matches the comments in `src/catalog/model/types.ts`, which mark DAX lineage, families, and trust as bundled fields.

> **Note:**
> Once the app is bound to a model and deployed, opening it outside the Fabric portal shows a "can't open this app outside Fabric" notice instead of the demo. To get local Demo mode back, set `fabric.yaml` to the all-zero GUIDs, regenerate with `npx fabric-app-data generate -o src/fabric.generated.ts`, and rename `.env.local`.

### Review the demo DAX

Offline. A Lab 3 habit applied to someone else's model.

```text
Review the DAX of every measure in src/catalog/data/catalog.dataset.json. Do not change any file.

For each measure, check that the DAX does what its description says.
Pay attention to:
- distinct counts on a line key versus an order key
- measures that hardcode a number
- time intelligence that needs a marked date table
- measures whose name says one thing and whose folder says another

Report only real findings, with the measure name, the DAX, and one sentence on the risk.
If a measure is fine, do not list it.
```

**Why this prompt works**

It is read-only, and every finding has to point at a real measure and its DAX. The checklist comes from Lab 3: Order Count is `DISTINCTCOUNT(Sales[SalesKey])`, which counts order lines, and Margin Target % is a hardcoded `0.42`. Time intelligence like `TOTALYTD` needs a marked date table, the same thing you fixed in Lab 3. "Do not list fine measures" keeps the reply short.

### A Power Conference theme

Offline. Light and dark mode already exist, so this one changes the colors.

```text
Add a Power Conference color theme for light and dark mode. Change only src/global.css.

First, find the CSS custom properties that drive the theme tokens (primary, accent, background, card, border, and so on) for light and dark.
Show me the current values before you change them.

Then map these brand colors onto the tokens:
- ink #2a2a3e
- navy #23527c
- plum #8f2b86
- teal #3badbf
- orange #e36b2a
- gold #eac11f
- lavender #d8deec
- surface #f7f9fb
- muted #5a6a7a

Use plum for the primary color, teal for accents, surface for the light background, and ink for the dark background.
Keep text contrast at WCAG AA or better for body text in both modes. If a pair fails, pick the nearest brand color that passes and tell me.
Do not change component files. Run npm run build and report the result.
```

**Why this prompt works**

The README says styling uses Tailwind CSS v4 with CSS custom properties for light and dark, so one file holds the colors. Asking for the current values first means the agent reads the token names instead of guessing. The colors come from the powerconference.cz brand. The contrast rule keeps the app readable, and the build proves nothing broke.

### Add a test for the TMDL export

Offline. If your section 5 tests are thin, make them real.

```text
Strengthen the tests for measuresToTmdl. Do not change the function unless a test proves a bug, and if so, show me the failing test first.

Add cases for:
- a measure name with a single quote in it
- a DAX expression with line breaks
- a measure with no description, no format string, and no display folder
- two measures on two different tables, which must produce two table blocks
- a measure with no DAX

Use the helpers in src/catalog/test-fixtures.ts. Run npm test and report the result.
```

**Why this prompt works**

These are the edge cases the section 5 prompt described but may not have tested. "Show me the failing test first" keeps the agent from rewriting working code. The fixtures file gives the agent the same `meas()` and `catalog()` helpers the existing health tests use.

### Compare with Finance Analytics

Offline. Scaffold a second gallery template next to the first one, in your labs folder:

```bash
npm create @microsoft/rayfin@latest -- finance-analytics-lab --template https://github.com/microsoft/awesome-rayfin --template-name "Finance Analytics"
cd finance-analytics-lab
npm run dev
```

Its README says `npm run dev` runs offline on bundled sample data, with no sign-in. Then open both folders in one VS Code workspace and ask:

```text
Compare the two Rayfin apps in this workspace: semantic-directory-lab and finance-analytics-lab. Do not change any file.

For each, answer from the code with file paths:
- What does Demo or offline mode read, and where does that data live?
- How would it connect to a live semantic model? Which file holds the connection, and which SDK call runs the query?
- Which Rayfin services does rayfin/rayfin.yml turn on?
- What does each one do that the other cannot?

Finish with one paragraph: which template is the better start for a report catalog, and which for a finance dashboard, and why.
```

**Why this prompt works**

Both templates read a semantic model through `@microsoft/fabric-app-data` in live mode and run offline on bundled data. So the comparison is about design, not about which one talks to Power BI. File paths keep the answer grounded. The last paragraph is the decision you make when you start a real project.

### Copy DAX from the Formula section

Offline. A quick way to move a measure into the Lab 4 report or a Lab 3 MCP prompt.

```text
On the measure detail view, add a small Copy DAX button next to the Formula section title.
It copies the measure's DAX to the clipboard and shows a short confirmation.
Follow the clipboard pattern in src/components/catalog/copy-link-button.tsx, including its fallback when the clipboard API is not available. Do not add a new package.
Hide the button when the measure has no DAX.
Add one test for the hide rule. Run npm test and npx tsc -b and report both.
```

**Why this prompt works**

The **Formula** section already renders the DAX in `src/components/catalog/deep-detail.tsx`, so the button has an obvious home. Following `copy-link-button.tsx` reuses a clipboard pattern the template already has, fallback included, and "no new package" stops a dependency for a small feature. The hide rule covers a measure with an empty expression, so the button never copies nothing.

## If something fails

- **`npm create` ignores `--template-name` and asks which template.** PowerShell dropped the `--`. Use `npm.cmd create ...`, or pick **Semantic Directory** from the list.
- **The scaffold fails while fetching the template.** The CLI fetches it from GitHub with git. Check `git --version`, the venue Wi-Fi, and a proxy. Try again on a phone hotspot.
- **`npm install` fails with an engine error.** Node is too old. You need 22.12 or later, the workshop minimum. Install 22 LTS, open a new terminal, and run `npm install` again.
  > **Note:** On Windows, you can install Node.js 24 with `winget install -e --id OpenJS.NodeJS.24`. Open a new terminal after it finishes so `node` is on your PATH.
- **`npm run dev` fails in `predev`.** That is `rayfin env --framework vite`. Start the dev server with `npx vite` instead. Demo mode does not need `.env.local`.
- **A sign-in page or "can't open this app outside Fabric" shows up.** The app found all five `VITE_*` values in a `.env.local` file, so it went to Live mode. For this lab, rename `.env.local` to `.env.local.off` and restart `npm run dev`.
- **The page is blank.** Open the browser dev tools console. A TypeScript error from the last agent edit is the usual cause. Run `npx tsc -b`, paste the error into the chat, and ask the agent to fix only that error.
- **The new health rule does not show.** Check that the agent added a `makeRule` call to the `rules` array, not only the offender list. Reload the page. If the rule has no offenders it shows under **Passing checks**, not under issues.
- **The score did not move.** The rule weight is 0, or the rule counts hidden columns too. Check `weight: 10` and the `isHidden` filter.
- **The TMDL download is empty or has no measures.** The function read hidden measures only, or read the dictionary instead of `catalog.measures`. The dictionary has no DAX. Point the agent at `MeasureMeta` in `src/catalog/model/types.ts`.
- **`/` does not list the Rayfin skills.** Check that `.agents/skills/rayfin/SKILL.md` exists. If not, run `npx rayfin init ai-files install`. If the files exist but do not list, start your prompt with `Read AGENTS.md and .agents/skills/rayfin/SKILL.md first.`
- **Section 6: the agent cannot see the Desktop model.** `Contoso 1M.pbip` must be open in Desktop. See **If something fails** in Lab 3. Or use the file route.
- **Section 6: `LocalDateTable` tables show up in the directory.** The filter was skipped. Ask the agent to remove every table and relationship whose name starts with `LocalDateTable_` or `DateTableTemplate_` from `build-lab3-data.mjs`, then run `npm run build:lab3` again.
- **You want the template back.** `git restore .` undoes uncommitted edits. `git log` and `git reset --hard <commit>` go back to a commit. `npm run build:demo` puts the original Contoso Sales demo back.

Ask the instructor for help if the scaffold will not run. You can still do sections 3 to 5 on a neighbor's screen and the read-first prompt on your own.

## Next lab

[Lab 6: IBCS Trainer game](../lab6/README.md) scaffolds a second awesome-rayfin template with the same `npm create` command and the same read-first prompt. This time the agent cuts the app loose from Fabric so it runs fully on your laptop, then you add game features.

# Lab 3: MCP servers to shape the model

Your agent shapes the Contoso semantic model through MCP.

## Goal

Lab 3: MCP servers to shape the model.

Task: You and your agent shape the Contoso semantic model through MCP.

Flow: Connect the model, then Shape with MCP, then Verify in Desktop.

**Goal:** Connect the agent to a model and improve it through MCP.

**Builds on:** Labs 1 and 2. You still open with the outcome, keep each turn small, and check the result yourself. Here the agent reads before it changes anything, and git takes the place of the Undo button.

**New in this lab:** MCP servers, skills, and the Skills for Fabric `powerbi-authoring` plugin that installs both. You install the plugin here and reuse it in Labs 4 and 5.

The model is `lab3/model/Contoso 1M.pbip`. The rows live in `lab3/data/`. There are no measures yet. That is the work.

When the lab is done, an attendee can:

- Show the `semantic-model-authoring` skill and the `powerbi-modeling-mcp` server from Skills for Fabric loaded in the chat.
- See the eight data tables, plus a `Sales Measures` table the agent added.
- Use Sales Amount, Total Cost, Margin, Margin %, Orders, Customers, and Sales YoY.
- Read a description on each data table and on each new measure.
- Hide the key columns and stop the keys that still aggregate from doing so.
- Mark `date` as the date table.
- Show the change in a matrix, and show it again as a git diff.

## Key ideas

Four terms you meet in this lab. The rest of the day uses them.

- **MCP server.** A program that gives the agent tools it can call. The Power BI Modeling MCP server, registered as `powerbi-modeling-mcp`, has tools such as `measure_operations` and `transaction_operations` that read and change a model open in Power BI Desktop.
- **Skill.** A folder with a `SKILL.md` file: a name, a description of when to use it, and the steps and rules for one job. The agent loads it when the task matches, or when you type `/` and its name. `semantic-model-authoring` is the skill for model work.
- **Plugin.** A package that installs skills and MCP servers together. The `powerbi-authoring` plugin from Skills for Fabric holds two skills, `semantic-model-authoring` and `powerbi-report-cli`, and registers `powerbi-modeling-mcp`.
- **Read, plan, approve, then commit.** The agent reads the model, writes a plan, and waits. Each change runs in a transaction that stops before commit so you can review it. After Desktop saves, git shows the change and can undo it.

## Time and pace

This lab is the hands-on part of Block 4 (13:00 to 14:00) on Wednesday 2 December 2026. Lab time is 13:30 to 14:00 (30 minutes). You connect an agent to the Contoso model, read it before you change it, and leave with measures, descriptions, and a git diff you can undo.

Install Skills for Fabric (section 1) before 13:30, during the lecture or the break. It downloads files and needs a VS Code reload. Do not leave it for lab time.

Suggested pace:

- Minutes 0 to 6: sections 1 and 2. The PBIP is open, `DataFolder` points at your `lab3/data` folder, and the refresh has finished. No prompt yet.
- Minutes 6 to 12: sections 3 and 4. The agent is connected, the largest tables are named, and the plan is not applied.
- Minutes 12 to 24: section 5. Measures, then descriptions, then keys and the date table.
- Minutes 24 to 30: sections 6 and 7. A matrix in Desktop, a look at the git diff, and a `skills.md` draft.
- If you are behind at minute 20: finish the measures and the matrix in section 6. Skip key cleanup, auto date tables, and the stretch goals.

> **Note:**
> Commit the repo before the first change. Git is the undo. A transaction in the MCP server lets you review a change before it stays, and `git diff` shows the TMDL after Desktop saves.

> **Note:**
> Use the local Power BI Modeling MCP server for this lab. It can see Power BI Desktop and a PBIP folder. The hosted server cannot. You get the local server from the `powerbi-authoring` plugin in Skills for Fabric, as `powerbi-modeling-mcp`, and you use the same plugin again in Lab 4. Register that one server, not two. If you already installed the Power BI Modeling MCP VS Code extension, disable it or stop its server. Two servers with the same tools make the agent pick the wrong one.

## Files in this folder

| File | What it is |
| --- | --- |
| `lab3/model/Contoso 1M.pbip` | Power BI project. Open this file. |
| `lab3/model/Contoso 1M.SemanticModel/` | TMDL for the model, including the hidden auto date tables. This is what git will diff. |
| `lab3/model/Contoso 1M.Report/` | A blank report page named Page 1, bound to that model. |
| `lab3/model/.gitignore` | Ignores `.pbi/localSettings.json` and `.pbi/cache.abf`. The cache is created on refresh and is not in git. |
| `lab3/data/*.csv` | Eight CSV files, 58,903,766 bytes together. SQLBI Contoso Data Generator V2, 100k scale. |

Leave these files as they are until section 5. If you want to experiment, commit first, or copy the folder somewhere else.

The CSV set is the ready-to-use `csv-100k` files from [sql-bi/Contoso-Data-Generator-V2-Data](https://github.com/sql-bi/Contoso-Data-Generator-V2-Data). The file names have no spaces. The table names in the model do, for two of them.

| File | Rows | What one row is |
| --- | --- | --- |
| `sales.csv` | 223,974 | One order line. `OrderKey` repeats. |
| `orderrows.csv` | 223,974 | One order line. Same grain as sales, without customer, store, dates, currency, or exchange rate. |
| `orders.csv` | 93,470 | One order. `OrderKey` is unique. |
| `customer.csv` | 104,990 | One customer. `CustomerKey` is unique. |
| `product.csv` | 2,517 | One product. `ProductKey` is unique. `ProductCode` in the file keeps leading zeros, such as `0101001`. |
| `store.csv` | 74 | One store. `StoreKey` is unique. |
| `date.csv` | 4,018 | One day, from 2016-01-01 through 2026-12-31. |
| `currencyexchange.csv` | 100,450 | One date and currency pair. |

`date` covers every `OrderDate` on `sales` and `orders` (2016-05-18 through 2025-12-31).

> **Note:**
> The generator calls this the 100k set because it is about 100,000 orders. This file has 93,470 orders. Use the counts in the table when you check the agent.

## What is already in the model

Checked from the TMDL in this repo.

Eight data tables. Two names contain a space:

- `currency exchange`
- `customer`
- `date`
- `order rows`
- `orders`
- `product`
- `sales`
- `store`

Also in the TMDL, hidden:

- 10 tables named `LocalDateTable_*`. Each is hidden and `showAsVariationsOnly`.
- 1 table named `DateTableTemplate_*`. It is hidden and private. It is the template Desktop uses for those local date tables.

No measures. No descriptions. No display folders. No column on the eight data tables is hidden. The key columns are visible.

Auto date/time is on for this file (`__PBI_TimeIntelligenceEnabled`). These 10 columns each have a hidden local date table and a date hierarchy variation:

| Column | Local date table |
| --- | --- |
| `customer[StartDT]` | `LocalDateTable_1e5812e0-ae14-4f36-948b-d331439ee3d8` |
| `customer[EndDT]` | `LocalDateTable_8d1d751b-a9d0-4a4e-8600-3b885fa17e58` |
| `customer[Birthday]` | `LocalDateTable_df4216d0-3e35-4b79-98d0-a75afba31888` |
| `date[Date]` | `LocalDateTable_553252fe-f678-4a5b-a6b0-47b046b9a2de` |
| `date[YearMonth]` | `LocalDateTable_6c7055c8-728e-44cc-bd38-449f69658b1b` |
| `date[YearMonthShort]` | `LocalDateTable_63cc90bd-4166-4171-bdd1-c9470c71afb1` |
| `orders[OrderDate]` | `LocalDateTable_c61f14f9-e246-475b-905c-442987e2f92f` |
| `orders[DeliveryDate]` | `LocalDateTable_e0d1f77c-7f27-494a-a7db-4d978721ae9c` |
| `store[OpenDate]` | `LocalDateTable_2622600c-7865-4a3f-ad5b-4c2b2a6fded3` |
| `store[CloseDate]` | `LocalDateTable_937d4199-dee6-475c-8044-d5ec74914636` |

`date` is not marked as a date table. `date[Date]`, `date[YearMonth]`, and `date[YearMonthShort]` each point at a local date hierarchy instead.

`date[YearMonth]` and `date[YearMonthShort]` are typed as date in Power Query. In `date.csv` they are text, such as `January 2016` and `Jan 2016`. Refresh can show errors in those two columns. `sales[OrderDate]` and `date[Date]` are real dates and still load.

`sales[OrderDate]` and `sales[DeliveryDate]` do not have their own local date tables. `currency exchange[Date]` does not either.

Relationships, 20 in total:

Active, from the many side to the one side, between the data tables:

- `orders[CustomerKey]` to `customer[CustomerKey]`
- `sales[CustomerKey]` to `customer[CustomerKey]`
- `order rows[OrderKey]` to `orders[OrderKey]`
- `order rows[ProductKey]` to `product[ProductKey]`
- `sales[ProductKey]` to `product[ProductKey]`
- `orders[StoreKey]` to `store[StoreKey]`
- `sales[StoreKey]` to `store[StoreKey]`
- `currency exchange[Date]` to `date[Date]`
- `sales[OrderDate]` to `date[Date]`

Inactive:

- `sales[DeliveryDate]` to `date[Date]`

The other 10 relationships are the auto date links in the table above. There is no relationship from `sales` to `orders`. Both facts reach `customer` and `store` on their own, and `order rows` carries the product lines for `orders`.

Summarize by, on the columns that surprise people:

- Many key columns are already None: `customer[CustomerKey]`, `product[ProductKey]`, `store[StoreKey]`, `orders[OrderKey]`, `orders[CustomerKey]`, `orders[StoreKey]`, `order rows[OrderKey]`, `order rows[ProductKey]`, `sales[CustomerKey]`, `sales[StoreKey]`, `sales[ProductKey]`.
- `sales[OrderKey]` is Count. `sales[LineNumber]` and `order rows[LineNumber]` are Sum.
- `customer[GeoAreaKey]`, `date[DateKey]`, `product[CategoryKey]`, `product[SubCategoryKey]`, `product[ProductCode]`, `store[StoreCode]`, and `store[GeoAreaKey]` are Count.
- `product[ProductCode]` and `store[StoreCode]` are whole numbers. The CSV `ProductCode` values such as `0101001` lose the leading zero under that type.
- `date[Year]`, `date[YearQuarterNumber]`, `date[YearMonthNumber]`, `date[MonthNumber]`, `date[DayofWeekNumber]`, `date[WorkingDay]`, and `date[WorkingDayNumber]` are Sum.
- `sales[Quantity]`, `sales[UnitPrice]`, `sales[NetPrice]`, `sales[UnitCost]`, and `sales[ExchangeRate]` are Sum. Quantity and the prices belong in measures. Summing `ExchangeRate` by itself is not a rate.

Each data table loads from the `DataFolder` parameter through a `FolderLoad` query. The query drops quote characters from the parameter, then keeps the CSV whose name contains `sales`, `orderrows`, `orders`, `customer`, `product`, `store`, `date`, or `currency`.

## 1. Before you start

Work through this list before you open the model. Fix a gap now. It is much slower to discover it after the first prompt.

- [ ] Windows. The local Power BI Modeling MCP server does not run on macOS, so the server the plugin starts will not run on a Mac either. On a Mac, use the hosted server for a Fabric model, or pair with a Windows machine for this lab. This lab uses Desktop, so Windows is the path.
- [ ] Power BI Desktop, current build. You need it to open a PBIP and refresh.
- [ ] PBIP open works. If **File > Options and settings > Options > Preview features** still lists Power BI projects (PBIP), turn that on and restart Desktop. If the checkbox is gone, open the `.pbip` directly.
- [ ] VS Code, with the GitHub Copilot Chat extension. Set chat to **Agent** mode.
- [ ] GitHub Copilot Pro or Pro+. A Microsoft 365 Copilot license does not take the place of GitHub Copilot.
- [ ] Node.js 22.12 or later, the workshop minimum. The plugin starts the MCP server with `npx`. Check with `node --version`.
  > **Note:** On Windows, you can install Node.js 24 with `winget install -e --id OpenJS.NodeJS.24`. Open a new terminal after it finishes so `node` is on your PATH.
- [ ] The `powerbi-authoring` plugin from Skills for Fabric is installed. Steps are in **Install Skills for Fabric in VS Code** below.
- [ ] All four checks in **Check that the skill and the server are loaded** pass. **MCP: List Servers** shows one Power BI server, `powerbi-modeling-mcp`, and it is running.
- [ ] The Power BI Modeling MCP VS Code extension is disabled, if you installed it before. You do not need it for this workshop.
- [ ] On GitHub.com, **MCP servers in Copilot** is on. Business and enterprise accounts often have this off until an admin enables it. If the server is installed and still missing from the tool list, this policy is the first thing to check.
- [ ] Git is installed. You can commit in this repo. Commit before section 5 so you can diff and revert.
- [ ] This repo is cloned with Git on a local disk, not in a OneDrive folder. The parameter default is `C:\repos\data-conference\lab3\data`. If your clone lives somewhere else, you will change that parameter in section 2.
- [ ] You can put Power BI Desktop and VS Code side by side. You will watch the model while the agent calls tools.

> **Note:**
> The local server and the hosted server are the same product with two installs. Hosted lives at `https://api.fabric.microsoft.com/v1/mcp/powerbi/authoring`. It reaches models in a Fabric workspace, and it has no transactions. A Fabric admin turns it on with the tenant setting **Users can use the Power BI Model Context Protocol server endpoint**. Nothing in that tenant setting blocks the local server. The local server talks to Desktop and to PBIP files on disk, and it can begin, commit, and roll back a transaction. Pick the local server today. The `powerbi-authoring` plugin gives you the local one.

> **Note:**
> Write and Build are different permissions on a model in the service. Write can create and change model objects. Build can query. With only Build, the server can run DAX and cannot change a measure. Desktop on your machine does not use that permission. You need Write, and XMLA set to Read Write on the capacity, only if you point the agent at a Fabric model instead of this PBIP.

### Install Skills for Fabric in VS Code

Do this install before 13:30, during the lecture or the break. It downloads files and needs a VS Code reload. Do not leave it for lab time.

Skills for Fabric is Microsoft's catalog of agent skills for Fabric and Power BI, at [github.com/microsoft/skills-for-fabric](https://github.com/microsoft/skills-for-fabric). It ships as two plugins from one marketplace named `fabric-collection`: `fabric-skills` for Fabric workloads, and `powerbi-authoring` for Power BI. This workshop uses `powerbi-authoring` in Lab 3 and again in Lab 4. It holds two skills, `semantic-model-authoring` and `powerbi-report-cli`, and it registers the local Power BI Modeling MCP server as `powerbi-modeling-mcp`. That server is the one you use in this lab. Lab 3 uses `semantic-model-authoring` and the server. Lab 4 uses `powerbi-report-cli`.

Microsoft's docs: [Install Skills for Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/skills-for-fabric-install), [Power BI Agentic overview](https://learn.microsoft.com/en-us/power-bi/developer/agentic/power-bi-agentic-overview), and [Agent plugins in VS Code](https://code.visualstudio.com/docs/copilot/customization/agent-plugins).

1. Update VS Code and the GitHub Copilot Chat extension, and sign in to GitHub Copilot.
2. Open **Settings**, search for `chat.plugins.enabled`, and make sure it is on.
3. Open the Command Palette (`Ctrl+Shift+P`) and run **Chat: Install Plugin from Source**.
4. Enter the repository URL: `https://github.com/microsoft/skills-for-fabric`
5. If VS Code asks you to trust the source, check that it is the `microsoft` organization, then confirm.
6. When VS Code lists the plugins in the repository, pick **powerbi-authoring** only.
7. Wait for the install to finish, then run **Developer: Reload Window**.

Another way to get to the same place: run **Chat: Open Customizations**, select **Plugins**, then the add (`+`) button next to **User**, and enter the same URL.

If you already use GitHub Copilot CLI, Microsoft documents this install, and VS Code picks up plugins that Copilot CLI installed:

```powershell
copilot plugin marketplace add microsoft/skills-for-fabric
copilot plugin install powerbi-authoring@fabric-collection
```

> **Note:**
> Do not install `fabric-skills` for this workshop. It registers its own server, also named `powerbi-modeling-mcp`, and that one points at the hosted endpoint. Two servers with the same name and the same tools make the agent pick the wrong one. The hosted one cannot see Desktop and has no transactions.

> **Note:**
> Use the plugin's server only. If you installed the Power BI Modeling MCP VS Code extension before the workshop, or added your own `npx` entry to an `mcp.json` file, turn that one off. Open the Extensions view (`Ctrl+Shift+X`), find the Power BI Modeling MCP extension (the Marketplace may list it as **Power BI Authoring MCP**), and select **Disable**. For an `mcp.json` entry, run **MCP: List Servers**, select it, and choose **Stop Server**, or delete the entry. When you are done, **MCP: List Servers** shows one Power BI server: `powerbi-modeling-mcp` from the plugin.

### Check that the skill and the server are loaded

Do these checks before section 2. They take about five minutes. An agent without the server cannot reach Desktop, and an agent without the skill guesses at modeling rules.

**Check 1: the plugin is installed and enabled**

1. Open the Command Palette (`Ctrl+Shift+P`) and run **Chat: Open Customizations**. You can also select **Open Customizations** in the Chat view title bar.
2. Select **Plugins**.
3. Find `powerbi-authoring` in the list. It must be there, and its switch must be on. A disabled plugin shows dimmed.
4. Select `powerbi-authoring` to open its details. Under **Skills** you see two skills: `semantic-model-authoring` and `powerbi-report-cli`.
5. Select `semantic-model-authoring`. Its instructions open. The heading is **Power BI Semantic Model Authoring**.

> **Note:**
> Agent plugins are not VS Code extensions. You will not find `powerbi-authoring` in the Extensions view. Look on the **Plugins** page of **Chat: Open Customizations**. If you installed with Copilot CLI, the plugin still shows on this page. VS Code picks it up from `~/.copilot/installed-plugins/`.

**Check 2: the skills show in chat**

1. Open the Chat view and start a new chat. The VS Code docs say to check in a fresh chat, because an older chat may not see a plugin you just installed.
2. In the chat input, pick **Copilot** as the session target and **Agent** in the agent picker. Older VS Code builds call this Agent mode.
3. Type `/` in the chat input. The list shows skills and prompts. Find `semantic-model-authoring` and `powerbi-report-cli`. Do not pick one yet. Press `Esc`.
4. For a second view, run **Chat: Configure Skills** from the Command Palette, or go to **Chat: Open Customizations** and select **Skills**. Both skills are listed there.

**Check 3: the MCP server is running**

The plugin starts the server with `npx -y @microsoft/powerbi-modeling-mcp@latest --start`. That is the npm package from the [Power BI Modeling MCP repo](https://github.com/microsoft/powerbi-modeling-mcp), so it needs Node.js and `npx`.

1. Run **MCP: List Servers** from the Command Palette. You can also use **Chat: Open Customizations** and select **MCP Servers**.
2. Find `powerbi-modeling-mcp`. It is the only Power BI server in the list. If it says stopped, select it and choose **Start Server**. Accept the trust prompt if VS Code shows one.
3. Select the server again and choose **Show Output**. The log should show the server starting with no errors.
4. Check that its tools are on for your chat. In a Copilot session, run **Chat: Open Customizations** and select **Tools**. In a Local session, select **Configure Tools** in the chat input. The `powerbi-modeling-mcp` tool group is there and checked.

> **Note:**
> A server that says running is not proof by itself. The tools must also be checked for your session. Check 4 is the real test.

**Check 4: ask the agent**

The checks above prove the plugin is installed. This one proves the agent can read the skill and see the tools. In the new chat from Check 2, send this prompt:

```text
/semantic-model-authoring
Before we do any work: which Skills for Fabric skills do you have loaded in this session?
Read the semantic-model-authoring SKILL.md and tell me:
- which plugin it came from
- which tool it says to use first when powerbi-modeling-mcp is registered
- what it says about reading TMDL files while MCP is connected
- which workflow it uses to add measures to an existing model, and which reference file that workflow always loads
Then list the powerbi-modeling-mcp tools you can call in this chat, by name.
Do not connect to any model. Do not call any MCP tool. Do not change, create, or delete any file.
```

**Why this prompt works**

Starting with `/semantic-model-authoring` invokes the skill by name, which is the check the VS Code skills docs recommend. The bullets ask for facts that only live inside the skill file. An agent that is guessing cannot get them right. The tool list proves the server's tools reached this chat, without connecting to anything. The last line keeps this a read, so nothing touches Desktop before section 2.

A good answer looks like this:

- It names `semantic-model-authoring` and `powerbi-report-cli`, from the `powerbi-authoring` plugin.
- It says to use `powerbi-modeling-mcp` first. The skill calls this Tier 1, for reads and writes.
- It says not to read or edit the `.tmdl` files while MCP is connected. The live model is the source of truth, and the files on disk can be out of date.
- It picks the **Modify an Existing Model** workflow, and says it always loads `modeling-guidelines.md`.
- The tool list includes `connection_operations`, `transaction_operations`, `table_operations`, `column_operations`, `measure_operations`, `relationship_operations`, `model_operations`, and `dax_query_operations`.

If the answer is vague or wrong, the agent guessed. Expand the tool activity in the chat to see what it read, then start a new chat and send the prompt again. If the skill answers are right but no Power BI tools are listed, the server is the problem. Go back to Check 3.

**If a check fails**

- **`powerbi-authoring` is not on the Plugins page.** Open **Settings**, search for `chat.plugins.enabled`, and make sure it is on. Then install again with **Chat: Install Plugin from Source**.
- **The plugin is there but the skills are not in the `/` list.** Check the plugin's switch is on. Run **Developer: Reload Window**, then start a new chat. Skills from a disabled plugin do not show anywhere.
- **The `/` list has no skills at all.** Check the chat is set to **Copilot** and **Agent**. Start a new chat after you switch.
- **Two Power BI servers show in MCP: List Servers.** The Power BI Modeling MCP extension, an old `mcp.json` entry, or `fabric-skills` added a second one. Disable the extension, stop or delete the `mcp.json` entry, or turn off `fabric-skills` on the **Plugins** page. Keep `powerbi-modeling-mcp` from `powerbi-authoring`. Then run Check 3 again.
- **`powerbi-modeling-mcp` will not start.** Select **Show Output** and read the error. A `command not found` or `ENOENT` error means VS Code cannot find `npx`. Check `node --version` in a new terminal, then reload the window.
- **The server runs but every tool call is refused.** The EULA is not accepted yet. See the EULA Note below.
- **You installed with Copilot CLI and VS Code does not show the plugin.** In a terminal, run `copilot plugin list`. `powerbi-authoring` should be listed and enabled. If it says disabled, run `copilot plugin enable powerbi-authoring`. Inside a Copilot CLI session, `/skills` lists the loaded skills. Then reload the VS Code window.
- **Your organization blocks plugins with a policy.** Ask the instructor. The fallback has two parts. Copy the folder `plugins/powerbi-authoring/skills/semantic-model-authoring` from the repository into `.github/skills/semantic-model-authoring` at the root of this repo. Then run **MCP: Open Workspace Folder MCP Configuration** and add the server yourself with the config below. Start a new chat and run Check 2 to Check 4 again.

```json
{
  "servers": {
    "powerbi-modeling-mcp": {
      "type": "stdio",
      "command": "npx",
      "args": [
        "-y",
        "@microsoft/powerbi-modeling-mcp@latest",
        "--start"
      ]
    }
  }
}
```

> **Note:**
> Agent plugins and the menus around them change between VS Code releases. The command names above match the VS Code docs as of December 2026 (release 0.3.23 of Skills for Fabric). If you cannot find **Chat: Install Plugin from Source**, use **Chat: Open Customizations** and look for **Plugins** or **Browse**.

> **Note:**
> The plugin starts the npm package, so the EULA step applies to everyone. The server blocks other tools until the EULA is accepted. Read [the EULA](https://go.microsoft.com/fwlink/?LinkId=2381247) yourself. If you agree, tell the agent it may call `accept_eula` for that URL. Do not skip the page. The server saves the answer on your machine, so you do this once.

Tools this lab relies on, by the names in the [Power BI Modeling MCP repo](https://github.com/microsoft/powerbi-modeling-mcp): `connection_operations`, `transaction_operations`, `table_operations`, `column_operations`, `measure_operations`, `relationship_operations`, `model_operations`, and `dax_query_operations`. The stretch goal for a calculation group uses `calculation_group_operations`. Ask the agent to list tools if a name in the chat does not match. Do not guess a tool name from an old blog.

If VS Code asks you to approve a tool call, allow the Power BI modeling tools for this session. Do not paste a token, password, or key into the chat.

<!-- Screenshot: MCP: List Servers, powerbi-modeling-mcp started -->

<!-- Screenshot: Copilot agent mode, modeling tools selected -->

## 2. Open the PBIP and point DataFolder

The Power Query parameter `DataFolder` is `C:\repos\data-conference\lab3\data`. Refresh works with no edit when the clone is at `C:\repos\data-conference`. Any other folder needs the parameter updated. The value is in `lab3/model/Contoso 1M.SemanticModel/definition/expressions.tmdl`.

1. Open `lab3/model/Contoso 1M.pbip` in Power BI Desktop. Leave it open. The file name the agent will look for is `Contoso 1M`.
2. Select **Transform data**.
3. Select **Edit parameters**.
4. Set `DataFolder` to the full path of your `lab3/data` folder, with no file name on the end. Example: `C:\repos\data-conference\lab3\data`.
5. Select **OK**, then **Close & Apply**.
6. If Desktop does not refresh on its own, select **Refresh**. The first refresh reads about 59 MB of CSV. Wait until it finishes.
7. Open **Model** view. Show hidden tables. You want the eight data tables, and you want the hidden `LocalDateTable_*` tables. There is no measure table yet.

<!-- Screenshot: Edit parameters, DataFolder set to the local lab3/data path -->

<!-- Screenshot: Model view with hidden tables on, LocalDateTable tables visible -->

The folder query removes quote characters from `DataFolder` before it opens the folder. A quote wrapped around the whole path is removed. The path still has to be the folder that contains `sales.csv`.

If `date[YearMonth]` or `date[YearMonthShort]` show errors after refresh, leave them. Those two columns are cast to date in the query, and the CSV holds text such as `January 2016`. The sales dates still load. Fixing that cast is a stretch, not a blocker.

> **Note:**
> Commit now, before any MCP edit. From the repo root, check `git status`. After the lab, `git diff` should show TMDL under `lab3/model/Contoso 1M.SemanticModel/`. `.pbi/cache.abf` should not show up. It is gitignored.

## 3. Connect the model

Desktop stays open on `Contoso 1M`. In VS Code, start a new Copilot chat in Agent mode, with the modeling tools selected. Put the two windows side by side.

Paste this prompt.

```text
Connect to the 'Contoso 1M' Power BI Desktop local instance.
Use the Power BI Modeling MCP tools only.
Do not edit TMDL or PBIP files.

Read only. Do not create, update, or delete anything.

List every table you can see, and say which tables are hidden.
Call out the eight data tables by the names on the model.
Two of those names contain a space: currency exchange, and order rows.

If you cannot see a Power BI Desktop instance named Contoso 1M, stop and say so.
Do not connect to a different model, and do not fall back to editing files.
```

**Why this prompt works**

The first lines name `Contoso 1M`, Desktop, and MCP tools, which is the connection the server expects for a live model. "Do not edit TMDL or PBIP files" stops the agent from rewriting the project on disk when a tool call would do the job. Read only keeps this turn as a connection check. Naming `currency exchange` and `order rows` with the space tells you the agent is on this model, because a guessed import often drops the space. The last lines stop a fallback to some other file.

<!-- Screenshot: agent connected to Contoso 1M, eight data tables named with the spaces -->

If the reply edits a `.tmdl` file, or it says it opened the folder instead of Desktop, send the same prompt again and keep the line about not using TMDL files.

Check the reply before section 4. You want eight data tables, hidden `LocalDateTable` tables, and zero measures.

## 4. Read first

Send these one at a time. Neither turn changes the model.

Largest tables:

```text
What are the largest tables in the Contoso 1M model?
Use MCP tools only. Do not change the model.

For the largest tables, give the row count and what one row means.
Then give the row count for orders, customer, product, store, date, and currency exchange.

sales and order rows should be the largest, and they should match each other.
orders should be smaller than sales, because one order has many lines.
If your counts disagree, stop and tell me what you queried.
```

**Why this prompt works**

It is a short inspection, which is the right second call after connect. Asking for row count and grain separates a line table from an order table. The expected pair, `sales` and `order rows`, is a check you can do from `lab3/data/` (223,974 rows each, and 93,470 orders). "Stop if the counts disagree" keeps a wrong connection from moving into edits.

Then the plan:

```text
Read the Contoso 1M model you just connected to. Do not change it.
Use MCP tools only. Do not edit TMDL files.

Summarize it in a few lines: the data tables, the grain of sales, and how a sales row reaches customer, product, store, and date.

Then list issues that are actually in the model. Look for these, and skip any that are not there:
- no measures
- no descriptions and no display folders
- key columns still visible
- sales[OrderKey] summarized as Count, and line numbers summarized as Sum
- date columns with a hidden LocalDateTable
- date[YearMonth] and date[YearMonthShort] typed as dates
- sales[DeliveryDate] related to date[Date] but inactive
- currency exchange related only through its Date column

Finish with a short plan, in order, of what you would change. Do not apply the plan.
```

**Why this prompt works**

It stays on the connected model and forbids a file edit, so this turn is still a read. The summary has to name the grain and the path to `date`, which is `sales[OrderDate]` active and `sales[DeliveryDate]` inactive. The issue list matches this PBIP, and "skip any that are not there" stops a made-up finding. `YearMonth` is called out as a type problem, not as a real calendar column. The plan comes last, with an explicit stop, so you can disagree before a transaction starts.

You want the plan to look like section 5: measures, then descriptions, then keys and the date table. If the agent wants to rebuild the model or delete the eight data tables, tell it to keep them and follow section 5.

## 5. Shape with MCP

Send these one at a time. Wait for each turn to finish. Read the proposed change. Say whether to commit the transaction. Then let Desktop save, and glance at `git diff` before the next prompt.

Each shaping prompt asks for a transaction. The local server tool is `transaction_operations` (begin, commit, rollback). The hosted server has no transactions. If the agent says it cannot start one, you are on the hosted server. Switch to the local server and reconnect to Desktop.

If a tool approval card appears, approve the modeling tools. Watch the tool name in the card. A write that does not go through those tools is a file edit, and that is the wrong path for this section.

### Measures

```text
Add measures to the Contoso 1M model. Change nothing else.
Use MCP tools only. Do not edit TMDL files.

Create a table named Sales Measures that holds only these measures.
If the tool requires a dummy column on that table, hide the dummy column.

Use a transaction. Show the DAX first, apply it, and stop before commit so I can review.
Commit only after I say the review looks right.

Create these measures on Sales Measures. Use these expressions, display folders, and format strings.
Do not rename columns. The sales table is named sales. The columns have no spaces.
- Sales Amount, folder Sales, format #,0.00
  SUMX ( sales, sales[Quantity] * sales[NetPrice] * sales[ExchangeRate] )
- Total Cost, folder Sales, format #,0.00
  SUMX ( sales, sales[Quantity] * sales[UnitCost] * sales[ExchangeRate] )
- Margin, folder Sales, format #,0.00
  [Sales Amount] - [Total Cost]
- Margin %, folder Sales, format 0.00%
  DIVIDE ( [Margin], [Sales Amount] )
- Orders, folder Sales, format #,0
  DISTINCTCOUNT ( sales[OrderKey] )
- Customers, folder Sales, format #,0
  DISTINCTCOUNT ( sales[CustomerKey] )
- Sales YoY, folder Time, format #,0.00
  Sales Amount minus Sales Amount in the same period last year, using SAMEPERIODLASTYEAR on 'date'[Date]

If Sales YoY is rejected because date is not marked as a date table, leave Sales YoY out of this turn and say so.
Do not mark the date table yet.

Do not hide keys, do not add descriptions, and do not delete LocalDateTable tables.
```

**Why this prompt works**

The outcome is one new table and seven measures, so this turn stays small. MCP only, plus the transaction, means you see the DAX before it stays, and the agent does not hand-edit TMDL. The expressions use `Quantity`, `NetPrice`, `UnitCost`, and `ExchangeRate` on `sales`, which are the columns in this model, and `SUMX` because price and rate live on the line. `DISTINCTCOUNT` of `sales[OrderKey]` counts orders. A row count would return 223,974. The Sales YoY sentence allows that one measure to wait until `date` is marked. The last sentence keeps keys, descriptions, and the auto date tables for later turns.

Review the DAX, then tell the agent to commit. In Desktop, check that Sales Amount, Total Cost, Margin, Margin %, Orders, and Customers exist. Sales YoY may be missing until the date table is marked. That is expected.

### Descriptions

```text
Add descriptions to the Contoso 1M model. Do not change DAX, relationships, or which columns are hidden.
Use MCP tools only. Do not edit TMDL files.

Use a transaction. Draft the descriptions, apply them, and stop before commit so I can review.

Business context, and only this context:
- Contoso sells products across brands such as Contoso, Adventure Works, Fabrikam, Litware, and Proseware.
- Categories include Home Appliances, Computers, Cameras and camcorders, Cell phones, TV and Video, Games and Toys, Audio, and Music, Movies and Audio Books.
- Stores are physical stores. There are 74 in this file.
- A sales row is one order line. Quantity, NetPrice, UnitCost, and ExchangeRate are on that row.
- Currencies on sales include USD, EUR, CAD, GBP, and AUD.

Write one sentence each for the eight data tables: sales, order rows, orders, customer, product, store, date, and currency exchange.
Use those table names, including the spaces in order rows and currency exchange.
Write one sentence each for every measure on Sales Measures.
Also describe these columns, and no other columns in this turn:
sales[Quantity], sales[NetPrice], sales[UnitCost], sales[ExchangeRate], sales[OrderDate],
customer[CustomerKey], product[ProductKey], store[StoreKey], and 'date'[Date].

Do not invent a category, a channel, or a column. Do not paste customer names or addresses into a description.
```

**Why this prompt works**

It limits the edit to descriptions, which is the step after the measures exist so the measure text can explain the DAX. The business context is a closed list from this dataset, so the agent does not invent a clothing catalog or an online channel. Naming `order rows` and `currency exchange` with the space keeps the descriptions on the real tables. The column list is the fields the measures and the date relationship use. The transaction stops before commit, and the last sentence blocks row-level data in metadata.

Commit after you read the `sales` description and one measure description and they match the context above.

### Hide keys and mark the date table

```text
Update keys and the date table on Contoso 1M.
Do not change measure DAX that already exists, other than adding Sales YoY if it is still missing.
Use MCP tools only. Do not edit TMDL files.

Use a transaction. List every column you will hide or re-summarize, apply the changes, and stop before commit so I can review.

Hide every column whose name ends with Key, on every data table.
Also hide LineNumber on sales and on order rows.
Hide product[ProductCode] and store[StoreCode].
Set Summarize by to None on every column you hide.
On date, set Summarize by to None for DateKey, Year, YearQuarterNumber, YearMonthNumber, MonthNumber, DayofWeekNumber, WorkingDay, and WorkingDayNumber.
Leave Quantity, UnitPrice, NetPrice, UnitCost, and ExchangeRate as they are.

Some key columns are already Summarize by None. Leave those at None, and still hide them.
sales[OrderKey] is Count today. order rows[LineNumber] and sales[LineNumber] are Sum today. Those must become None.

Mark date as a date table, using the column date[Date].

If Sales YoY does not exist yet, create it on Sales Measures, folder Time, format #,0.00.
Define it as Sales Amount minus Sales Amount for the same period last year, with SAMEPERIODLASTYEAR on 'date'[Date].

Do not delete any LocalDateTable in this turn. Do not delete DateTableTemplate. Do not delete the date table.
```

**Why this prompt works**

Hiding `*Key`, `LineNumber`, `ProductCode`, and `StoreCode` is a rule tied to columns that are in this model. The prompt names the summarization that is wrong today, Count on `sales[OrderKey]` and Sum on the line numbers, so the agent does not report "already None" and skip the hide. Columns that are already None stay None and still get hidden, because visible keys are the other half of the issue. Marking `date` on `date[Date]` is what Sales YoY was waiting for. Local date tables and `DateTableTemplate` stay for the next step, so a delete does not land in the same transaction.

Commit, then in Model view confirm a key is hidden and `date` is marked as a date table.

<!-- Screenshot: Model view, Sales Measures with folders Sales and Time, a key column hidden -->

### Optional: auto date tables

Do this only if the measures are in and you still have time. Auto date/time is a Desktop option. The agent can see the 10 hidden tables. It cannot click the checkbox for you.

In Desktop: **File > Options and settings > Options > Current File > Data Load > Time intelligence**. Clear **Auto date/time**. That stops new local date tables. It does not delete the 10 that are already in the model. The global Time intelligence checkbox is a separate setting for new files.

Then send:

```text
On Contoso 1M, list every hidden table whose name starts with LocalDateTable.
Use MCP tools only. Do not change measures, and do not delete the date table.

For each table, name the column it is related to.
There should be 10. They hang off customer StartDT, EndDT, and Birthday; date Date, YearMonth, and YearMonthShort; orders OrderDate and DeliveryDate; store OpenDate and CloseDate.
If your list disagrees, stop and show me the list you see.

Do not delete anything until I reply yes.
After I reply yes, use a transaction.
Delete only those LocalDateTable tables, the relationships that point at them, and the column variations that use them.
Stop before commit so I can review.
Leave date, sales, Sales Measures, and DateTableTemplate in place.
```

**Why this prompt works**

The first job is a list of 10, checked against the columns that actually have auto date tables in this PBIP. `sales[OrderDate]` is not in that list, because that column relates to `date` instead. The delete waits for a yes, and it includes the variations, because a column that still points at a deleted local date table will fail to open. `DateTableTemplate` stays so this turn does not remove the template blind. The date table you just marked is named `date`, so the name rule protects it.

<!-- Screenshot: Model view, Show hidden on, one LocalDateTable selected -->

## 6. Verify in Desktop

Save the model in Desktop if it is still asking you to. Then check the result on the report page, not only in the chat.

1. Select **Page 1**.
2. Add a matrix. Put `date[Year]` on rows. If Year is hidden after section 5, use the field list to show it, or put `date[Date]` on rows and drill to year. The year values on `date` run from 2016 through 2026.
3. Add Sales Amount, Margin %, and Orders. You want years 2016 through 2025 to have sales. 2026 can be empty because sales stop on 2025-12-31.
4. Orders for all years should be 93,470 if nothing is filtered. Sales rows are 223,974. If Orders shows 223,974, the measure counted lines instead of `OrderKey`.
5. Add `product[CategoryName]` on columns. You should see categories such as Home Appliances, Computers, and Audio.
6. In Model view, turn on **Show hidden**. Key columns you hid are hidden. `date` is marked as a date table.
7. In a terminal at the repo root, run `git diff --stat`. You want TMDL edits under `lab3/model/Contoso 1M.SemanticModel/`. You do not want `.pbi/cache.abf` in the diff.

<!-- Screenshot: matrix by year with Sales Amount, Margin %, and Orders -->

<!-- Screenshot: git diff stat of the SemanticModel TMDL -->

If the matrix is blank, refresh after the `DataFolder` change, then check that `sales[OrderDate]` is still related to `date[Date]` and that the relationship is active.

## 7. Save your prompts into skills.md

The day is about skills you can run again. A skill is a narrow set of instructions the agent can reuse, with a name, a description of when to use it, the steps, and a few do and don't lines. The prompts in this lab are the start of that file.

```text
Draft a skills.md from this chat. Do not change the Contoso model.

Write one skill named shape-model-with-mcp.
The description should say when to use it: a local Power BI Desktop model, the Power BI Modeling MCP server, and a read before any edit.

Include:
- a short do and don't list (use MCP tools, use a transaction, wait before commit, do not edit TMDL by hand, do not invent columns)
- the prompts we actually sent, in order: connect, largest tables, read and plan, measures, descriptions, hide keys and mark the date table
- one line under each prompt on why it is shaped that way

Save the file as lab3/skills.md. If you cannot write files, paste the markdown in the chat.
Do not stage or commit it.
```

**Why this prompt works**

It asks for one skill with a name and a description, which is the shape you can reuse after the workshop, and it limits the body to the prompts from this chat. The do and don't lines are the rules that kept the agent on MCP. One line under each prompt records why the prompt is narrow. Leaving the file uncommitted keeps your git diff about the model only.

Lab 4 turns this idea into a real skill file, `SKILL.md` with frontmatter in `.github/skills/`, that VS Code loads on its own. Lab 5 does the same for an app codebase.

<!-- Screenshot: skills.md open in VS Code, skill name and the prompt list -->

## 8. Done when

You are done when every line below is true. Stretch goals are not required.

- [ ] `Contoso 1M.pbip` opened in Desktop and refreshed from your `lab3/data` folder.
- [ ] The agent connected to that Desktop model with MCP tools, and it did not edit TMDL by hand for the connection.
- [ ] The largest tables came back as `sales` and `order rows`, with matching row counts.
- [ ] A plan was written, and you read it, before the first edit.
- [ ] `Sales Measures` has Sales Amount, Total Cost, Margin, Margin %, Orders, and Customers, with the DAX from section 5.
- [ ] Sales YoY uses `date`, and `date` is marked as a date table.
- [ ] The eight data tables and the measures have descriptions, and the table names with spaces are correct.
- [ ] Columns whose names end with Key are hidden, and `sales[OrderKey]` no longer summarizes as Count.
- [ ] A matrix by year shows Sales Amount, and Orders totals 93,470 with no filter.
- [ ] `git diff` shows the TMDL change, and `cache.abf` is not in the diff.
- [ ] A `skills.md` draft exists in the chat or on disk.

## Stretch goals

Do these only after section 8 is true. Each one is a new prompt. Keep the seven measures working.

### Calculation group for time intelligence

```text
Add a calculation group named Time Intelligence to Contoso 1M.
Do not delete the base measures on Sales Measures.
Use MCP tools only. Do not edit TMDL files.

Use a transaction. Show the items, apply them, and stop before commit so I can review.

The date table is date, marked on date[Date]. If it is not marked, stop and say so.

Items, in this order:
- Current: SELECTEDMEASURE ()
- YTD: CALCULATE ( SELECTEDMEASURE (), DATESYTD ( 'date'[Date] ) )
- Prior Year: CALCULATE ( SELECTEDMEASURE (), SAMEPERIODLASTYEAR ( 'date'[Date] ) )
- YoY: SELECTEDMEASURE () minus that same measure for the prior year

Do not add a fifth item. Do not change Sales Amount.
```

**Why this prompt works**

It adds one calculation group and names the four items, so the agent does not invent a full time-intelligence suite. `SELECTEDMEASURE` keeps the group attached to the measures you already checked. `DATESYTD` and `SAMEPERIODLASTYEAR` both need the marked `date` table, and the prompt stops if that mark is missing. The transaction line is the same review gate as the earlier edits. "Do not change Sales Amount" protects the number you already verified in the matrix.

Put the calculation group on the matrix columns and confirm Current still matches Sales Amount for a year.

### Modeling guidelines review

```text
Review Contoso 1M against these guidelines. Do not change the model.
Use MCP tools only.

Guidelines:
- Every data table and every measure has a description.
- Key columns are hidden, and their summarization is None. sales[OrderKey] must not be Count. Line numbers must not be Sum.
- date is marked as a date table on date[Date].
- sales[OrderDate] is the active relationship to date[Date]. sales[DeliveryDate] may stay inactive.
- Measures live on Sales Measures, not on sales.
- Hidden LocalDateTable tables are either still listed on purpose, or they are gone. Do not pretend they were never there.
- date[YearMonth] and date[YearMonthShort] are text in the CSV (values such as January 2016). If they are still typed as date, say so.

Report each miss with the table, column, or measure name.
Where a finding matches a common Best Practice Analyzer theme, name that theme in plain language (descriptions, hidden keys, summarization, date table).
Do not invent a rule id. If you are not sure of the official name, write what you observed.

Then write a short markdown note, in the chat, with the data tables, the active relationships between them, and each measure with its DAX.
Metadata only. Do not paste rows from customer or sales.
Do not apply fixes.
```

**Why this prompt works**

The review is read-only, so a stretch turn cannot undo the lab. The guidelines are the rules from this lab, written as checks with object names, which is what a rules file would have given the agent. Best Practice Analyzer is named as a theme, and the prompt forbids a made-up rule number. The markdown note at the end is a model summary you can keep, built from the objects you just reviewed, without customer rows. Fixes stay unapplied until you ask.

### Fix the YearMonth types

Do this only if refresh showed errors on `date[YearMonth]` or `date[YearMonthShort]`, and only after the matrix works.

```text
On the date table in Contoso 1M, set YearMonth and YearMonthShort back to text.
Use MCP tools only. Do not edit the Power Query by hand in a file.

The CSV values look like January 2016 and Jan 2016. They were cast to date. That cast is wrong.
Remove the local date table and the variation hanging off each of those two columns, if they are still there.
Do not change date[Date], and do not change any measure.

Use a transaction. Show the columns you will retype, apply the change, and stop before commit.
```

**Why this prompt works**

It names the two columns and the values in the file, so the agent does not retype `date[Date]`. The cast to date is the defect, and the local date tables on those columns exist only because of that cast. Measures stay put. The transaction waits so you can refresh `date` after commit and see text again.

## If something fails

- **`powerbi-modeling-mcp` is not in the tool list.** You are in Ask mode rather than Agent mode, the `powerbi-authoring` plugin is disabled, the server is not started, or **MCP servers in Copilot** is off on GitHub.com. Enterprise accounts need an admin to enable that policy. Command Palette: **MCP: List Servers**, select `powerbi-modeling-mcp`, **Restart Server**, then **Show Output**. Then run the checks in section 1 again.
- **Two Power BI servers are in MCP: List Servers.** The Power BI Modeling MCP extension, an old `mcp.json` entry, or the `fabric-skills` plugin added a second one. Keep `powerbi-modeling-mcp` from `powerbi-authoring` and turn the other one off. See **If a check fails** in section 1.
- **Every tool call is refused.** The server is waiting for the EULA. See the EULA Note in section 1.
- **The agent cannot see the Desktop model.** `Contoso 1M.pbip` must be open in Desktop, and the file name must match. Save the file, then send the section 3 prompt again. The local server finds the Desktop Analysis Services instance by that file name. There is no fixed port to type. If it still fails, restart the MCP server, then restart Desktop.
- **The agent edited a `.tmdl` file instead of calling MCP.** Tell it to revert that file edit and use the modeling tools. Send the section 3 prompt again, including the line that forbids TMDL edits.
- **The agent connected to a Fabric model and every edit fails.** That is Build without Write, or XMLA is Read only on the capacity. This lab uses the local PBIP. Tell the agent to disconnect from the service model and connect to `Contoso 1M` in Desktop.
- **The agent says it has no transaction support.** The hosted server is selected. That happens if `fabric-skills` is installed, because its `powerbi-modeling-mcp` points at the hosted endpoint. Disable it for this chat and use the local server from `powerbi-authoring`. Hosted also cannot see Desktop.
- **Refresh cannot find the CSV.** `DataFolder` must be the folder that contains `sales.csv`, not the file itself, and not the `lab3/model` folder. Quote characters around the whole path are stripped by the query. A wrong folder name is not. Placeholders from OneDrive that are online-only will fail the file read. Download the folder, then refresh.
- **`date[YearMonth]` shows errors.** The query types that column as date. The CSV value is text such as `January 2016`. Leave it until the stretch prompt, or keep going. Sales still loads.
- **The agent invented columns such as `Net Price` or a table named `orderrows`.** The table is `order rows`, with a space. The columns are `NetPrice`, `UnitPrice`, `UnitCost`, and `ExchangeRate`. Send: `Use the table names and column names on the model. order rows and currency exchange contain a space. sales[NetPrice] has no space.`
- **Orders in the matrix is 223,974.** The measure counted rows, not orders. `OrderKey` on `sales` is not unique. It should be `DISTINCTCOUNT ( sales[OrderKey] )`, and the total with no filter is 93,470.
- **Sales YoY is blank or errors.** `date` has to be marked as a date table on `date[Date]`, and `sales[OrderDate]` has to be the active relationship to `date[Date]`. Do not point this measure at a `LocalDateTable`.
- **`git diff` shows `cache.abf`.** That file is a local refresh cache. `lab3/model/.gitignore` lists `.pbi/cache.abf`. Do not add it. If it is already staged, unstage it and leave it out of the commit.
- **You want the model back.** Close Desktop. From the repo root, restore `lab3/model` with git, then reopen the PBIP.

## Next lab

[Lab 4: PBIP build reports](../lab4/README.md) builds report pages on this same `Contoso 1M` project and the `Sales Measures` you just added. It reuses the `powerbi-authoring` plugin from section 1, this time with its `powerbi-report-cli` skill. Leave the plugin installed.

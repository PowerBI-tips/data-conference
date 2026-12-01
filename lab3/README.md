# Lab 3: MCP servers to shape the model

Your agent shapes the Contoso semantic model through MCP.

This lab is the hands-on part of Block 4 (13:00 to 14:00) on Wednesday 2 December 2026. Lab time is 13:30 to 14:00 (30 minutes). You connect an agent to the Contoso model, read it before you change it, and leave with measures, descriptions, and a git diff you can undo.

Suggested pace:

- Minutes 0 to 6: sections 1 and 2. The PBIP is open, `DataFolder` points at your `lab3/data` folder, and the refresh has finished. No prompt yet.
- Minutes 6 to 12: sections 3 and 4. The agent is connected and has listed the model. The plan is not applied.
- Minutes 12 to 24: section 5. Measures, then descriptions, then keys and the date table.
- Minutes 24 to 30: sections 6 and 7. A matrix in Desktop, a look at the git diff, and a `skills.md` draft.
- If you are behind at minute 20: finish the measures and the matrix in section 6. Skip key cleanup, auto date/time, and the stretch goals.

## Goal

Lab 3: MCP servers to shape the model.

Task: You and your agent shape the Contoso semantic model through MCP.

Flow: Connect the model -> Shape with MCP -> Verify in Desktop.

**Goal:** Connect the agent to a model and improve it through MCP.

The model is `lab3/model/Contoso 1M.pbip`. The rows live in `lab3/data/`. There are no measures yet. That is the work.

When the lab is done, an attendee can:

- See eight data tables, plus a `Sales Measures` table the agent added.
- Use Sales Amount, Total Cost, Margin, Margin %, Orders, Customers, and Sales YoY.
- Read a description on each data table and on each new measure.
- Hide key columns and stop those keys from summing.
- Mark `date` as the date table.
- Show the change in a matrix, and show it again as a git diff.

> **Note:**
> Commit the repo before the first change. Git is the undo. A transaction in the MCP server lets you review a change before it stays, and `git diff` shows the TMDL after Desktop saves.

> **Note:**
> Use the local Power BI Modeling MCP server for this lab. It can see Power BI Desktop and a PBIP folder. The hosted server cannot. Register one of them in the chat, not both. Two servers with the same tools make the agent pick the wrong one.

## Files in this folder

| File | What it is |
| --- | --- |
| `lab3/model/Contoso 1M.pbip` | Power BI project. Open this file. |
| `lab3/model/Contoso 1M.SemanticModel/` | TMDL for the model. This is what git will diff. |
| `lab3/model/Contoso 1M.Report/` | A blank report page named Contoso, bound to that model. |
| `lab3/model/.gitignore` | Ignores `.pbi/localSettings.json` and `.pbi/cache.abf`. The cache is created on refresh and is not in git. |
| `lab3/data/*.csv` | Eight CSV files, 58,903,766 bytes together. SQLBI Contoso Data Generator V2, 100k scale. |

Leave these files as they are until section 5. If you want to experiment, commit first, or copy the folder somewhere else.

The CSV set is the ready-to-use `csv-100k` files from [sql-bi/Contoso-Data-Generator-V2-Data](https://github.com/sql-bi/Contoso-Data-Generator-V2-Data). Names and row counts:

| File | Rows | Grain |
| --- | --- | --- |
| `sales.csv` | 223,974 | One row per order line. `OrderKey` repeats. |
| `orderrows.csv` | 223,974 | One row per order line. Same grain as sales, without customer, store, dates, currency, or exchange rate. |
| `orders.csv` | 93,470 | One row per order. `OrderKey` is unique. |
| `customer.csv` | 104,990 | One row per customer. `CustomerKey` is unique. |
| `product.csv` | 2,517 | One row per product. `ProductKey` is unique. `ProductCode` keeps its leading zeros. |
| `store.csv` | 74 | One row per store. `StoreKey` is unique. |
| `date.csv` | 4,018 | One row per day, from 2016-01-01 through 2026-12-31. |
| `currencyexchange.csv` | 100,450 | One row per date and currency pair. |

`date` covers every `OrderDate` on `sales` and `orders` (2016-05-18 through 2025-12-31).

> **Note:**
> The generator calls this the 100k set because it is about 100,000 orders. This file has 93,470 orders. Use the counts in the table when you check the agent. Do not expect 100,000.

## What is already in the model

Checked from the TMDL and the CSV headers in this repo:

- Eight tables, named like the files: `sales`, `orderrows`, `orders`, `customer`, `product`, `store`, `date`, `currencyexchange`. Lowercase, no spaces.
- No measures, no descriptions, no display folders.
- Key columns are visible. Integer and decimal columns are set to Sum, including keys. `ProductCode` and `ZipCode` stay text so leading zeros survive.
- Relationships, all active, many side to one side:
  - `sales[CustomerKey]` to `customer[CustomerKey]`
  - `sales[ProductKey]` to `product[ProductKey]`
  - `sales[StoreKey]` to `store[StoreKey]`
  - `sales[OrderDate]` to `date[Date]`
  - `orders[CustomerKey]` to `customer[CustomerKey]`
  - `orders[StoreKey]` to `store[StoreKey]`
  - `orders[OrderDate]` to `date[Date]`
  - `orderrows[OrderKey]` to `orders[OrderKey]`
  - `orderrows[ProductKey]` to `product[ProductKey]`
- `sales` is not related to `orders`. Both facts share customer, product or order rows, store, and date. A relationship from `sales` to `orders` would make two paths.
- `currencyexchange` has no relationship. Sales Amount uses `sales[ExchangeRate]`, which is already on the sales row.
- `sales[DeliveryDate]`, `orders[DeliveryDate]`, `customer[Birthday]`, `customer[StartDT]`, `customer[EndDT]`, `store[OpenDate]`, `store[CloseDate]`, and `currencyexchange[Date]` are dates and are not tied to the `date` table.
- `date[YearMonth]` is text, such as `January 2016`. It is not a date.
- Auto date/time is on for this file (`__PBI_TimeIntelligenceEnabled`). The TMDL in git does not contain `LocalDateTable` tables yet. Desktop can add one hidden local date table per date column when you refresh. That is 11 date columns: `currencyexchange[Date]`, `customer[StartDT]`, `customer[EndDT]`, `customer[Birthday]`, `date[Date]`, `orders[OrderDate]`, `orders[DeliveryDate]`, `sales[OrderDate]`, `sales[DeliveryDate]`, `store[OpenDate]`, `store[CloseDate]`.

## 1. Before you start

Work through this list before you open the model. Fix a gap now. It is much slower to discover it after the first prompt.

- [ ] Windows. The local Power BI Modeling MCP server does not run on macOS. On a Mac, use the hosted server for a Fabric model, or pair with a Windows machine for this lab. This lab uses Desktop, so Windows is the path.
- [ ] Power BI Desktop, current build. You need it to open a PBIP and refresh.
- [ ] PBIP open works. If **File > Options and settings > Options > Preview features** still lists Power BI projects (PBIP), turn that on and restart Desktop. If the checkbox is gone, open the `.pbip` directly.
- [ ] VS Code, with the GitHub Copilot Chat extension. Set chat to **Agent** mode.
- [ ] GitHub Copilot Pro or Pro+. A Microsoft 365 Copilot license does not take the place of GitHub Copilot.
- [ ] The Power BI Modeling MCP server is installed. The supported installs are the [VS Code extension](https://aka.ms/powerbi-modeling-mcp-vscode) or the npm package `@microsoft/powerbi-modeling-mcp`. Section 1 has the npx config if you are not using the extension.
- [ ] In Copilot chat, `powerbi-modeling-mcp` is listed and selected.
- [ ] On GitHub.com, **MCP servers in Copilot** is on. Business and enterprise accounts often have this off until an admin enables it. If the server is installed and still missing from the tool list, this policy is the first thing to check.
- [ ] Git is installed. You can commit in this repo. Commit before section 5 so you can diff and revert.
- [ ] This repo is cloned on a local disk. The parameter default is `C:\repos\data-conference\lab3\data`. If your clone lives somewhere else, you will change that parameter in section 2.

> **Note:**
> The local server and the hosted server are the same product with two installs. Hosted lives at `https://api.fabric.microsoft.com/v1/mcp/powerbi/authoring`. It reaches models in a Fabric workspace, and it has no transactions. A Fabric admin turns it on with the tenant setting **Users can use the Power BI Model Context Protocol server endpoint**. Nothing in that tenant setting blocks the local server. The local server talks to Desktop and to PBIP files on disk, and it can begin, commit, and roll back a transaction. Pick the local server today.

> **Note:**
> Write and Build are different permissions on a model in the service. Write can create and change model objects. Build can query. With only Build, the server can run DAX and cannot change a measure. Desktop on your machine does not use that permission. You need Write, and XMLA set to Read Write on the capacity, only if you point the agent at a Fabric model instead of this PBIP.

<!-- Screenshot: VS Code Copilot agent mode, powerbi-modeling-mcp selected in the tools list -->

npm config, if you are not using the VS Code extension. The package name and arguments are from the [Power BI Modeling MCP repo](https://github.com/microsoft/powerbi-modeling-mcp).

```json
{
  "servers": {
    "powerbi-authoring-local": {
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
> The npm server blocks other tools until the EULA is accepted. Read [the EULA](https://go.microsoft.com/fwlink/?LinkId=2381247) yourself. If you agree, tell the agent it may call `accept_eula` for that URL. Do not skip the page. The VS Code extension install is the path most people in the room will use.

Tools this lab relies on, by the names in that repo: `connection_operations`, `transaction_operations`, `table_operations`, `column_operations`, `measure_operations`, `relationship_operations`, `model_operations`, and `dax_query_operations`. The stretch goal for a calculation group uses `calculation_group_operations`. Ask the agent to list tools if a name in the chat does not match. Do not guess a tool name from an old blog.

## 2. Open the PBIP and point DataFolder

The Power Query parameter `DataFolder` is `C:\repos\data-conference\lab3\data`. Refresh works with no edit when the clone is at `C:\repos\data-conference`. Any other folder needs the parameter updated. The value is in `lab3/model/Contoso 1M.SemanticModel/definition/expressions.tmdl`.

1. Open `lab3/model/Contoso 1M.pbip` in Power BI Desktop. Leave it open. The file name the agent will look for is `Contoso 1M`.
2. Select **Transform data**.
3. Select **Edit parameters**.
4. Set `DataFolder` to the full path of your `lab3/data` folder, with no file name on the end. Example: `C:\repos\data-conference\lab3\data`.
5. Select **OK**, then **Close & Apply**.
6. If Desktop does not refresh on its own, select **Refresh**. The first refresh reads about 59 MB of CSV. Wait until it finishes.
7. Open **Model** view. You want the eight tables from the table above, and no measure table yet.

<!-- Screenshot: Edit parameters, DataFolder set to the local lab3/data path -->

<!-- Screenshot: Model view, eight tables, no measures -->

If refresh fails, fix the path before you prompt. A wrong folder, a path that includes `sales.csv`, or a OneDrive placeholder that has not downloaded will fail the file step. Section "If something fails" has the checks.

> **Note:**
> Commit now, before any MCP edit. From the repo root: `git status`, then commit if you have local edits, or note the current commit if the tree is clean. After the lab, `git diff` should show TMDL under `lab3/model/Contoso 1M.SemanticModel/`. `.pbi/cache.abf` should not show up. It is gitignored.

## 3. Connect the model

Desktop stays open on `Contoso 1M`. In VS Code, Copilot chat is in Agent mode, with `powerbi-modeling-mcp` selected.

Paste this prompt.

```text
Connect to the semantic model named Contoso 1M that is open in Power BI Desktop. Read only. Do not create, update, or delete anything.

List every table. For each table, list every column and its data type. Then list every relationship: from column, to column, and whether it is active.

Then tell me:
- how many measures exist
- whether any table, column, or measure has a description
- which columns are hidden
- which numeric columns use Sum as the summarization

If you cannot see a Power BI Desktop instance named Contoso 1M, stop and say so. Do not connect to a different model.
```

**Why this prompt works**

The first sentence names `Contoso 1M` and Desktop, so the agent uses the local server and the file you opened. "Read only" plus "do not create, update, or delete" keeps this turn as an inventory. The list of tables, columns, data types, and relationships is something you can check against section "What is already in the model". The four questions (measures, descriptions, hidden columns, Sum) are the issues this lab fixes, and they are still questions, so a wrong model shows up before an edit. The last sentence stops the agent from attaching some other PBIX you had open.

<!-- Screenshot: agent reply listing eight tables and zero measures -->

Check the reply before section 4:

- Eight tables, named `sales`, `orderrows`, `orders`, `customer`, `product`, `store`, `date`, `currencyexchange`.
- Zero measures.
- `sales[OrderDate]` related to `date[Date]`.
- `currencyexchange` with no relationship.

If the agent reports a different file, stop. Re-open `Contoso 1M.pbip` and send the prompt again.

## 4. Read first

Send this only after the list in section 3 matches the model. This turn still changes nothing.

```text
Read the Contoso 1M model you just connected to. Do not change it.

Summarize it in a few lines: the tables, the grain of sales, and how a sales row reaches customer, product, store, and date.

Then list issues that are actually in the model. Look for these, and skip any that are not there:
- no measures
- no descriptions and no display folders
- key columns still visible
- numeric keys set to Sum
- date columns that are not related to the date table
- auto date/time turned on, or hidden LocalDateTable tables
- currencyexchange with no relationship

date[YearMonth] is text, for example January 2016. Do not call it a date column.

Finish with a short plan, in order, of what you would change. Do not apply the plan.
```

**Why this prompt works**

It stays on the model from the previous turn, so the agent does not reconnect to something else. The summary forces a grain check: sales is one row per order line, and `OrderKey` is not unique there. The issue list is a menu of things to look for, and "skip any that are not there" stops a made-up finding. Calling out `YearMonth` as text keeps auto date/time from being blamed for a text column. The plan comes last, with an explicit stop, so you can disagree before a transaction starts.

You want the plan to look like section 5: measures, then descriptions, then keys and the date table. If the agent wants to rebuild the model or delete tables, tell it to keep the eight tables and follow section 5.

## 5. Shape with MCP

Send these one at a time. Wait for each turn to finish. Read the proposed change. Say whether to commit the transaction. Then let Desktop save, and glance at `git diff` before the next prompt.

Each shaping prompt asks for a transaction. The local server tool is `transaction_operations` (begin, commit, rollback). The hosted server has no transactions. If the agent says it cannot start one, you are on the hosted server. Switch to the local server and reconnect to Desktop.

### Measures

```text
Add measures to the Contoso 1M model. Change nothing else.

Create a table named Sales Measures that holds only these measures. If the tool requires a dummy column on that table, hide the dummy column.

Use a transaction. Show the DAX first, apply it, and stop before commit so I can review. Commit only after I say the review looks right.

Create these measures on Sales Measures. Use these expressions, display folders, and format strings. Do not rename columns.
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

Quantity, NetPrice, UnitCost, ExchangeRate, and OrderKey are columns on sales. Do not invent Unit Price, Net Price, or Exchange Rate with spaces. If Sales YoY is rejected because date is not marked as a date table, leave Sales YoY out of this turn and say so. Do not mark the date table yet.

Do not hide keys, do not add descriptions, and do not delete tables.
```

**Why this prompt works**

The outcome is one new table and seven measures, so this turn stays small. Naming `Sales Measures`, the folder, and the format string means the matrix in section 6 has a place to find each number. The DAX uses `Quantity`, `NetPrice`, `UnitCost`, and `ExchangeRate` on `sales`, which are the CSV headers, and it uses `SUMX` because price and rate live on the row. `DISTINCTCOUNT` of `sales[OrderKey]` counts orders from the fact that is related to `date`. The transaction line makes the agent show the DAX and wait. The Sales YoY sentence allows that one measure to wait until `date` is marked, instead of marking the table early. The last sentence protects the later turns.

Review the DAX, then tell the agent to commit. In Desktop, check that Sales Amount, Total Cost, Margin, Margin %, Orders, and Customers exist. Sales YoY may be missing until the next shaping prompt. That is expected if the date table is not marked yet.

### Descriptions

```text
Add descriptions to the Contoso 1M model. Do not change DAX, relationships, or which columns are hidden.

Use a transaction. Draft the descriptions, apply them, and stop before commit so I can review.

Write one sentence each for the eight data tables: sales, orderrows, orders, customer, product, store, date, and currencyexchange. Write one sentence each for every measure on Sales Measures.

Also describe these columns, and no others in this turn: sales[Quantity], sales[NetPrice], sales[UnitCost], sales[ExchangeRate], sales[OrderDate], customer[CustomerKey], product[ProductKey], store[StoreKey], and 'date'[Date].

Use the names that exist on the model. Do not describe a column you cannot see. Do not put customer names, addresses, or other row values into a description.
```

**Why this prompt works**

It limits the edit to descriptions, so measures and relationships stay put. One sentence per table and per measure is enough to check, and the column list is closed so the agent does not invent a description for every field in the room. Naming the columns that the measures use ties the text to the DAX from the previous turn. The last sentences block a hallucinated column and block pasting data into metadata. The transaction again stops before commit.

Commit after you read two descriptions and they match the tables. A description that mentions columns the table does not have should be sent back.

### Hide keys and mark the date table

```text
Update keys and the date table on Contoso 1M. Do not change measure DAX that already exists, other than adding Sales YoY if it is still missing.

Use a transaction. List every column you will hide or re-summarize, apply the changes, and stop before commit so I can review.

Hide every column whose name ends with Key. Also hide LineNumber on sales and on orderrows. Set Summarize by to None on those hidden columns. On date, set Summarize by to None for DateKey, Year, YearQuarterNumber, YearMonthNumber, MonthNumber, DayofWeekNumber, WorkingDay, and WorkingDayNumber. Leave Quantity, UnitPrice, NetPrice, UnitCost, and ExchangeRate as they are.

Mark date as a date table, using the column date[Date].

If Sales YoY does not exist yet, create it on Sales Measures, folder Time, format #,0.00. Define it as Sales Amount minus Sales Amount for the same period last year, with SAMEPERIODLASTYEAR on 'date'[Date].

Do not delete any LocalDateTable in this turn. Do not delete the date table.
```

**Why this prompt works**

Hiding `*Key` and `LineNumber` is a rule the agent can apply without guessing which columns are keys. Summarize by None stops a matrix from summing `CustomerKey` into a nonsense total. The date columns to fix are named, and the amount columns are left alone so this turn does not restyle the measures. Marking `date` on `date[Date]` is the step Sales YoY was waiting for, and the prompt only adds that measure if it is still missing. Local date tables stay for the optional step, so a delete does not land in the same transaction as the key cleanup.

Commit, then in Model view confirm a key is hidden and `date` is marked as a date table.

<!-- Screenshot: Model view, Sales Measures with folders Sales and Time, key columns hidden -->

### Optional: auto date/time

Do this only if the measures are in and you still have time. Auto date/time is a Desktop option. The agent can see the result of that option. It cannot click the checkbox for you.

In Desktop: **File > Options and settings > Options > Current File > Data Load > Time intelligence**. Clear **Auto date/time**. That stops new local date tables. It does not delete ones that are already in the model. Global **Data Load > Time intelligence** is a separate checkbox for new files.

Then send:

```text
Look for hidden tables on Contoso 1M whose names start with LocalDateTable. Do not change measures, and do not delete the date table.

If there are none, say so and stop.

If there are some, list each table and the column it is related to. Do not delete anything until I reply yes.

After I reply yes, use a transaction and delete only those LocalDateTable tables and the relationships that use them. Stop before commit so I can review. Leave date, sales, and Sales Measures in place.
```

**Why this prompt works**

The first job is a list, not a delete, because local date tables are easy to remove and annoying to recreate by hand. "Names start with LocalDateTable" is the boundary. The date table you marked is named `date`, so it stays. The transaction waits for a yes, which matches the rule that a destructive step is reviewed. The prompt does not claim the agent can turn off the Desktop checkbox. You do that click yourself.

<!-- Screenshot: Data view or Model view, hidden LocalDateTable tables, Show hidden on -->

## 6. Verify in Desktop

Save the model in Desktop if it is still asking you to. Then check the result in the report, not only in the chat.

1. Select the **Contoso** page.
2. Add a matrix. Put `date[Year]` on rows.
3. Add Sales Amount, Margin %, and Orders. You want one row per year from 2016 through 2025, and 2026 can be empty because sales stop on 2025-12-31.
4. Orders for all years should be 93,470 if nothing is filtered. Sales rows are 223,974, so Orders must not equal 223,974. If it does, the measure counted lines instead of `OrderKey`.
5. Add `product[CategoryName]` as a legend or as columns and confirm Audio is one of the categories. The product file uses names such as Audio.
6. Turn on **Show hidden** in Model view. Key columns are hidden. `date` is marked as a date table.
7. In a terminal at the repo root, run `git diff --stat`. You want TMDL edits under `lab3/model/Contoso 1M.SemanticModel/`. You do not want `.pbi/cache.abf` in the diff.

<!-- Screenshot: matrix by year with Sales Amount, Margin %, and Orders -->

<!-- Screenshot: git diff stat of the SemanticModel TMDL -->

If the matrix is blank, refresh after the `DataFolder` change, then check that `sales[OrderDate]` is still related to `date[Date]`.

## 7. Save your prompts into skills.md

The day is about skills you can run again. The prompts in this lab are the start of that file.

```text
Draft a skills.md from this chat. Do not change the Contoso model.

Write one skill: shape a Power BI semantic model with the local Power BI Modeling MCP server.

Include the prompts we actually sent, in order: connect and list, read and plan with no edits, add measures, add descriptions, hide keys and mark the date table. Under each prompt, add one line on why that prompt is shaped that way (what it names, what it forbids, and where it asks the agent to wait).

Save the file as skills.md in the lab folder if you can write files. If you cannot, paste the markdown in the chat. Do not commit it to git.
```

**Why this prompt works**

It asks for a skill, which is the thing you take home, and it points at the prompts from this chat so the file is a record rather than a new design. One line under each prompt captures the pattern: name the model, forbid the extra edit, wait before commit. Saving outside git keeps the lab repo stable while you still leave with the file.

<!-- Screenshot: skills.md open in VS Code, five prompts listed -->

## 8. Done when

You are done when every line below is true. Stretch goals are not required.

- [ ] `Contoso 1M.pbip` opened in Desktop and refreshed from your `lab3/data` folder.
- [ ] The agent connected to that Desktop model and listed tables before it changed anything.
- [ ] A plan was written, and you read it, before the first edit.
- [ ] `Sales Measures` has Sales Amount, Total Cost, Margin, Margin %, Orders, and Customers, with the DAX from section 5.
- [ ] Sales YoY uses `date`, and `date` is marked as a date table.
- [ ] The eight data tables and the measures have descriptions.
- [ ] Columns whose names end with Key are hidden, and they no longer summarize as Sum.
- [ ] A matrix by `date[Year]` shows Sales Amount, and Orders totals 93,470 with no filter.
- [ ] `git diff` shows the TMDL change, and `cache.abf` is not in the diff.
- [ ] A `skills.md` draft exists in the chat or on disk.

## Stretch goals

Do these only after section 8 is true. Each one is a new prompt. Keep the seven measures working.

### Calculation group for time intelligence

```text
Add a calculation group named Time Intelligence to Contoso 1M. Do not delete the base measures on Sales Measures.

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
Review Contoso 1M against modeling guidelines. Do not change the model.

Report what is still true, with a table and column or measure name for each hit:
- a table or measure with no description
- a key column that is still visible, or a key whose summarization is still Sum
- date not marked as a date table
- a date column on sales or orders that is not related to date[Date]
- a measure that was created on sales instead of on Sales Measures

Where a finding matches a common Best Practice Analyzer theme, name that theme in plain language (hidden foreign keys, summarization, descriptions, date table). Do not invent a rule id. If you are not sure of the official name, write what you observed.

End with a short ordered list of remaining fixes. Do not apply them.
```

**Why this prompt works**

The review is read-only, so a stretch turn cannot undo the lab. Each bullet is a check you can confirm in Model view. Asking for the object name makes a vague "looks fine" useless. Best Practice Analyzer is named as a theme, and the prompt forbids a made-up rule number, which is where these reviews usually go wrong. The fix list stays a list until you ask for an edit.

### Model document

```text
Write a markdown document for the Contoso 1M semantic model. Do not change the model.

Include:
- each table and what one row means
- each relationship, from column to to column
- each measure, its display folder, its format string, its DAX, and its description
- a mermaid diagram of the relationships among sales, orders, orderrows, customer, product, store, and date

Metadata only. Do not paste rows from customer, sales, or any other table. Do not include addresses, names, or latitudes.

Save it as model-doc.md in the lab folder if you can write files. Otherwise paste it in the chat. Do not commit it.
```

**Why this prompt works**

The outline is the document, so the agent does not write a tour of Power BI. Relationships and DAX are copied from the model you just reviewed, which gives you a second check of section 5. Mermaid is limited to the tables that participate in relationships, so `currencyexchange` can be mentioned as unconnected without a tangled diagram. The metadata rule keeps customer fields out of a file you might share. The save line matches the skills draft: a local file, not a git commit.

## If something fails

- **`powerbi-modeling-mcp` is not in the Copilot tool list.** You are in Ask mode rather than Agent mode, the extension or npx server is not started, or **MCP servers in Copilot** is off on GitHub.com. Enterprise accounts need an admin to enable that policy. Restart the server from the Command Palette: **MCP: List Servers**, select the Power BI server, **Restart Server**, then **Show Output**.
- **The agent cannot see the Desktop model.** `Contoso 1M.pbip` must be open in Desktop, and the file name must match. Save the file, then send the section 3 prompt again. The local server finds the Desktop Analysis Services instance by that file name. There is no fixed port to type. If it still fails, restart the MCP server, then restart Desktop.
- **The agent connected to a Fabric model and every edit fails.** That is Build without Write, or XMLA is Read only on the capacity. This lab uses the local PBIP. Tell the agent to disconnect from the service model and connect to `Contoso 1M` in Desktop.
- **The agent says it has no transaction support.** The hosted server is selected. Disable it for this chat and use the local server. Hosted also cannot see Desktop.
- **Refresh cannot find the CSV.** `DataFolder` must be the folder that contains `sales.csv`, not the file itself, and not the `lab3/model` folder. Use the full local path. Placeholders from OneDrive that are online-only will fail `File.Contents`. Download the folder, then refresh.
- **The agent invented columns such as `Net Price` or `Unit Price`.** The headers are `NetPrice`, `UnitPrice`, `UnitCost`, and `ExchangeRate`. Send: `Use sales[Quantity], sales[NetPrice], sales[UnitCost], and sales[ExchangeRate]. Do not rename columns.`
- **Orders in the matrix is 223,974.** The measure counted rows, not orders. `OrderKey` on `sales` is not unique. It should be `DISTINCTCOUNT ( sales[OrderKey] )`, and the total with no filter is 93,470.
- **Sales YoY is blank or errors.** `date` has to be marked as a date table on `date[Date]`, and `sales[OrderDate]` has to relate to `date[Date]`. There is no `LocalDateTable` path that should be used for this measure.
- **`git diff` shows `cache.abf`.** That file is a local refresh cache. `lab3/model/.gitignore` lists `.pbi/cache.abf`. Do not add it. If it is already staged, unstage it and leave it out of the commit.
- **You want the model back.** `git checkout -- "lab3/model"` restores the TMDL. Close Desktop before you do that, then reopen the PBIP.

Ask the instructor for the finished copy if you fall behind. You can still run the read-only prompts against that copy.

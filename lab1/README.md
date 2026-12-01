# Lab 1: Building an App in Power BI Desktop

Your agent builds a Schedule Builder.

## Goal

Lab 1: Building an App in Power BI Desktop.

Task: You and your agent build a Schedule Builder.

Flow: Conference site, then Scrape sessions, then Schedule Builder.

**Goal:** Use the agent inside Power BI Desktop for Apps to build a working Power Conference 2026 Schedule Builder from the conference session data.

**Builds on:** the Block 1 and Block 2 lectures on agents, harnesses, tools, and skills. This is the first lab, so you need nothing from an earlier lab.

**New in this lab:** the loop you use all day. Write a short spec. Send a starter prompt that names the outcome, the user, and the data. Ask the agent for its plan before it builds. Then test, and change one thing at a time.

The [public session page](https://www.powerconference.cz/power-conference-2026-en/speakers-and-sessions-2026) lists every session under each track button it belongs to. Scraping all 6 buttons produces 54 raw listings. Those listings collapse to 34 unique sessions. This lab starts from that cleaned result and ends with a working app.

**Goal:** Use the agent inside Power BI Desktop for Apps to build a working Power Conference 2026 Schedule Builder from the conference session data.

Build the Schedule Builder from the files in `lab1/data/` only.

When the lab is done, an attendee can:

- Browse sessions by day, track, room, speaker, and language.
- Search by title or speaker.
- Add and remove My Schedule bookmarks.
- See a warning when two bookmarked sessions overlap.
- Read a personal itinerary for Wednesday and Thursday.

## Time and pace

This lab is the hands-on part of Block 2 (9:30 to 10:45) on Wednesday 2 December 2026. Lab time is 10:15 to 10:45 (30 minutes). The app you build covers both conference days: Wednesday 2 December (precons) and Thursday 3 December (conference sessions).

Suggested pace:

- Minutes 0 to 5: sections 1 and 2. Project created, no prompt sent yet.
- Minutes 5 to 12: section 3. The session model is attached and checked.
- Minutes 12 to 22: sections 4 and 5. First build, then test the schedule.
- Minutes 22 to 30: sections 6 and 7. Two follow-ups, one manual edit, look at the folder.
- If you are behind at minute 20: finish the test in section 5, do one follow-up, and skip stretch goals.

> **Note:**
> Write a short spec before the first build prompt. The spec is the contract: who the app is for, what it must do, and what is out of scope. Section 4 has a spec you can copy. Change one line so the scope is a choice you made.

> **Note:**
> Save the app project in a local folder that OneDrive does not sync. Power BI Desktop for Apps does not support OneDrive locations for app projects. A path such as `C:\Labs\pc2026-schedule-builder` is a safe pattern. If your Documents folder is backed by OneDrive, pick a folder outside it.

## Files in this folder

| File | What it is |
| --- | --- |
| `lab1/data/sessions.json` | 34 unique sessions, with nested speakers and a real `tracks` array. Lab 2 reuses this file. |
| `lab1/data/sessions.csv` | The same 34 sessions as UTF-8 CSV, with a byte order mark, for Excel and Power BI Desktop. |
| `lab1/data/speakers.json` | 36 speakers: tagline, bio, photo URL, and the session ids they appear on. |
| `lab1/data/schedule-extras.json` | 8 general schedule blocks that are not under a track button. Stretch goal only. |

Leave these files as they are in the repo. Lab 2 (Session Takeaway Card Maker) reads `lab1/data/sessions.json` again. If you want to reshape a copy, copy the file somewhere else first.

## 1. Before you start

Work through this list before you create the project. Fix a gap now. It is much slower to discover it after the first prompt.

- [ ] Windows 11. This lab does not run on macOS. Labs 3 and 4 also need Windows, because they use Power BI Desktop. Mac users can pair with a Windows machine for Labs 1, 3, and 4, and do Labs 2, 5, and 6 on their own machine.
- [ ] Power BI Desktop, November 2026 or later. Check **Help > About**.
- [ ] Preview feature on: **Settings > Preview features > Power BI Desktop for Apps**.
- [ ] You can install the Desktop for Apps companion if the first launch asks you to. Use a machine where you are allowed to install software.
- [ ] Signed in to Power BI with an account that can open the workshop Fabric workspace.
- [ ] GitHub Copilot Pro or Pro+. Pro+ holds up better when the agent runs for a long turn. You sign in to GitHub inside Power BI Desktop for Apps. A Microsoft 365 Copilot license does not take the place of the GitHub Copilot license.
- [ ] A local folder that OneDrive does not sync. Create it before you start, for example `C:\Labs\pc2026-schedule-builder`.
- [ ] This repo cloned with Git, so you can reach `lab1/data/`. Clone it to `C:\repos\data-conference` if you can. Lab 3 expects that path, and Labs 3 and 4 use git commits as the undo. A zip download is enough for Labs 1 and 2 only.
- [ ] Build permission on the workshop semantic model, if the instructor already published one. If they have not, you need a workspace on Fabric capacity where you can publish a model. Publishing to a Pro workspace is not available for these apps yet.

> **Note:**
> If **Report app** is missing on the start page, check three things in order: the Desktop build is November 2026 or later, the preview feature is on, and you are signed in to Power BI. The entry points stay disabled while you are signed out.

<!-- Screenshot: Options, Preview features, Power BI Desktop for Apps enabled -->

## 2. Start a new Report app

1. Open Power BI Desktop.
2. On the start page, in the **New** section, select **Report app**.
3. If you are asked to install Power BI Desktop for Apps, confirm the install and wait until it finishes. Accept the prompt to open the app.
4. Sign in to Power BI, then sign in to GitHub. Both are required. The GitHub account is the one that holds Copilot Pro or Pro+.
5. Stay on the start page. Before you type anything in the chat bar, set the project name and the folder:
   - Project name: `Power Conference 2026 Schedule Builder`
   - Folder: the local folder from section 1, not a OneDrive path.
6. Do not send a prompt yet. The next section attaches the data. A prompt sent before the model is attached builds an app with nothing to query.

You can also open the experience later from an installed **Power BI Desktop for Apps** shortcut, or from **Home > New report app** on the ribbon in Report view or Model view. The start-page **Report app** command is the one to use here, because it does not try to bring along some other report's model.

<!-- Screenshot: Power BI Desktop start page, New section, Report app -->

<!-- Screenshot: Desktop for Apps start page, project name and local folder set, chat still empty -->

## 3. Review the conference data and attach it

### What you are looking at

These files were prepared from the [Speakers and sessions 2026](https://www.powerconference.cz/power-conference-2026-en/speakers-and-sessions-2026/) page. That page has 6 track buttons:

- Power Automate
- Power Apps
- Power BI
- Microsoft Copilot Studio
- Power Pages
- Microsoft Fabric

A session that fits more than one track is listed once per button. Counting every button listing gives 54 raw entries. Deduping on `session_id` gives 34 unique sessions. Fourteen of those sessions belong to more than one track. `tracks` on each session keeps every track, so nothing is thrown away in the dedupe.

Listings per button, which sum to the 54 raw entries:

| Track button | Listings |
| --- | --- |
| Power Automate | 12 |
| Power Apps | 14 |
| Power BI | 6 |
| Microsoft Copilot Studio | 16 |
| Power Pages | 1 |
| Microsoft Fabric | 5 |

Days and formats:

- Wednesday 2 December 2026: 6 precon workshops, all 09:00 to 17:00. Rooms: Blue, Green, Magenta, Orange, Purple, Yellow. They all overlap. An attendee can pick only one.
- Thursday 3 December 2026: 28 conference sessions, 50 minutes each. Rooms in use: Blue, Green, Orange, Purple, Yellow. Magenta is a Wednesday room only. Time blocks: 10:15 to 11:05, 11:15 to 12:05, 13:00 to 13:50, 14:00 to 14:50, 15:00 to 15:50, 16:00 to 16:50. The first four blocks have 5 sessions. The last two have 4. Blue is empty at 15:00 and at 16:00. Leave those cells empty.
- Language: 30 English sessions and 4 Czech sessions.
- Rooms across both days: Blue, Green, Magenta, Orange, Purple, Yellow.

`sessions.csv` is the file to load into a semantic model. It has one row per unique session. Several columns hold more than one value, separated by a semicolon and a space (`; `):

- `speakers` and `speaker_taglines` (same order)
- `tracks`
- `topics`
- `levels`

Do not split those fields on commas. Names, taglines, and titles contain commas. The separator between values is the semicolon.

Other columns: `session_id`, `title`, `day`, `date`, `start_time`, `end_time`, `duration_minutes`, `room`, `session_format`, `language`, `description`, `start_utc`, `end_utc`, `source_url`. Descriptions are quoted and can contain line breaks. `session_format` is `Precon workshop` or `Conference session`. Times in `start_time` and `end_time` are local Europe/Prague. `start_utc` and `end_utc` are the same interval in UTC.

`sessions.json` wraps the same 34 sessions with `event`, `location`, `timezone`, `source_url`, `scraped_at`, the track list, and `session_count`. Each session has a `tracks` array (not a single string) and nested speakers (`speaker_id`, `name`, `tagline`, `bio`, `photo_url`).

`speakers.json` is a flat list of 36 speakers and the `session_ids` for each. Some bios are empty. When a bio is empty, show the tagline and do not invent a biography.

`schedule-extras.json` is not part of the 34. It holds 8 blocks the track buttons do not list. Park it until the stretch goals:

- Registration and breakfast, Wednesday 08:00 to 09:00, Blue
- Breakfast & registration, Thursday 08:00 to 08:50, Orange
- Opening word from Roman Cabálek, Thursday 08:45 to 09:00, Blue
- Keynote session | Emma Cooper & Derah Onuorah, Thursday 09:00 to 10:00, Blue
- Stage set up, Thursday 10:00 to 10:15, Blue
- Lunch, Thursday 12:00 to 13:00, Orange
- NETWORG | business session, Thursday 15:00 to 15:50, Blue
- Panel discussions, Thursday 17:00 to 17:50, Blue

> **Note:**
> Model quality and data quality drive app quality. If the model has 54 rows, the app will show duplicate sessions. If `tracks` is left as one combined string and the app never splits on `; `, the track filter will show values like `Power BI; Microsoft Fabric` instead of two tracks. If Czech text is garbled in the preview, the app will garble it too. Check the data before you ask for the app.

> **Note:**
> `lab1/data/sessions.json` is reused in Lab 2, the Session Takeaway Card Maker. Do not edit it during this lab.

### Check the provided files

1. Open `lab1/data/sessions.csv` in Excel or in the Power BI Desktop CSV preview. Confirm 34 data rows.
2. Find the title `Stává se z Fabricu nová platforma pro aplikace?`. The `á` in `Stává` and in `nová` must look right. If those letters are scrambled, the file was opened with the wrong encoding. In Power Query set **File Origin** to `65001: Unicode (UTF-8)`. The file already includes a UTF-8 byte order mark so Desktop and Excel can detect it.
3. Confirm you do not have 54 rows. Fifty-four means the raw track-button listings were loaded instead of the deduped file.

<!-- Screenshot: Text/CSV preview of sessions.csv, 34 rows, Czech title readable -->

### Attach a semantic model

Power BI Desktop for Apps builds the app from a semantic model that is already published to the Power BI service. The local preview queries that model. It does not query a local `.pbix`, and it does not query a CSV sitting on disk.

**If the instructor already published a workshop model,** use that model. You need Build permission on it. Skip the publish steps below. You still need to confirm the model is the 34-session set before you prompt.

**If no workshop model is available,** publish one thin model from `sessions.csv`:

1. In the regular Power BI Desktop window (leave the Desktop for Apps start page open), select **Home > Get data > Text/CSV**.
2. Choose `lab1/data/sessions.csv`. Check the preview (34 rows, Czech title readable), then **Load**.
3. You want one table and 34 rows. Leave `tracks`, `speakers`, `topics`, and `levels` as text. Do not split them into extra rows in this lab. Splitting `tracks` to rows duplicates `session_id`, and the app then has to undo that duplication.
4. **File > Save as** a `.pbix` in your local lab folder, for example `C:\Labs\pc2026-sessions.pbix`.
5. **Home > Publish**. Choose the workshop workspace on Fabric capacity. If the name is already taken, publish under a name you can recognize, such as `PC2026 Sessions` plus your name.
6. Wait for the success dialog. You are the owner of a model you just published, so you have Build on it.

Optional, and only if the CSV load is already done with minutes to spare: **Get data > JSON** on `speakers.json` gives a second table of 36 speakers (`speaker_id`, `name`, `tagline`, `bio`, `photo_url`, `session_ids`). You do not need a relationship for this lab. Skip this if the JSON expand gets fiddly. Name and tagline are already on each session row.

<!-- Screenshot: Publish success dialog showing the workshop workspace -->

### Point the app at that model

1. Return to the Power BI Desktop for Apps start page.
2. Select **Get data** on the chat bar.
3. Choose the semantic model from the previous step (the instructor model, or the one you just published). You need Build permission to connect it.
4. Open the **Data** control and read the model name back. It must be the 34-session model, not a sample model and not a report you had open earlier.

If Desktop for Apps was already running when you published, it will not pick up the model on its own. **Get data** is the step that attaches it.

You can also load the files directly into the project. Copy `lab1/data` into the project folder from section 2, then use the upload button on the chat bar, or drag `sessions.json` and `speakers.json` into the chat bar. That lets the agent read the nested shape, photos, and bios. Copying and uploading do not replace **Get data**. The live session list in the preview comes from the semantic model.

> **Note:**
> Verify the right model is attached before the first prompt. Check the **Data** control and confirm the name. If the wrong model is attached, the agent will confidently build a schedule from the wrong tables. Fix the attachment first. Do not try to prompt your way around it.

<!-- Screenshot: Get data dialog with the Power Conference 2026 sessions model selected -->

## 4. Write a short spec, then send the starter prompt

Write the spec first, then send the build prompt. Paste the spec into a local note, or paste it as the first chat message and wait. Then paste the starter prompt as the next message.

Read the spec once and change the last line if you want a different out-of-scope boundary. A spec you have actually looked at is the point of the step.

```text
App: Power Conference 2026 Schedule Builder
User: an attendee planning Wednesday 2 December and Thursday 3 December 2026 in Prague
Job: browse the program, search, bookmark a personal schedule, and see time conflicts
Data: the attached semantic model. One row per unique session (34). session_id is the identity.
Days: Wednesday 2026-12-02, six full-day precons, 09:00 to 17:00. Thursday 2026-12-03, 28 sessions.
Tracks: Power Automate, Power Apps, Power BI, Microsoft Copilot Studio, Power Pages, Microsoft Fabric. A session can have several tracks, separated by "; " in the text column.
Rooms: Blue, Green, Magenta, Orange, Purple, Yellow.
Languages: English and Czech.
Personal schedule: held in the app only. Do not write back to the semantic model.
Out of scope: keynote, lunch, registration, export, and publishing.
```

**Why this spec works**

The first lines name the app and the attendee, so the agent builds a planner for one person. The data line fixes identity as `session_id` and the row count at 34, which stops a build that shows the same session once per track. The out-of-scope line keeps keynote, lunch, export, and publishing out of the first pass. Change that last line if you want a different boundary, then leave the rest.

> **Note:**
> The out-of-scope line is doing real work. Keynote and lunch live in `schedule-extras.json`, not in the 34 sessions. Leave them out of the first build. You can add them as a stretch goal after the session grid is trustworthy.

When the spec is written and **Data** shows the right model, paste this starter prompt.

```text
Build a Power Conference 2026 Schedule Builder.

Outcome: an attendee can plan Wednesday 2 December 2026 and Thursday 3 December 2026 in Prague. They browse the program, filter it, search it, save a personal schedule, and see when two saved sessions overlap.

Users: one conference attendee on their own laptop. This is a planning app, not an admin tool and not a registration system.

Data: use only the semantic model attached to this project. It was loaded from lab1/data/sessions.csv. That file is the same 34 sessions as lab1/data/sessions.json. One row is one session. Identity is session_id. There are 34 rows. Do not invent sessions, speakers, rooms, times, or tracks. Do not duplicate a session that belongs to more than one track.

Fields, and only these meanings:
- session_id: stable id, one per session
- title: session title
- speakers: speaker names. Several names are separated by a semicolon and a space. Do not split on commas.
- speaker_taglines: taglines in the same order as speakers, same separator
- day: Wednesday or Thursday
- date: 2026-12-02 or 2026-12-03
- start_time and end_time: local Europe/Prague, HH:MM
- duration_minutes: length
- room: Blue, Green, Magenta, Orange, Purple, or Yellow
- tracks: one or more of Power Automate, Power Apps, Power BI, Microsoft Copilot Studio, Power Pages, Microsoft Fabric. Separator is a semicolon and a space.
- topics: same separator. In this file it matches tracks.
- levels: audience level, same separator. Values include 100 - Overview/Introductory, 200 - Intermediate, 300 - Experienced, 400 - Advanced, and Business.
- session_format: Precon workshop or Conference session
- language: English or Czech
- description: full description, which can contain line breaks
If a column name in the model differs slightly, map it and tell me the mapping before you build.

First pass, keep it simple. One schedule view and one My Schedule view. Do not add keynote, lunch, registration, export, or publishing. Those stay out of scope until I ask.

Features, as a checklist you can verify:
- Browse by day. Wednesday is six full-day precon workshops, all 09:00 to 17:00, rooms Blue, Green, Magenta, Orange, Purple, and Yellow. Thursday is 28 sessions. Time blocks: 10:15 to 11:05, 11:15 to 12:05, 13:00 to 13:50, 14:00 to 14:50, 15:00 to 15:50, 16:00 to 16:50. Thursday rooms are Blue, Green, Orange, Purple, and Yellow. Blue is empty at 15:00 and at 16:00. Leave empty cells empty.
- Filter by track, room, level, and language. A multi-value session appears once when any selected value matches. Clearing a filter shows all sessions.
- Search title and speaker name. No matches shows an empty state, not an error.
- Add a session to My Schedule and remove it. My Schedule is in-app state only. Do not write back to the semantic model.
- Detect and flag time conflicts. Two bookmarked items conflict when they share a date and each starts before the other ends. Sharing an endpoint is not a conflict: an item that ends at 10:00 does not conflict with one that starts at 10:00. A session that ends at 11:05 does not conflict with one that starts at 11:15. All six Wednesday workshops conflict with each other. Show the conflict on the session and on My Schedule, and name the other session.
- Personal itinerary: My Schedule lists bookmarks in date and start time order, grouped by day, with room and any conflict note. If nothing is bookmarked, say so.

Layout: a day switch for Wednesday, Thursday, and My Schedule. Thursday is a grid, time blocks as rows and rooms as columns. Wednesday can be one row of room columns. A cell shows title, speakers, tracks, language, and room. Selecting a cell shows description, taglines, levels, session_format, and the times. Use dark text on a light background, or light text on a dark background, readable on a projector. Buttons have visible text, not icons alone, so the app works from the keyboard.

Before you write the app, tell me your plan in a few lines: which table you will use, the row count you see, how you will split tracks and levels, and any assumption you are making. Then build the first pass.
```

**Why this prompt works**

It states the outcome and the user first, so the agent builds a planner for an attendee. It names `lab1/data/sessions.csv` and `lab1/data/sessions.json` and the exact fields, so the agent does not guess column names or invent rows. The separator rule stops it from splitting taglines on commas. The feature list is a checklist it can verify, including the conflict rule and a concrete endpoint example. "First pass, keep it simple" plus an explicit out-of-scope list keeps keynote, lunch, and export out of this turn. The layout lines set UI expectations without a visual design spec. The last paragraph asks the agent to explain its plan and confirm assumptions before it builds.

<!-- Screenshot: starter prompt in the chat bar, Data control showing the sessions model -->

## 5. Watch the agent, then test the Schedule Builder

1. Send the starter prompt. The first prompt creates the project and opens the local preview in **View** mode.
2. Wait until the authoring operation finishes. If the preview looks stale, use the refresh control on the app pane toolbar.
3. Read what the agent claims it built. Check the row count it reports. You want 34 unique sessions. If it reports 54, or it plans to add sessions that are not in the model, stop and send the short repair prompt below.
4. Stay in **View** for this section. **Edit** is section 7.

Short repair prompt, for step 3:

```text
Use only the attached model. Show each session_id once. Do not add sessions.
```

**Why this prompt works**

It restates the two rules the first build broke: the attached model is the only source, and `session_id` is the identity. It is short on purpose, so the agent fixes the count instead of redesigning the app.

If a permission prompt appears, allow the tools that read the semantic model and write the app project. Do not paste a token, password, or key into the chat.

<!-- Screenshot: View mode preview of the Thursday schedule grid -->

Run this test. Fix misses with a short follow-up rather than rebuilding from scratch.

1. Open Wednesday. You should see 6 full-day workshops. Blue is `Get your MCP and Skills.md here - Agentic Development to the MAX` (Mike Carlo). Magenta is `Turning insights into action: The art of data communication`.
2. Open Thursday. Count the 10:15 row. It has five sessions. Blue is `Vibe coding v korporátu: Power Platform a pravidla IT | SBID`. Green is `Stává se z Fabricu nová platforma pro aplikace?`. Both titles must render with the correct Czech characters.
3. Look at Thursday 15:00 and 16:00 in Blue. Those cells stay empty.
4. Filter track to Power Pages. You should see one session: `Low-Code CI/CD: Tooling, Event Hooks, and Fusion Development`, Thursday 14:00, Yellow. Clear the filter and filter to Power Automate. That same session appears once, not once per track.
5. Search for `Liquid Clustering`. You should land on Bas Land, Thursday 11:15, Green: `Delta Table Optimisation - Improving Queries using Delta Partitioning and Liquid Clustering`.
6. Filter language to Czech. You should see 4 sessions. Switch back to all languages.
7. Filter level to `400 - Advanced`. You should see one session: `Two Ways to Automate: Agent Flows and Computer Use in Copilot Studio`. That session also lists `300 - Experienced`, and it still appears once. Clear the filter.
8. Bookmark the Wednesday Blue workshop and the Wednesday Magenta workshop. Open My Schedule. Both are listed, and both show a conflict, because both run 09:00 to 17:00.
9. Remove the Magenta bookmark. The conflict note goes away. One session remains.
10. Bookmark Thursday 10:15 Blue and Thursday 11:15 Green. My Schedule shows both, in time order, with no conflict. They do not overlap.
11. Also bookmark Thursday 10:15 Green. My Schedule now flags a conflict between the two 10:15 sessions, and it does not flag the 11:15 session.
12. Search for `zzzz-not-a-session`. You should see an empty state, not a broken page.
13. Put focus in the search box with the keyboard and reach an Add to My Schedule control without the mouse.

> **Note:**
> My Schedule has to live in the app. Local preview can read a Power BI semantic model in the service. It cannot write back to that model, and it cannot use a database connection as the preview data source. If the agent starts designing a write-back table, tell it to keep bookmarks in app state.

If the grid is empty or the numbers are wrong, check attachment before you rewrite the prompt:

```text
The schedule is empty or the sessions are wrong. Confirm the attached semantic model, use that table only, and show one card per session_id (34 sessions). Then rebuild the Wednesday and Thursday views.
```

**Why this prompt works**

It does not ask for a new design. It names the failure, points back at the attached model, and restates one card per `session_id`. Run that check before you rewrite the starter prompt.

## 6. Iterate with two follow-up prompts

Send these one at a time. Wait for each turn to finish, then retest the part that should have changed. Keep the rest of the schedule working: still 34 sessions, still one card per `session_id`, My Schedule still only in app state.

If the first build already did the thing a follow-up asks for, skip that prompt and use the spare one at the end of this section. Do not ask the agent to build the same feature twice.

Follow-up A, conflict badge and alternatives:

```text
Add a conflict warning to the schedule you already built. Do not rebuild the app.

When a session overlaps one already on My Schedule, show a badge labeled Conflict on that session in the day view and on My Schedule. Name the session it overlaps.

With that badge, suggest the other sessions in the same time slot as alternatives the attendee could switch to. Same time slot means the same date and the same start_time and end_time, in other rooms. List each alternative with title, room, and speakers. Choosing an alternative removes the bookmarked session it would conflict with and adds the alternative, so My Schedule holds one session for that slot.

Keep the overlap rule: ranges conflict only when each starts before the other ends. Ranges that only share an endpoint do not conflict. A session that ends at 11:05 does not conflict with one that starts at 11:15. Do not change search, filters, or the 34 session cards.
```

**Why this prompt works**

It tells the agent to edit the app it already built, so this turn is a small change. The badge text and where it appears are specific. Alternatives in the same time slot are defined as the other rooms at that same start and end, and choosing one swaps the bookmark instead of adding a second overlap. The overlap rule is repeated so the agent does not invent a new definition. The last sentence protects search, filters, and the session count.

Retest steps 8 and 11 from section 5. The two Wednesday workshops show Conflict. Bookmark Thursday 10:15 Blue, then open Thursday 10:15 Green. It shows Conflict and lists the other 10:15 sessions as alternatives. Choose the Green alternative. My Schedule now has Green for that slot instead of Blue, and the 11:15 session is unchanged.

Follow-up B, speaker detail panel:

```text
Add a speaker detail panel. Do not rebuild the schedule.

Session rows have speaker names and taglines only. Bios and photos are in lab1/data/speakers.json. Upload that file if it is not already in the chat. Each speaker object has speaker_id, name, tagline, bio, photo_url, and session_ids.

When I select a speaker name, open a panel for that speaker:
- name and tagline
- photo from photo_url when the URL is present
- bio when bio is a non-empty string
- when bio is empty, show the tagline and the words "No bio was published."
- the titles of the sessions in session_ids, matched to session_id on the session data

Match speakers to the names in the session speakers field. Do not invent a bio, a photo, or a session. If speakers.json is not available, show name and tagline from the session row and say the bio file is not attached. Leave conflict detection and My Schedule as they are.
```

**Why this prompt works**

It points at `lab1/data/speakers.json` and names every field, so the agent does not invent bios or photos. Empty bio is called out because some speakers have an empty string. Session titles come from `session_ids` matched to `session_id`, which keeps the panel tied to the real program. The fallback covers a missing file. The last sentence keeps conflict detection and My Schedule unchanged.

Retest: open Mike Carlo from the Wednesday Blue session and read the tagline and bio from `speakers.json`. Open Adam Poslední from the Thursday 10:15 Green session. The panel shows the name and tagline, and it says no bio was published. Do not accept a bio the file does not contain.

Spare follow-up, only if A or B was already fully done:

```text
On My Schedule, add a one-line day header for Wednesday 2 December and Thursday 3 December that counts the bookmarked sessions and the number of conflicts that day. Do not change the grid.
```

**Why this prompt works**

It asks for one line of summary on My Schedule and tells the agent not to touch the grid. A narrow change is easier to check than a second full build.

<!-- Screenshot: session cell with a Conflict badge, speaker drawer open -->

## 7. Make one small manual edit and inspect the project folder

The manual edit happens in the product, in **Edit** mode. You are changing a static label, not rewriting generated code, and not editing text that comes from data.

1. On the app pane toolbar, select **Edit**. The Design pane opens on the right.
2. Select the app title (the static heading).
3. Change it to `Prague 2026 Schedule`.
4. Select **View** and confirm the new title is visible.
5. If you want the generated title back, select **Undo** on the top ribbon. **Redo** puts your edit back.

You cannot directly edit a title that is bound to session data. That is expected. Change the app heading or a button label.

<!-- Screenshot: Edit mode, app title selected, Design pane open -->

Then look at the project on disk:

1. Open the folder you chose in section 2, in File Explorer. The VS Code icon on the app pane toolbar opens the same project if you want an editor.
2. Confirm the project files are there. This folder is the app. The `.pbix` you saved in section 3 is the semantic model. They are different artifacts.
3. Leave the generated files as they are for the rest of the lab.

> **Note:**
> Close Power BI Desktop for Apps before you rename or move that project folder. Renaming the folder does not rename a published app. Reopen a moved project with the Open folder icon.

<!-- Screenshot: File Explorer showing the local app project folder, outside OneDrive -->

## 8. Done when

You are done when every line below is true. Stretch goals are not required.

- [ ] The project is in a local folder that OneDrive does not sync.
- [ ] **Data** shows the 34-session semantic model, and the app is bound to it.
- [ ] Wednesday shows 6 full-day workshops. Thursday shows 28 sessions in the six time blocks, with Blue empty at 15:00 and 16:00.
- [ ] Czech titles render correctly.
- [ ] You can browse or filter by day, track, room, speaker, level, and language, and a multi-value session appears once.
- [ ] Search finds `Liquid Clustering`, and a nonsense query shows an empty state.
- [ ] My Schedule can add and remove bookmarks and lists them in time order.
- [ ] Overlapping bookmarks show a conflict. Bookmarks that do not overlap, such as Thursday 10:15 and 11:15, do not.
- [ ] Two follow-up prompts were sent (or one was skipped because the first build already did it), and the result is visible.
- [ ] One static label was edited by hand in **Edit** mode.
- [ ] You have opened the project folder on disk.
- [ ] `lab1/data/sessions.json` is unchanged, ready for Lab 2.

## Stretch goals

Do these only after section 8 is true. Each one is a new prompt. Keep the 34 session cards intact.

### Include the general schedule blocks

Upload `lab1/data/schedule-extras.json` in the chat bar, or load it only if you have time to publish a second table. Then send:

```text
Add the eight general blocks from schedule-extras.json to the day view as blocks, not as track sessions. They have no track. Titles and times:

- Registration and breakfast, Wednesday 08:00 to 09:00, Blue, plenary
- Breakfast & registration, Thursday 08:00 to 08:50, Orange, plenary
- Opening word from Roman Cabálek, Thursday 08:45 to 09:00, Blue, plenary
- Keynote session | Emma Cooper & Derah Onuorah, Thursday 09:00 to 10:00, Blue, plenary
- Stage set up, Thursday 10:00 to 10:15, Blue, plenary
- Lunch, Thursday 12:00 to 13:00, Orange, plenary
- NETWORG | business session, Thursday 15:00 to 15:50, Blue, not plenary
- Panel discussions, Thursday 17:00 to 17:50, Blue, plenary

A plenary block conflicts with any other bookmark that overlaps it. The NETWORG block conflicts with other bookmarks in that same 15:00 to 15:50 range. Do not give these blocks a track, and do not add them to the 34 session rows.
```

**Why this prompt works**

It names `schedule-extras.json` and lists every block with day, time, room, and whether it is plenary, so the agent does not treat lunch as a track session or invent times. It says these blocks are not part of the 34 session rows. The conflict rules are spelled out: a plenary block conflicts with any overlapping bookmark, and the NETWORG block conflicts only inside its own time range.

Breakfast (08:00 to 08:50) and the opening word (08:45 to 09:00) overlap on Thursday. If both can be bookmarked, they conflict. Lunch (12:00 to 13:00) overlaps the 11:15 to 12:05 sessions by five minutes, so a bookmarked lunch conflicts with a bookmarked 11:15 session. Lunch and the 13:00 to 13:50 sessions only meet at 13:00, so they do not conflict. The keynote ends at 10:00, stage set up runs 10:00 to 10:15, and the first Thursday sessions start at 10:15. Those three only meet at endpoints, so they do not conflict with each other.

### Export My Schedule

```text
On My Schedule, add Export JSON and Export ICS. Export only the current bookmarks, not the full catalog. JSON includes session_id, title, date, start_time, end_time, room, and tracks. ICS uses the start_utc and end_utc values, with a summary of the title and a location of the room, calendar timezone Europe/Prague. Do not write the file back to the semantic model. Trigger a download from the app.
```

**Why this prompt works**

It limits the export to the current bookmarks, not the full catalog. The JSON field names and the ICS times (`start_utc`, `end_utc`, Europe/Prague) are explicit. It forbids writing the file back to the semantic model, so the agent builds a download instead of a new table.

### Publish to the workshop workspace

Select **Publish** on the app pane toolbar and choose the workshop workspace on Fabric capacity.

After it opens in the workspace, repeat one conflict check: bookmark two sessions in the same time block and confirm the warning is still there.

> **Note:**
> App permissions and semantic model permissions are separate. Someone who can open the published app still needs Read on the sessions model, or the grid will be empty for them. Publishing to Pro workspaces is not available in this preview. Use the Fabric capacity workspace the instructor named.

### Scrape the session page and compare

Do this only after the Schedule Builder works. It does not replace the files in `lab1/data/` for the app.

```text
Scrape https://www.powerconference.cz/power-conference-2026-en/speakers-and-sessions-2026/ and compare the result to lab1/data/sessions.json. Do not change the Schedule Builder while you do this.

Open the page and select each track button, one at a time: Power Automate, Power Apps, Power BI, Microsoft Copilot Studio, Power Pages, and Microsoft Fabric. Collect every session listing under each button.

The same session appears under every track it belongs to. Dedupe on session_id so each session is kept once. On the kept session, store every track you saw it under. Do not drop a track just because you already stored the session.

Then compare your deduped set to lab1/data/sessions.json:
- Report the raw listing count and the unique session_id count. The file in the repo is 34 unique sessions from 54 raw listings.
- List any session_id present in your scrape but missing from the file, and any session_id in the file but missing from your scrape.
- For ids in both, note any title, room, start_time, or track-list difference.

If you cannot open the page, stop and say so. Do not invent sessions to fill the gap. The app keeps using lab1/data/.
```

**Why this prompt works**

The outcome comes first: compare, and do not change the app. Every track button is named, so the agent does not stop after one button. The dedupe rule keeps all tracks on one session, which is why 54 listings become 34 sessions. The comparison asks for counts and id differences against `lab1/data/sessions.json`, so a bad scrape is visible. If the page will not open, the agent stops instead of inventing rows.

## If something fails

- **Report app is missing or greyed out.** November 2026 or later, preview feature on, signed in to Power BI. See section 1.
- **Install or sign-in loop.** Finish the Desktop for Apps install, then sign in to Power BI and to GitHub. Either sign-in alone is not enough.
- **The folder picker rejects the location.** You chose a OneDrive path. Close the dialog and choose `C:\Labs\...` or another folder OneDrive does not sync.
- **The preview has no rows.** **Data** does not list the sessions model, or it lists a different one. **Get data** (on the start page, or the plus button in the chat bar once a project is open) and attach the right model. Then send the short rebuild prompt in section 5.
- **Duplicate sessions.** The model has one row per track listing (54) or `tracks` was split into rows. Go back to `sessions.csv`, reload 34 rows, publish again, attach the new model, and tell the agent to show each `session_id` once.
- **Track filter values look like `Power BI; Microsoft Fabric`.** Tell the agent to split that column on `; ` (semicolon, then space) for filtering, while still showing the session once.
- **Czech text is garbled.** Reload the CSV with File Origin `65001: Unicode (UTF-8)`, publish again, and refresh the preview.
- **The agent built a report page in Power BI Desktop.** That is the report editor. This lab is Power BI Desktop for Apps, opened with **New > Report app**.
- **You want to undo a chat edit or the manual title edit.** **Undo** and **Redo** are on the top ribbon.

## Next lab

[Lab 2: Session Takeaway Card Maker](../lab2/README.md) uses the same loop (spec, starter prompt, small first pass, one change at a time) in Rayfin Fabricator, and reuses the session data from this lab in a stretch goal.

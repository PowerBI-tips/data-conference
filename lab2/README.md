# Lab 2: Session Takeaway Card Maker

Your agent builds a Session Takeaway Card Maker.

## Goal

Lab 2: Session Takeaway Card Maker in Rayfin Fabricator.

Task: You and your agent build a Session Takeaway Card Maker.

Flow: Install Fabricator, then Build a takeaway card, then Export PNG.

**Goal:** Use Rayfin Fabricator to build a static Session Takeaway Card Maker that turns a session title, a speaker name, and three takeaway bullets into a branded PNG you can post on LinkedIn or X.

**Builds on:** Lab 1. You use the same loop: a short spec, a starter prompt with the outcome, the user, and the data, a small first pass, then one change at a time.

**New in this lab:** Rayfin Fabricator, a desktop workbench for Rayfin (Fabric Apps). You point at the screen with Point and Edit, read the saved versions in History, and let the Advisor review the project.

The card backgrounds are the four images in `lab2/assets/`. Text color and the safe text area come from `lab2/assets/styles.json`. The app draws those photos behind the words. It does not invent a background.

When the lab is done, an attendee can:

- Type a session title, a speaker name, and three takeaway bullets.
- See a live preview of the card.
- Switch the card between LinkedIn (1200 by 627) and Square (1080 by 1080).
- Pick one of the four card styles.
- Export a PNG at that exact pixel size.

## Time and pace

This lab is the hands-on part of Block 3 (11:00 to 12:00) on Wednesday 2 December 2026. Lab time is 11:30 to 12:00 (30 minutes). The app is static. It has no backend and no database, so the first build stays small and the token cost stays low. You leave with a PNG card you can post on LinkedIn or X.

Suggested pace:

- Minutes 0 to 6: sections 1 and 2. Fabricator is installed, you are signed in, and no project exists yet.
- Minutes 6 to 10: section 3. Project created, card images copied, no prompt sent yet.
- Minutes 10 to 22: sections 4 and 5. Easy win (about 10 to 15 minutes), then test the card.
- Minutes 22 to 30: sections 6 and 7. One Point and Edit change, then History and the Advisor.
- If you are behind at minute 20: finish the test in section 5, do the Point and Edit prompt, and skip section 7 and the stretch goals.

> **Note:**
> Write a short spec before the first build prompt. The spec is the contract: who the app is for, what it must do, and what is out of scope. Section 4 has a spec you can copy. Change one line so the scope is a choice you made.

> **Note:**
> Start the first prompt with the outcome, the user, and the data. Ask for a small first pass, then iterate. A second short prompt is faster to check than one prompt that asks for every stretch goal at once.

## Files in this folder

| File | What it is |
| --- | --- |
| `lab2/assets/style-dark-conference.jpg` | Dark Conference background, 1280 by 720, no words. |
| `lab2/assets/style-clean-light.jpg` | Clean Light background, 1280 by 720, no words. |
| `lab2/assets/style-bold-quote.jpg` | Bold Quote background, 1280 by 720, no words. |
| `lab2/assets/style-prague-evening.jpg` | Prague Evening background, 1280 by 720, no words. |
| `lab2/assets/styles.json` | Id, name, file, text color, accent color, and safe text area for each style. |
| `lab2/data/sessions.json` | Copy of the 34 Lab 1 sessions. Stretch goal only. |
| `lab2/data/speakers.json` | Copy of the 36 Lab 1 speakers. Stretch goal only. |

Leave these files as they are in the repo. `lab2/data/` is a copy of `lab1/data/sessions.json` and `lab1/data/speakers.json`, so this lab stands alone. If you want to reshape a copy, copy it somewhere else first.

## Card styles

Each image is 1280 by 720 (16:9) background art with no words. The shareable card is a different shape: LinkedIn is 1200 by 627, and Square is 1080 by 1080. Draw the image as a full-bleed cover-fit. The photo fills the card and the overflow is cropped. Do not letterbox it and do not put a flat color behind it.

`styles.json` is the contract for the agent. `safeTextArea` percents are of the card, with the origin at the top left. `textColor` is the color of the words. `accentColor` is for small marks such as bullets, not a replacement background.

### Dark Conference

![Dark Conference](assets/style-dark-conference.jpg)

Deep navy with teal and yellow light streaks at the bottom right. White text on the left two thirds.

Text color `#FFFFFF`. Safe text area: x 6%, y 8%, width 60%, height 78%. Anchor the cover crop to the left so the square crop keeps the navy behind the words.

### Clean Light

![Clean Light](assets/style-clean-light.jpg)

Off-white with pastel shapes in the top right and bottom left corners. Dark charcoal text in the center.

Text color `#243038`. Safe text area: x 22%, y 22%, width 56%, height 52%. Cover crop from the center.

### Bold Quote

![Bold Quote](assets/style-bold-quote.jpg)

Magenta to orange gradient with large quote-mark shapes at the top left. White text in the center and on the right.

Text color `#FFFFFF`. Safe text area: x 34%, y 18%, width 58%, height 64%. The quote marks are shapes, not words.

### Prague Evening

![Prague Evening](assets/style-prague-evening.jpg)

Prague skyline (Charles Bridge, Prague Castle) at dusk along the bottom. White text in the top two thirds of the sky.

Text color `#FFFFFF`. Safe text area: x 6%, y 6%, width 88%, height 56%. Keep the words above the bridge and the castle roofs.

## 1. Before you start

Work through this list before you send a prompt. If a box is open, do section 2 or 3 first. It is much slower to discover a missing tool after the first prompt.

- [ ] Windows 10 or 11, or macOS on Apple Silicon. This lab runs on both. Windows is required for Labs 1, 3, and 4.
- [ ] You can install software on this machine.
- [ ] [Rayfin Fabricator](https://github.com/spatney/rayfin-fabricator/releases/latest) is installed. Section 2 is the install.
- [ ] GitHub Copilot is connected in Fabricator. A Microsoft 365 Copilot license does not take the place of GitHub Copilot. If Copilot sign-in is blocked, ask the instructor before you switch to your own model.
- [ ] Node.js 22.12 or later, npm, and Git are installed. Fabricator can install them in setup. Check Node with `node -v`.
- [ ] This repo is cloned, so you can reach `lab2/assets/` and `lab2/data/`. If you cloned it for Lab 1, use the same clone. Labs 3 and 4 need a Git clone, ideally at `C:\repos\data-conference`.
- [ ] GitHub CLI is optional. You do not need it for the card.
- [ ] Azure sign-in is optional for the timed lab. You need it later for the app gallery, for migrating a Power BI report, and for the publish stretch goal.

> **Note:**
> Fabricator is a personal open source project by Sachin Patney. It is not an official Microsoft product. It is not affiliated with, endorsed by, sponsored by, or supported by Microsoft. The install guide is at [spatney.github.io/rayfin-fabricator](https://spatney.github.io/rayfin-fabricator/docs/start/install).

## 2. Install and set up Fabricator

Skip this section if Fabricator is already installed and setup already passed. Open the app and go to section 3.

Fabricator is a desktop workbench for Rayfin (Fabric Apps) apps. Chat, preview, and publish sit in one window. The preview runs on your computer, on the local backend that ships with Fabricator (`rayfin-local`). Nothing in this lab has to be published for the card to work.

1. Open the latest release: [github.com/spatney/rayfin-fabricator/releases/latest](https://github.com/spatney/rayfin-fabricator/releases/latest).
2. On Windows 10 or 11, download the x64 setup exe. The installer is per user, not machine-wide. On the 27 November 2026 release the file is `Rayfin.Fabricator_1.67.2_x64-setup.exe`. If a newer release is at the top of that page, use that Windows setup exe.
3. On macOS Apple Silicon, download the aarch64 DMG. On that same release the file is `Rayfin.Fabricator_1.67.2_aarch64.dmg`. Use the newer DMG if the latest release has moved on.
4. Run the installer. On macOS, open the DMG and drag Rayfin Fabricator into Applications.

<!-- Screenshot: Fabricator latest GitHub release, Windows setup exe and Apple Silicon DMG -->

> **Note:**
> Windows SmartScreen may warn on a new release. Choose **More info**, then **Run anyway**. When the installer is signed, the publisher is Sachin Patney. SmartScreen can still warn.

> **Note:**
> If macOS says the app is damaged or cannot be opened, the download was quarantined. In Terminal, run `xattr -dr com.apple.quarantine "/Applications/Rayfin Fabricator.app"` once, then open the app again.

On first launch, Fabricator opens setup. Work down the page, then choose **Enter Fabricator**.

1. **Connect GitHub Copilot.** This step is required for the workshop. Choose **Sign in** and finish the browser or device-code steps. The account is the one that holds Copilot Pro or Pro+.
2. **Install the tools.** Required: Node.js 22.12 or later (runs the app on this computer), npm (fetches packages), and Git (History is git). GitHub CLI (`gh`) is optional. **Local backend: rayfin-local** comes with Fabricator. There is nothing to install for it. Choose **Install** on a missing row, or **Install all**. On Windows, Fabricator tries `winget`. On macOS, it tries Homebrew. If that cannot run, use **Get it** and install from the tool's own page. If setup asks you to restart, restart, then choose **Re-check**.
3. **Sign in to Azure.** This step is marked optional. Skip it until you want the app gallery, a Power BI report migration, or Publish. The card preview does not need Azure.

You can bring your own model instead of Copilot: in step 1, choose **Use your own models instead**, then add OpenRouter, Ollama on this computer, or another server with an OpenAI compatible API. Do that only if the instructor says Copilot is not available. Chat and the Advisor then run on that model.

<!-- Screenshot: Fabricator setup, Copilot connected, Node.js, npm, and Git checked -->

What you can do in the window, once a project is open:

- Chat to build, pick a model, and attach files or images. You can also mention a file with `@`.
- Watch a live preview. The app runs on this computer through `rayfin-local`.
- Point and Edit: click part of the preview, or mark up a screenshot, and ask for that change.
- Code and History: every successful turn that changes the app is saved as a version. You can read the diff.
- Terminal, if you want a shell in the project. You do not need it today.
- Advisor: grades app health and suggests fixes. Section 7 uses it.
- A security check, for a project or app file someone else sent you. Not this lab.
- MCP servers, skills, and secrets, from Plugins and from Code. Not this lab.
- The app gallery, and Publish to Microsoft Fabric. Both want an Azure sign-in. Publishing is a stretch goal.

<!-- Screenshot: Fabricator Home after Enter Fabricator -->

## 3. Create the project

1. On Home, select **New project**.
2. Project name: `Session Takeaway Card Maker`.
3. Select **Create project**.

A new project starts from the Rayfin Universal App template. There is no template picker. Fabricator installs the project, starts git history, and opens the Build view with chat ready. The preview on the right is the template app, running on this computer. That is expected. You have not described the card yet.

Do not send a prompt yet. Copy the pictures in first. A prompt sent before the agent can see the four files tends to invent a gradient.

Copy these five files from `lab2/assets/` into the project folder, in a folder named `public/card-styles/`:

- `style-dark-conference.jpg`
- `style-clean-light.jpg`
- `style-bold-quote.jpg`
- `style-prague-evening.jpg`
- `styles.json`

The project folder is the one Fabricator just created. If you cannot find it yet, attach those five files in the chat instead. The starter prompt tells the agent to save them into `public/card-styles/`. Copying them onto disk is what makes the preview and the PNG load the photos. Attaching them lets the agent see the art. Do both when you can.

> **Note:**
> You can attach images to the chat so the agent can use them. Drag the files onto the chat bar, or use the attach control. An attachment is not a substitute for the copy in `public/card-styles/` once the app is running.

<!-- Screenshot: New project dialog, name Session Takeaway Card Maker, chat still empty -->

<!-- Screenshot: public/card-styles with the four jpg files and styles.json -->

## 4. Easy win: build the card

Budget about 10 to 15 minutes for this section. Write the spec first, then send the build prompt. Paste the spec into a local note, or paste it as the first chat message and wait. Then paste the starter prompt as the next message.

Read the spec once and change the last line if you want a different out-of-scope boundary. A spec you have actually looked at is the point of the step.

```text
App: Session Takeaway Card Maker
User: an attendee who just left a talk at Power Conference 2026 in Prague and wants a card to post on LinkedIn or X
Job: type a session title, a speaker name, and three takeaways, preview a branded card, and export a PNG
Data: what the attendee types. One example only, so the preview is not blank. No session catalog in this pass.
Styles: the four files style-dark-conference.jpg (Dark Conference), style-clean-light.jpg (Clean Light), style-bold-quote.jpg (Bold Quote), and style-prague-evening.jpg (Prague Evening), plus styles.json for text color and the safe text area. They live in lab2/assets/ or in public/card-styles/.
Export: a PNG at LinkedIn 1200x627 or Square 1080x1080, drawn on an HTML Canvas at that exact size.
Out of scope: a database, a backend, a session picker, a headshot, a caption, and publishing.
```

**Why this spec works**

The first lines name the app and the attendee, so the agent builds a card for someone posting about a talk, not a conference website. The data line allows one example and blocks a made-up session catalog. Naming `style-dark-conference.jpg`, `style-clean-light.jpg`, `style-bold-quote.jpg`, `style-prague-evening.jpg`, and `styles.json` is the contract for the art. Naming those exact files stops the agent from inventing its own backgrounds or using placeholders. The out-of-scope line keeps the database, the session picker, and publishing out of the first pass. Change that last line if you want a different boundary, then leave the rest.

> **Note:**
> The out-of-scope line is doing real work. The Universal App template can tempt the agent into a data model. This card does not need one. You can add a session picker as a stretch goal after the PNG export is the right size.

When the spec is written and the five files are copied or attached, paste this starter prompt.

```text
Build a Session Takeaway Card Maker for Power Conference 2026.

Outcome: an attendee types a session title, a speaker name, and three takeaway bullets, sees a branded card, and downloads a PNG they can post on LinkedIn or X.

Users: one attendee on their own laptop, during a 30 minute lab. This is a static page. It is not an admin tool and not a site for the whole conference.

Data: only what the attendee types into the form. Prefill one example so the preview is not blank, and no other sample data:
- Title: Get your MCP and Skills.md here - Agentic Development to the MAX
- Speaker: Mike Carlo
- Takeaway 1: Write the outcome, the user, and the data in the first prompt.
- Takeaway 2: Build a small first version, then change one thing at a time.
- Takeaway 3: Point at the screen when a visual change is hard to describe.
Do not invent more sessions, speakers, cards, or quotes. The attendee replaces the example.

Background images: use these files as the backgrounds of the shareable card, and no other art. Do not invent a gradient, a solid fill, a placeholder, or a stock photo.
- style-dark-conference.jpg (Dark Conference)
- style-clean-light.jpg (Clean Light)
- style-bold-quote.jpg (Bold Quote)
- style-prague-evening.jpg (Prague Evening)
Look in public/card-styles/ first. If I attached them, or they are still in lab2/assets/ of the workshop repo, use the copy you can read and save all four jpg files plus styles.json into public/card-styles/. Tell me the path you used.

styles.json sits next to the images. Read textColor, accentColor, and safeTextArea from that file for the selected style. Percents are of the card, origin at the top left. The description in the file says where the quiet part of the picture is. For Dark Conference, anchor the cover crop to the left.

Draw each image as a full-bleed cover-fit background behind the text. The photo fills the whole card, cropped, with no letterbox and no border. Do that in the live preview and in the exported PNG, using the same crop. The source images are 1280 by 720 (16:9). Cover-crop them for both export sizes. The images contain no words. Do not bake title text into a replacement image.

First pass, keep it simple. One page. Do not add a database, a backend, sign-in, a Rayfin table, a session list, a headshot upload, a caption, or publishing.

Features, as a checklist you can verify:
- A form with session title, speaker name, and exactly three takeaway bullets. Each field has a visible label. Empty bullets are omitted on the card, not shown as blank dots.
- A live preview of the card beside the form, or above it on a narrow window. The preview shows the selected style and the current words.
- An aspect ratio toggle: LinkedIn 1200x627, or Square 1080x1080. Switching it updates the preview.
- A style picker with the four names above. Choosing one swaps the background file and applies that style's textColor, accentColor, and safeTextArea.
- Words sit inside the safe text area, in textColor, with readable contrast. Use accentColor for the bullet marks only. A long title wraps inside the safe area and is not clipped.
- One Export PNG button. Draw the card on an HTML Canvas at the exact pixel size of the selected ratio, then download that canvas. The PNG file is 1200 by 627, or 1080 by 1080. It is not a screenshot of the scaled preview. The on-screen preview may scale to fit the window. The file must not.
- Buttons have visible text, not icons alone, so the page works from the keyboard.

Before you write the app, tell me the folder that holds the four jpg files and styles.json, and the canvas width and height for each ratio. Then build the first pass.
```

**Why this prompt works**

It opens with the outcome and the user, so the agent builds a posting card for one attendee. The data block allows one named example and then forbids any other invented sessions, which keeps the turn small. Naming `style-dark-conference.jpg`, `style-clean-light.jpg`, `style-bold-quote.jpg`, and `style-prague-evening.jpg`, and pointing at `styles.json` for text color and the safe text area, stops the agent from inventing its own backgrounds or using placeholders. The draw rules say those files are full-bleed cover-fit backgrounds behind the text, both in the live preview and in the exported PNG, so the download matches the screen. The feature list is a checklist: the form, the ratio toggle, the style picker, wrapping, and an HTML Canvas at 1200 by 627 or 1080 by 1080. "First pass, keep it simple" plus the out-of-scope list keeps a database and a session picker out of this turn. The last paragraph asks the agent to confirm the file path and the canvas size before it builds.

<!-- Screenshot: starter prompt in the chat, the four style images attached or already in public/card-styles -->

## 5. Test the card

1. Send the starter prompt. Wait until the turn finishes. The preview shows your app on this computer.
2. Read what the agent claims it used. You want the four jpg files and `styles.json`, and a canvas of 1200 by 627 or 1080 by 1080. If it describes a gradient, a placeholder image, or a database, stop and send the repair prompt below.
3. If the preview looks stale, use the reload control on the preview.

If a permission prompt appears, allow the tools that read the project and write the app files. Do not paste a token, password, or key into the chat.

<!-- Screenshot: live preview, form on one side, Dark Conference card on the other -->

Run this test. Fix misses with a short follow-up rather than rebuilding from scratch.

1. The form shows session title, speaker name, and three takeaway fields. The only prefilled card is the Mike Carlo example. There is no list of other talks.
2. Replace the title with `Get your MCP and Skills.md here - Agentic Development to the MAX, and the title is long enough that it must wrap`. The title wraps inside the safe text area. It is not cut off and it does not run into the busy part of the picture.
3. All three bullets fit on the card at both ratios. None are clipped. Clear one bullet. That empty line disappears from the card.
4. Dark Conference: the photo is the background, edge to edge. Text is white and sits on the left. It does not sit on the teal and yellow streaks at the bottom right.
5. Clean Light: the photo is the background. Text is dark charcoal and sits in the center, clear of the pastel shapes in the corners.
6. Bold Quote: the photo is the background. Text is white, in the center and on the right, clear of the quote-mark shapes at the top left.
7. Prague Evening: the photo is the background. Text is white in the top part of the sky. It does not cover Charles Bridge or Prague Castle.
8. Select LinkedIn and export. The PNG is 1200 by 627 pixels. On Windows, check **Properties > Details**. On macOS, open the file in Preview and use the inspector. The width and height are the file, not the size it happens to look on screen.
9. Select Square and export. The PNG is 1080 by 1080 pixels.
10. The PNG shows the same words and the same photo as the preview. It is not a flat color and not a different crop.
11. Switch style, export again, and confirm the PNG background is that style's file.
12. Put focus in the title field with the keyboard and reach **Export PNG** without the mouse.

> **Note:**
> The export has to happen in the browser. This lab does not use a backend, a database, or a Fabric connection to make the PNG. If the agent starts adding a table to store cards, tell it to keep the form in the page.

If the size is wrong, or the background is not one of the four photos, send this. Do not rewrite the starter prompt first.

```text
The exported PNG is the wrong size, or the card background is not one of the four photos. Do not rebuild the app from scratch.

Use these files as the full-bleed cover-fit background of the shareable card, in the live preview and in the exported PNG. Do not invent a background or a placeholder.
- style-dark-conference.jpg (Dark Conference)
- style-clean-light.jpg (Clean Light)
- style-bold-quote.jpg (Bold Quote)
- style-prague-evening.jpg (Prague Evening)

Read textColor, accentColor, and safeTextArea from styles.json next to those files (public/card-styles/ or lab2/assets/). Export with an HTML Canvas at the selected size: LinkedIn 1200x627 or Square 1080x1080. The PNG file must be that many pixels, not a screenshot of the scaled preview.
```

**Why this prompt works**

It names the failure and says not to rebuild, so this turn repairs the card you already have. Repeating the four file names keeps the agent on the real backgrounds. `styles.json` is the source for text color and the safe text area. The canvas sizes are restated so the PNG matches the ratio you selected, in the preview and in the file.

<!-- Screenshot: exported PNG, 1200 by 627, photo background full bleed -->

## 6. Change one element with Point and Edit

Point and Edit is how you point at a part of the app instead of describing it in a paragraph. A marked-up screenshot does the same job when the click is ambiguous.

1. In the preview toolbar, turn on **Point and Edit** (the control may be labeled **Point & Edit**).
2. Click the speaker name on the card. A chip for that element shows up in the chat.
3. If the click is ambiguous, clip a screenshot of the card and mark the speaker name. Attach that picture. You can attach images to the chat. The agent can see the mark.
4. Paste the prompt below and send it. Wait for the turn to finish.
5. Check the speaker name. It is on its own line under the title, smaller than the title, and still inside the safe text area. The four photo backgrounds are still the backgrounds. Export once and confirm the PNG matches.

<!-- Screenshot: Point and Edit, speaker name on the card selected, chip in the chat -->

```text
The element I selected is the speaker name on the card. Put the speaker name on its own line under the title. Make it smaller than the title. Keep it inside the safe text area from styles.json for the selected style. Do not change the form fields.

Keep these files as the full-bleed cover-fit background behind the text, in the live preview and in the exported PNG. Do not replace them with a new background.
- style-dark-conference.jpg (Dark Conference)
- style-clean-light.jpg (Clean Light)
- style-bold-quote.jpg (Bold Quote)
- style-prague-evening.jpg (Prague Evening)

Read textColor, accentColor, and safeTextArea from styles.json. Leave Export PNG on an HTML Canvas at 1200x627 or 1080x1080.
```

**Why this prompt works**

Point and Edit already shows which element you mean, so the prompt does not redescribe the whole layout. It asks for one change: the speaker name on its own line, smaller, still inside the safe text area. Repeating the four file names and `styles.json` keeps the agent on the real backgrounds while it edits that line. The last sentence keeps the canvas export at the real pixel size, in the preview and in the PNG.

## 7. Read Code and History, then the Advisor

History is the check that your two turns were saved. The Advisor is the check that something in the project is worth a second look. You do not have to fix the finding during the 30 minutes.

1. In the app bar, select **Code**.
2. Select **History**.
3. Find at least two versions. One should match the starter prompt. One should match the Point and Edit prompt. Open each and read which files changed. Fabricator names a version after the request, and it only adds one when the turn changed the app.
4. If you only see one version, send the one-line label prompt below, wait until it finishes, and look again. You now have a second version. Change the label back if you want.
5. Open the **Advisor** tab. Read the letter grade and one finding. Read **Why it matters** on that finding. Quick checks run on their own and do not spend a Copilot request. If the list is empty, use the refresh control. Run a deep review only if you still have time. A deep review uses Copilot and is read-only.
6. Leave the finding as it is unless the fix is obvious and you are ahead. **Fix with Copilot** sends it back to chat. That is optional.

One-line label prompt, for step 4:

```text
Change the Export PNG button label to Download PNG. Change nothing else.
```

**Why this prompt works**

It is the smallest change that still edits a file, so Fabricator saves a new version you can compare in History. "Change nothing else" keeps the diff to one line.

<!-- Screenshot: Code, History, at least two versions -->

<!-- Screenshot: Advisor, one finding expanded, Why it matters visible -->

## 8. Done when

You are done when every line below is true. Stretch goals are not required.

- [ ] The app runs in the Fabricator preview on this computer.
- [ ] The form takes a session title, a speaker name, and three takeaway bullets.
- [ ] The live preview shows a card on one of the four photo backgrounds.
- [ ] You can switch LinkedIn (1200 by 627) and Square (1080 by 1080).
- [ ] Text is readable on each style you tried, inside the safe area from `styles.json`.
- [ ] Export downloads a PNG at the exact pixel size of the selected ratio.
- [ ] The PNG uses the same photo and the same words as the preview.
- [ ] The app has no backend and no database for the card.
- [ ] At least two versions are in **Code > History**.
- [ ] You opened the Advisor and read one finding.

## Stretch goals

Do these only after section 8 is true. Each one is a new prompt. Keep the four photo backgrounds and the PNG export working.

### Accent color and a speaker headshot

```text
Add two optional controls to the card you already built. Do not rebuild the app.

1. An accent color control. Default it to accentColor from styles.json for the selected style. Use the chosen color for the bullet marks only. Leave the words in textColor from styles.json so contrast stays readable. Do not use this color as the card background.

2. An optional speaker headshot. The attendee can choose a file or drag and drop an image onto the form. Draw it on the card inside the safe text area, and do not cover the title or the bullets. If they do not add a photo, show the card without a headshot. Do not fetch a random avatar and do not invent a face.

Keep these files as the full-bleed cover-fit background behind the text, in the live preview and in the exported PNG:
- style-dark-conference.jpg (Dark Conference)
- style-clean-light.jpg (Clean Light)
- style-bold-quote.jpg (Bold Quote)
- style-prague-evening.jpg (Prague Evening)

Read textColor and safeTextArea from styles.json (public/card-styles/ or lab2/assets/). Export PNG stays an HTML Canvas at 1200x627 or 1080x1080, and the headshot must appear in that PNG when one is set. No backend and no database.
```

**Why this prompt works**

It adds two controls to the app you already have, and it says not to rebuild. The accent stays on the bullet marks so a custom color cannot wipe out `textColor` or replace the photo. The headshot is optional, local, and forbidden from inventing a face. Repeating the four file names and `styles.json` keeps the agent on the real backgrounds. The canvas line keeps the export at the real pixel size, with the same full-bleed cover-fit in the preview and in the PNG.

### Pick a session instead of typing the title

Copy `lab2/data/sessions.json` and `lab2/data/speakers.json` into the project, or attach them in the chat. Then send:

```text
Add a session picker to the card you already built. Do not rebuild the app.

Load lab2/data/sessions.json and lab2/data/speakers.json. Copy them into the project if they are only attached. sessions.json has 34 sessions. Identity is session_id. Each session has title and a speakers array of name, tagline, bio, and photo_url. speakers.json is 36 speakers with name, tagline, bio, photo_url, and session_ids. Some bios are empty. Do not invent a bio.

The attendee picks one session. Fill the card title from session.title. Fill the speaker name from the session's speakers. If there are several, join the names with a comma and a space. Leave the three takeaway bullets empty for the attendee to type. Do not write takeaways from the description.

Do not add the other sessions as extra cards. One card, the one they picked. Keep the form so they can still type over the title and the speaker.

Keep these files as the full-bleed cover-fit background behind the text, in the live preview and in the exported PNG. Do not invent a background.
- style-dark-conference.jpg (Dark Conference)
- style-clean-light.jpg (Clean Light)
- style-bold-quote.jpg (Bold Quote)
- style-prague-evening.jpg (Prague Evening)

Read textColor, accentColor, and safeTextArea from styles.json. Export PNG stays an HTML Canvas at 1200x627 or 1080x1080. No backend and no database. Read the JSON in the page.
```

**Why this prompt works**

It points at `lab2/data/sessions.json` and `lab2/data/speakers.json` and names the fields, so the picker uses the real program instead of a made-up list. Title and speaker come from the selected session. The bullets stay empty so the agent does not invent takeaways from the description. One card, not 34 cards, keeps the first build intact. Repeating the four file names and `styles.json` keeps the agent on the real backgrounds while it adds the picker. The export line keeps the PNG on an HTML Canvas at the exact size, with those photos full-bleed and cover-fit in the preview and in the file.

Retest: pick `Get your MCP and Skills.md here - Agentic Development to the MAX`. The title and the speaker Mike Carlo fill in. The three bullets do not fill themselves in. Pick a session with two speakers and confirm both names show. Export once and confirm the size is still exact.

### A caption you can paste

```text
Add a post caption next to the card you already built. Do not rebuild the app.

The caption is ready to paste on LinkedIn or X. Build it only from the current title, speaker name, and the three takeaways. Include the hashtag #PowerConference2026. Do not invent extra claims, quotes, or hashtags.

A toggle chooses LinkedIn or X. The LinkedIn caption can be a short paragraph. The X caption must fit in 280 characters. If it does not fit, shorten the takeaways in the caption only. Do not change the card.

Put a Copy Post button next to Download PNG. Copy Post copies the current caption to the clipboard and tells the attendee that it copied. Download PNG still exports the card.

Keep these files as the full-bleed cover-fit background behind the text, in the live preview and in the exported PNG:
- style-dark-conference.jpg (Dark Conference)
- style-clean-light.jpg (Clean Light)
- style-bold-quote.jpg (Bold Quote)
- style-prague-evening.jpg (Prague Evening)

Read textColor, accentColor, and safeTextArea from styles.json. The PNG is still an HTML Canvas at 1200x627 or 1080x1080. No backend and no database.
```

**Why this prompt works**

The caption is limited to the words already on the card, plus one hashtag, so the agent does not invent a post. The LinkedIn and X split is explicit, including the 280 character cap. Copy Post sits next to Download PNG and does not replace the export. Repeating the four file names and `styles.json` keeps the agent on the real backgrounds. The canvas line keeps the same full-bleed cover-fit in the preview and in the PNG.

### Publish to the workshop workspace

Do this only if the instructor has named a Fabric workspace and you are signed in to Azure. The timed lab does not depend on it.

```text
Prepare this app to publish, and do not change the card.

Confirm the card still has no backend and no database. Give the app a one-line description an attendee would understand: a static page that exports a Power Conference 2026 takeaway card as a PNG. Do not add sign-in.

Leave these files as the full-bleed cover-fit background behind the text, in the live preview and in the exported PNG:
- style-dark-conference.jpg (Dark Conference)
- style-clean-light.jpg (Clean Light)
- style-bold-quote.jpg (Bold Quote)
- style-prague-evening.jpg (Prague Evening)

Read textColor, accentColor, and safeTextArea from styles.json. Leave Export PNG on an HTML Canvas at 1200x627 or 1080x1080.
```

**Why this prompt works**

It asks for a description and a check that the app is still static, which is what you want before Publish. It tells the agent not to change the card and not to add sign-in. Repeating the four file names and `styles.json` keeps the agent on the real backgrounds while it prepares the publish. The canvas line keeps the PNG at the real pixel size.

Then publish:

1. Sign in to Azure if you skipped it in section 2. Fabricator asks you to sign in to Fabric when you publish.
2. Select **Publish** and choose the workshop workspace on Fabric capacity that the instructor named.
3. Open the link it gives you. Export one card. Send the link to a neighbor and ask them to export one card too.

> **Note:**
> Publishing uses the instructor's Fabric workspace. A neighbor may need access to that workspace before the link opens. The PNG export itself does not need the publish. If publish fails, you are still done with section 8.

<!-- Screenshot: Publish dialog, workshop workspace selected -->

## Bonus hard mode

Do this only after the stretch goals you care about are working. This one is larger than the timed lab.

```text
Add a multi-slide carousel export and saved drafts to the card you already built. Do not remove the single-card Download PNG.

Carousel: a ZIP of numbered PNG slides for a LinkedIn carousel, each 1080 by 1080, drawn on an HTML Canvas at that exact size. The zip contains:
- 01-cover.png with the session title, the speaker name, and the words Power Conference 2026, Prague
- one slide per takeaway that has text, in order: 02, 03, and 04, each with that one takeaway large, plus the title
- a closing slide with the speaker name, Power Conference 2026, and #PowerConference2026
Skip empty takeaways and number the files in order. Do not invent a takeaway to fill a slide.

Every slide uses the selected style's image as a full-bleed cover-fit background behind the text, same crop rules as the single card. Use these files and no other art:
- style-dark-conference.jpg (Dark Conference)
- style-clean-light.jpg (Clean Light)
- style-bold-quote.jpg (Bold Quote)
- style-prague-evening.jpg (Prague Evening)

Read textColor, accentColor, and safeTextArea from styles.json. Keep each slide's words inside the safe text area. The single-card PNG (1200x627 or 1080x1080) still works.

Drafts: save the current title, speaker, three bullets, style id, and aspect ratio in local storage on this computer. The attendee can save a draft, see a short list, and load one back into the form. No account, no backend, and no database.
```

**Why this prompt works**

It defines the zip as numbered slides with a fixed job for each one, so the agent does not invent extra slides or extra takeaways. The pixel size is 1080 by 1080 on a canvas, which keeps the carousel as real PNG files rather than screenshots. Repeating the four file names and `styles.json` keeps the agent on the real backgrounds. Every slide uses those files as a full-bleed cover-fit background, in the preview and in the exported PNGs. Drafts are local storage only, which matches the rule that this app has no backend. The single-card download stays, so the first export still works.

<!-- Screenshot: five carousel slides using one photo background, plus a saved draft in the list -->

## If something fails

- **SmartScreen blocks the installer.** **More info**, then **Run anyway**. See section 2.
- **macOS says the app is damaged.** Run the `xattr` command in section 2 once, then open Fabricator again.
- **Setup says Node.js is missing or too old.** You need 22.12 or later. Use **Install** in setup, or install Node.js yourself, then **Re-check**. npm is installed with Node.js. Git is required for History.
- **Copilot sign-in fails.** Finish the device code in the browser with the GitHub account that holds Copilot. A Microsoft 365 Copilot license is not enough. Ask the instructor before you switch to your own model.
- **The preview never loads.** `rayfin-local` may be blocked on a managed PC. Read the message in Fabricator. The install guide links to the page for a blocked local backend. You can still read the project files under **Code**.
- **The agent invented a gradient or a placeholder background.** The four jpg files are not in the project, or the prompt was sent before the copy. Copy them into `public/card-styles/` and send the repair prompt in section 5.
- **The PNG is the wrong size, or it is blurry.** The agent captured the scaled preview. Send the repair prompt in section 5. The canvas itself has to be 1200 by 627 or 1080 by 1080.
- **Text is unreadable on a style.** Tell the agent to use `textColor` and `safeTextArea` from `styles.json` for that style. Dark Conference text stays on the left. Prague Evening text stays in the sky.
- **The agent added a database or asked you to publish before the card works.** Tell it to drop the data model for this app and keep the form in the page. Export must work with no Fabric connection.
- **History shows one version.** The second turn did not change files, or it failed. Send the one-line label prompt in section 7.
- **Publish fails.** Azure or Fabric sign-in is missing, or the workspace is not the one the instructor named. The local PNG export is still the goal of the timed lab.

## Next lab

[Lab 3: MCP servers to shape the model](../lab3/README.md) moves from apps to semantic models. You leave Fabricator for VS Code with GitHub Copilot Chat in Agent mode, and you add MCP servers and skills to the agent.

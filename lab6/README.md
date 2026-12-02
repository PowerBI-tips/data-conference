# Lab 6: IBCS Trainer game

Your agent takes a Rayfin game template, makes it run on your laptop with no Fabric connection, teaches it a new IBCS rule, and adds game features.

## Goal

Lab 6: IBCS Trainer game.

Task: You and your agent turn the IBCS Trainer Rayfin template into a game that runs fully offline, then make it your own.

Flow: Create from template, then Play a round, then Read the code, then Run local only, then Add a rule, then Add game features.

**Goal:** Use your agent to understand a real Rayfin template, cut it loose from Fabric so it runs on your laptop, and add a new IBCS rule and new game features without any database or API calls.

**Builds on:** Lab 5 (the same `npm create` scaffold, the `AGENTS.md` and Rayfin skill files, and a read-first prompt before any edit) and Lab 2 (a PNG drawn on a canvas at an exact size, which comes back in a stretch goal).

**New in this lab:** reading a template closely enough to find every place it talks to Fabric, then switching that path off with a small, testable change instead of a rewrite.

The template is [IBCS Trainer](https://github.com/microsoft/awesome-rayfin/tree/main/templates/ibcs-trainer) from Microsoft's awesome-rayfin gallery. It is an HTML5 Canvas platformer. You play a data analyst. Each level teaches one IBCS chart rule: you stomp the bad chart and collect the good one. Out of the box, the React host app signs you in with Fabric and saves each run to a `GameStats` table in Fabric. In this lab, the agent swaps that for a local sign-in and a browser `localStorage` store.

When the lab is done, an attendee can:

- Create the IBCS Trainer project from the gallery with one `npm create` command.
- Play the game and name the IBCS rule each level teaches.
- Explain how the game, the React host, and the Rayfin data client fit together.
- Run the full app with `npm run dev:local`, with no Fabric sign-in, no workspace, and no backend.
- See a finished run saved in the browser and the header show "Run saved".
- Play a new level 10 that teaches a rule you added.
- Show a scoring change you asked for.

## Time and pace

This lab is the hands-on part of Block 7 (16:00 to 17:00) on Wednesday 2 December 2026, and it is the last lab of the day. Lab time in the room is 16:30 to 17:00 (30 minutes). The whole lab, stretch goals included, takes 60 to 90 minutes. That is more than the room slot on purpose. In the room, do what fits in the 30 minutes. Everything after that is extra, for people who finish early or want to keep going at home. Everything in this lab runs in your browser. There is no Fabric workspace, no database, and no Power BI API call.

Suggested pace:

- Minutes 0 to 10: sections 1 and 2. Node is checked and the IBCS Trainer project is created. No prompt yet.
- Minutes 10 to 20: section 3. You play the game file on its own and learn the rules it teaches.
- Minutes 20 to 30: section 4. The agent explains the codebase. Nothing changed.
- Minutes 30 to 45: section 5. The agent makes the full app run locally, and a finished run is saved in your browser.
- Minutes 45 to 60: sections 6 and 7. A new IBCS rule as level 10, then a scoring change.
- Minutes 60 to 90: sections 8 and 9, then stretch goals.
- If you are behind at minute 40: copy the files from `lab6/reference/local-mode/` (see section 5), then go straight to section 6.

> **Note:**
> IBCS stands for International Business Communication Standards. It is a set of rules for clear business charts and reports: actuals are solid, plan is outlined, forecast is hatched, previous year is light grey, no pie charts, and no axis breaks. You will see all of these in the game. Read more at [ibcs.com](https://www.ibcs.com/).

> **Note:**
> Keep the agent away from Fabric for the whole lab. Every prompt below says "no Fabric data service, no API calls". If the agent suggests `rayfin up`, `npm run dev`, or a Rayfin table, say no and point it back at the prompt.

## Files in this folder

| File | What it is |
| --- | --- |
| `lab6/assets/ibcs-title-screen.png` | The title screen, so you know the game loaded. |
| `lab6/assets/ibcs-level-1.png` | Level 1 in play. The rule banner says no pie charts. |
| `lab6/assets/ibcs-level-10-new-rule.png` | What level 10 looks like after section 6. Horizontal bars to stomp, columns to collect. |
| `lab6/reference/local-mode/` | The finished local only change from section 5. Copy it in if you fall behind. |

## How the template is built

Read this once before you start. It is the map for every prompt in this lab.

| Part | File | What it does | Talks to Fabric? |
| --- | --- | --- | --- |
| The game | `public/game/ibcs_trainer.html` | One HTML file, about 1,700 lines. Canvas drawing, levels, rules, scoring, sound, and input. | No. It makes no network calls at all. |
| Levels | `LEVELS` in the game file | 16 level configs: form, theme, enemy count, enemy speed (`eSpd`), boss hit points, water and lava. | No |
| Rules | `IBCS_RULES` and `RULE_LEARNED` in the game file | One rule per level: `enemyKind` is the bad chart to stomp, `good` is the right chart to collect, `slogan` is the banner. Levels 10 to 16 reuse rules 1 to 9 through `ibcsRule()`. | No |
| Chart pictures | `drawChartGlyph()` in the game file | Draws each chart kind: `pie`, `bar`, `column`, `barSolid`, `barOutline`, `barHatched`, `barLight`, `barDark`, `bigNumber`, `deviation`, `meceGood`, `meceBad`, `clutter`, `clean`, `axisBreak`, `axisFull`, `colorful`, `mono`. | No |
| Stats | `stats` object in the game file | Counts score, deaths, coins, jumps, and level. `stats.publish()` sends the run to the parent window with `postMessage` and type `rayfin-game-stats`. | No |
| Host page | `src/pages/GamePage.tsx` | Shows the game in an `<iframe>`, listens for `rayfin-game-stats`, and calls `client.data.GameStats.create(...)`. | **Yes**, through the Rayfin data client. |
| Sign-in | `src/services/bootstrap.ts`, `MockAuthService.ts`, `RayfinAuthService.ts` | Picks a sign-in service from `VITE_RAYFIN_API_URL`. Fabric for a real URL. `MockAuthService` for localhost, which still calls a local Rayfin backend on port 5168. | **Yes**, or a local backend. |
| Data model | `rayfin/data/GameStats.ts`, `rayfin/data/schema.ts` | The `GameStats` entity, one row per run, scoped to the signed-in user. | **Yes**, it becomes a Fabric table. |
| Service config | `rayfin/rayfin.yml` | Turns on `auth`, `data` (mssql), and `staticHosting`. | **Yes** |
| Scripts | `package.json` | `npm run dev` runs `rayfin up` (deploys to Fabric) and then `vite`. | **Yes** |

> **Note:**
> The game file itself has no Fabric code in it. Only the React host around it does. That is why this lab can make the whole app offline with a small change in `src/`, and why every stretch goal can live in the game file alone.

## 1. Before you start

Check every box before you create the project.

- [ ] Windows 10 or 11, or macOS. This lab runs on both.
- [ ] Node.js 22.12 or later and npm. Check with `node -v` and `npm -v` in a new terminal.
  > **Note:** On Windows, you can install Node.js 24 with `winget install -e --id OpenJS.NodeJS.24`. Open a new terminal after it finishes so `node` is on your PATH.
- [ ] VS Code with GitHub Copilot Chat in **Agent** mode, the same setup as Labs 3 to 5. Any coding agent that can read and edit files works.
- [ ] A modern browser: Edge, Chrome, or Firefox.
- [ ] Internet for the `npm create` and `npm install` step only. After that, the lab works offline.
- [ ] A local folder you can write to that OneDrive does not sync, for example `C:\Labs` or `~/Labs`, the same folder you used in Lab 5. Do not create the project inside the `data-conference` repo folder.
- [ ] You do **not** need a Fabric workspace, a Fabric sign-in, Docker, or a Power BI license for this lab.

## 2. Create the project from the template

1. Open a terminal in the folder you picked, for example `C:\Labs`.
2. Run this command. It downloads the awesome-rayfin gallery, picks the IBCS Trainer template, copies it into a new `ibcs-trainer` folder, and runs `npm install`.

    ```bash
    npm create @microsoft/rayfin@latest -- ibcs-trainer --template https://github.com/microsoft/awesome-rayfin --template-name "IBCS Trainer"
    ```

3. Wait for "Project created successfully!". It takes about a minute. It does not ask you to sign in.
4. The tool prints "Next steps: cd ibcs-trainer, npx rayfin dev". Run only the `cd`. Do not run `npx rayfin dev` or `npm run dev`.

    ```bash
    cd ibcs-trainer
    ```

5. Open the folder in VS Code.

    ```bash
    code .
    ```

6. Commit the starting point so you can see and undo every change the agent makes.

    ```bash
    git init
    git add .
    git commit -m "IBCS Trainer from template"
    ```

> **Note:**
> `npm run dev` in this template is `rayfin up --exclude-services staticHosting && vite`. The first half deploys to Fabric. Without a workspace it stops with "No workspace targeting context". That is expected. Section 5 adds a `dev:local` script that skips Fabric.

> **Note:**
> The project ships its own agent context: `AGENTS.md`, a `rayfin` skill in `.agents/skills/`, and a `rayfin` MCP server in `.mcp.json`. These are the same kind of files you checked in Lab 5 section 4. You do not need the MCP server for this lab, because nothing here deploys to Fabric. It is fine if your agent loads it.

**Check:** the `ibcs-trainer` folder has `public/game/ibcs_trainer.html`, `src/pages/GamePage.tsx`, `rayfin/data/GameStats.ts`, and a `node_modules` folder.

## 3. Play the game on its own and learn the rules

The game file runs without the React host, so you can play it before any change.

1. In the VS Code terminal, start Vite on its own. Use `npx vite`, not `npm run dev`, so the Fabric step is skipped.

    ```bash
    npx vite
    ```

2. Open http://localhost:5173/game/ibcs_trainer.html in your browser. You see the title screen from `lab6/assets/ibcs-title-screen.png`.
3. Click the game, type your name, and press Enter.
4. Play level 1. Controls:

    | Key | Action |
    | --- | --- |
    | Arrow keys or A and D | Move |
    | Space, Up, or W | Jump |
    | F | Attack |
    | G | Guitar attack, for the boss |
    | X | Fly, when your form can fly |
    | R | Switch form |

5. Read the green banner at the top. Level 1 says no pie charts: stomp the round pie monsters by jumping on them, and walk into the column chart cards to collect them. Touching a pie from the side costs a heart. You have three hearts.
6. Reach the flag at the end. The level complete screen shows the rule you mastered.
7. Use the built-in test keys to see more rules without playing every level:
    - Press **L**, then type a level number, for example `5`, then Enter. The game jumps to that level and keeps your score.
    - Type **leben** while playing to refill your hearts.
8. Fill in this table as you go. You need it for section 6.

    | Level | Stomp (bad) | Collect (good) | Rule |
    | --- | --- | --- | --- |
    | 1 | Pie | Column | No pie charts. Use columns or bars. |
    | 2 | Outlined bar | Solid bar | Actual values are solid. |
    | 3 | Solid bar | Outlined bar | Plan values are outlined. |
    | 4 | Solid bar | Hatched bar | Forecast is hatched. |
    | 5 | Dark bar | Light grey bar | Previous year is light grey. |
    | 6 | Big number | Deviation bars | Show deviations, not plain big numbers. |
    | 7 | Overlapping split | Clean split | Make it MECE. |
    | 8 | Cluttered chart | Clean chart | Simplify. Cut the clutter. |
    | 9 | Broken axis | Full axis | No axis breaks. Start at zero. |
    | 10 to 16 | | | Reuse rules 1 to 9. |

9. Leave Vite running.

Now open http://localhost:5173/ (the host app, not the game file). You get the sign-in page. Click **Sign in with Microsoft**. You stay on the sign-in page, because `MockAuthService` tries to reach a local Rayfin backend on port 5168 that is not running, so you never get to the game. That is the problem section 5 fixes.

> **Note:**
> When a run ends (game over or a win at level 16), the game writes the run JSON in small grey text at the bottom left. That JSON is exactly what `stats.publish()` sends to the host. Look for fields like `score`, `level_reached`, and `deaths_total`.

**Check:** you finished at least level 1, you can name three rules from the table, and you saw the host app sign-in fail.

## 4. Have the agent explain the codebase

Ask for an explanation first, with no edits. You learn the code, and you see whether the agent read the real files before you let it change anything.

Open Copilot Chat in **Agent** mode in the `ibcs-trainer` folder and send this prompt.

```text
Explain this project to me. Do not edit, create, or delete any files, and do not run npm run dev, rayfin up, or any Rayfin CLI command.

Read these files first: AGENTS.md, package.json, rayfin/rayfin.yml, rayfin/data/GameStats.ts, rayfin/data/schema.ts, src/main.tsx, src/App.tsx, src/pages/GamePage.tsx, src/services/bootstrap.ts, src/services/MockAuthService.ts, src/services/RayfinAuthService.ts, src/services/rayfinClient.ts, and public/game/ibcs_trainer.html.

Then answer, citing the file and the function or constant name for each answer:
1. How does a finished run travel from the game to storage? Name every hop, from stats.publish() to the Rayfin call.
2. Which files call Fabric or a Rayfin backend, and which files never do?
3. How are levels and IBCS rules defined? Name LEVELS, IBCS_RULES, RULE_LEARNED, and ibcsRule(), and say what happens on levels 10 to 16.
4. Where is the score changed? List each event and its points.
5. Which keys does the game already use, so I do not reuse one?
6. Why does sign-in fail when I run npx vite and open http://localhost:5173/?

Keep it short: one heading per question, no more than six lines each.
```

**Why this prompt works**

"Do not edit" and "do not run rayfin up" keep the first turn read only and away from Fabric. Naming every file makes the agent read the real code instead of guessing from the template name. Asking for the file and function behind each answer lets you check the agent against the "How the template is built" table above. Question 5 matters later: the stretch goals add keys, and the game already uses arrows, A, D, W, Space, F, G, X, R, Q, and L. Question 6 sets up section 5.

Check the answer against what you know:

- [ ] The data path is `stats.publish()`, then `window.parent.postMessage` with type `rayfin-game-stats`, then the `message` listener in `GamePage.tsx`, then `saveRun`, then `getRayfinClient().data.GameStats.create(...)`.
- [ ] It says `public/game/ibcs_trainer.html` makes no network calls.
- [ ] It lists the score events: 100 for a stomped or zapped enemy, 50 for a coin, 75 for a good chart, and 500 for the boss.
- [ ] It explains that `MockAuthService` signs in against a local backend at `http://localhost:5168`.
- [ ] `git status` shows no changes.

If the agent got the data path wrong or edited a file, run `git restore .` and ask it to read `GamePage.tsx` and `bootstrap.ts` again.

## 5. Make the full app run locally

This is the first change. The agent adds a local only mode: a sign-in that lives in the browser and a run store in `localStorage`. The Fabric path stays in the code, switched off.

Send this prompt.

```text
Make this app run fully on my laptop with no Fabric connection. No Fabric data service, no Rayfin backend, no API calls, and no Docker. Do not run npm run dev, rayfin up, or any Rayfin CLI command.

Add a local only mode, switched on by the Vite env var VITE_LOCAL_ONLY=true:
1. src/services/localMode.ts exports isLocalOnly, true when import.meta.env.VITE_LOCAL_ONLY === 'true'.
2. src/services/LocalAuthService.ts implements IAuthService from src/services/IAuthService.ts. fabricAuthEnabled is false. signIn() returns a fixed local user and remembers it in localStorage under the key ibcs-trainer:local-user. getCurrentUser() reads it back. signOut() removes it. initEmbeddedAuth() returns null. No fetch, no network.
3. src/services/localStatsStore.ts exports saveLocalRun(run) and listLocalRuns(). Runs are stored as a JSON array in localStorage under the key ibcs-trainer:runs. Keep the newest 100.
4. In src/services/bootstrap.ts, at the very top of bootstrapAuth(), return new LocalAuthService() when isLocalOnly is true, before initRayfinClient is called.
5. In src/pages/GamePage.tsx, inside saveRun, when isLocalOnly is true call saveLocalRun with the payload plus user_id, set lastScore and saveState to 'saved', and return before getRayfinClient() is called. Keep the existing Rayfin path for when local only mode is off.
6. Add a file .env.offline in the project root with the single line VITE_LOCAL_ONLY=true.
7. Add the script "dev:local": "vite --mode offline" to package.json. Do not change the existing dev script.

Do not change rayfin/data/GameStats.ts, rayfin/rayfin.yml, or public/game/ibcs_trainer.html in this step.

When done, run npx tsc -b and npm test and fix any errors. Then list the files you changed.
```

**Why this prompt works**

The first line states the outcome and draws the boundary: no Fabric data service, no backend, no API calls. The env var keeps the change switchable, so the same project can still deploy to Fabric later with `npm run dev`. Naming each file and each function (`bootstrapAuth`, `saveRun`, `getRayfinClient`) stops the agent from rewriting the whole app. Putting the check before `initRayfinClient` means the Rayfin client is never created in local mode. `vite --mode offline` loads `.env.offline` and, because the script is not named `dev`, npm does not run the `predev` hook. Ending with `tsc` and the test means the agent checks its own work before you run it.

Now run it:

1. Stop the `npx vite` from section 3 with Ctrl+C.
2. Start the local mode.

    ```bash
    npm run dev:local
    ```

3. Vite prints `VITE ... offline ready`. Open http://localhost:5173/.
4. Click **Sign in with Microsoft**. The label is left over from the template. In local mode no Microsoft sign-in happens: you land on the game page right away, with no popup.
5. Play until game over. A quick way: press **L**, type `16`, and walk into the water three times.
6. The header at the top right says "Run saved · score" and your score.
7. Open the browser developer tools (F12), go to **Application** (Edge, Chrome) or **Storage** (Firefox), then **Local storage**, then `http://localhost:5173`. The key `ibcs-trainer:runs` holds your run as JSON.
8. In developer tools, open **Network** and reload. The only requests go to `localhost:5173`, plus Google Fonts from `index.html`. No request goes to Fabric or a Rayfin API.
9. Commit.

    ```bash
    git add .
    git commit -m "Local only mode, no Fabric"
    ```

> **Note:**
> Fallen behind? Copy the files from `lab6/reference/local-mode/` into your project, keeping the same paths: the five files under `src/`, plus `.env.offline` in the project root. Then add the `dev:local` line from `package.json.diff` to your `package.json`. These are the files we tested with this template.

![The game running in the local host app](assets/ibcs-level-1.png)

**Check:** `npm run dev:local` starts, sign-in works with no network, and a finished run appears under `ibcs-trainer:runs`.

## 6. Add a new IBCS rule as level 10

Levels 10 to 16 reuse rules 1 to 9. Give level 10 its own rule. The IBCS rule here: time runs left to right. A time series is shown as columns on a horizontal time axis, and horizontal bars are for structure, like a list of regions. The game can already draw both, as `column` and `bar` in `drawChartGlyph()`, so no new drawing code is needed.

Send this prompt.

```text
Add a new IBCS rule for level 10 in public/game/ibcs_trainer.html. All client side. No Fabric data service, no API calls, no new files.

The rule: time series run left to right. Show time as columns on a horizontal axis. Horizontal bars are for structure, not time.

1. In IBCS_RULES, add key 10 with enemyKind 'bar' (the bad chart to stomp), good 'column' (the right chart to collect), and the slogan "Time runs left to right. Collect the columns, stomp the horizontal bars."
2. In RULE_LEARNED, add key 10: "Time series = columns, time on the horizontal axis".
3. Use the existing 'bar' and 'column' cases in drawChartGlyph(). Do not add new drawing code.
4. Keep ibcsRule() working for levels 11 to 16.
5. Write the new strings with plain punctuation. No em dashes.

Then tell me how ibcsRule() picks the rule for levels 10, 11, and 16 after this change.
```

**Why this prompt works**

The prompt names the exact constants, `IBCS_RULES` and `RULE_LEARNED`, so the change is two lines, not a refactor. It reuses the chart kinds the agent found in section 4, so nothing new has to be drawn. The plain punctuation line keeps the new banner consistent with the workshop style. Asking how `ibcsRule()` picks rules for levels 11 and 16 makes the agent read the fallback and catch a broken cycle before you do.

Test it:

1. The browser reloads the game on save. If not, reload the page.
2. Start a game, press **L**, type `10`, and press Enter.
3. The banner shows your new slogan. Grey card monsters with horizontal bars walk around, and column chart cards are there to collect. Compare with `lab6/assets/ibcs-level-10-new-rule.png`.
4. Stomp a bar, collect a column, and reach the flag. The level complete screen says "Rule mastered: Time series = columns, time on the horizontal axis".
5. Commit.

![Level 10 with the new rule](assets/ibcs-level-10-new-rule.png)

**Check:** level 10 shows your rule, and level 11 still shows a rule from 1 to 9.

## 7. Make the rule worth more in the score

Right now, collecting a good chart is worth 75 points, less than stomping an enemy (100). Make reading the rule the best way to score, and show the player how well they followed it.

Send this prompt.

```text
Change the scoring in public/game/ibcs_trainer.html so following the IBCS rule pays the most. All client side. No Fabric data service, no API calls, localStorage only if something must be remembered, and no new files.

1. In updateGame(), where a chartItems item is collected, give 150 points instead of 75.
2. Count good charts per level: how many were in the level (the chartItems that generateLevel() created) and how many the player collected.
3. On the level complete screen, in drawLevelComplete(), under the score, draw "Good charts: X / Y". If the player collected all of them, add a 300 point "Rule bonus" to the score once and show that line too.
4. Add the total good charts collected to the stats object, reset it in stats.reset(), and include it in stats.toJSON() as good_charts_collected. Do not change rayfin/data/GameStats.ts.

Then list each place the score changes now, with its points.
```

**Why this prompt works**

Each step names the function to change: `updateGame()`, `generateLevel()`, `drawLevelComplete()`, and the `stats` object. That keeps the change small and easy to read in the diff. "Add a bonus once" heads off a common bug, where a bonus inside a drawing function is added every frame. Leaving `GameStats.ts` alone keeps the Fabric data model untouched. The local store from section 5 saves the whole payload, so the new field shows up there anyway. Asking for the list of score events at the end gives you something to check against section 4.

Test it:

1. Reload the game and play level 1. Collect every column card.
2. The level complete screen shows "Good charts: X / X" and the rule bonus.
3. Play level 2 and miss one card on purpose. No bonus.
4. End a run. In local storage, the newest run in `ibcs-trainer:runs` has `good_charts_collected`.
5. Commit.

**Check:** good charts are worth 150, and the level complete screen shows the count.

## 8. Checks

Run these in the terminal in the project folder. All four should pass before you start the stretch goals.

```bash
npx tsc -b
npm test
npm run lint
npx vite build --mode offline
```

Then open the app once more with `npm run dev:local` and check:

- [ ] Sign-in needs no popup and no network.
- [ ] Level 1 shows the no pie charts rule.
- [ ] Level 10 shows your new rule.
- [ ] Good charts are worth 150 points.
- [ ] A finished run is saved under `ibcs-trainer:runs` in local storage.
- [ ] The Network tab shows no call to Fabric, `api.fabric.microsoft.com`, `api.powerbi.com`, or a Rayfin API.
- [ ] `git log` shows one commit per section.

> **Note:**
> `npm run lint` shows one warning in `src/hooks/AuthContext.tsx` about fast refresh. It is in the template as shipped and is not an error.

## 9. Done when

- [ ] The project was created from the awesome-rayfin gallery with `npm create`.
- [ ] You played the game and can name at least three IBCS rules it teaches.
- [ ] The agent explained the data path from `stats.publish()` to storage, with no edits.
- [ ] `npm run dev:local` runs the full app with no Fabric sign-in, no workspace, and no backend.
- [ ] A finished run is saved in browser local storage under `ibcs-trainer:runs`.
- [ ] Level 10 teaches your new rule.
- [ ] Good charts score 150 and the level complete screen shows the count.
- [ ] The four checks in section 8 pass.
- [ ] Every change is a commit you can read with `git log -p`.

## Stretch goals

Pick any of these, in any order. They are all game features, and they all follow the same rule: everything runs in the browser. No Fabric data service, no API calls, no Rayfin table, and `localStorage` only when something has to be remembered. Most live in `public/game/ibcs_trainer.html`. Commit after each one.

Keys already in use: arrows, A, D, W, Space, F, G, X, R, Q, L, and Enter. The stretch goals below use P, M, H, S, 1, 2, and 3 on purpose.

Words in angle brackets in a prompt, such as `<name>` and `<score>`, describe values the game fills in. Leave them as they are when you paste.

### Countdown timer per level

```text
Add a countdown timer to each level in public/game/ibcs_trainer.html. All client side. No Fabric data service, no API calls, localStorage only if something must be remembered, no new files.

1. Each level starts with 90 seconds. Count down by frame time in updateGame(), so it pauses on the level complete and game over screens.
2. Draw the seconds left in drawHUD(), next to the level indicator. Turn it red under 15 seconds.
3. When it reaches 0, the player loses one heart, plays sfxHit(), respawns with respawn(), and the timer resets to 90. If that was the last heart, end the game the same way the other deaths do: state='gameover', stats.finalize(player,false), stats.publish().
4. In completeLevel(), add 5 points per second left and show "Time bonus" on the level complete screen.
5. Reset the timer in loadLevel().
```

**Why this prompt works**

It names the four places a timer touches: `updateGame()` to count, `drawHUD()` to show, `completeLevel()` to reward, and `loadLevel()` to reset. Telling it to end the game the same way other deaths do means the run is still published and saved. Counting in `updateGame()` gives you a pause on the other screens for free.

**Quick check:** the HUD counts down from 90, turns red at 15, and costs a heart at 0. Finishing fast shows a time bonus.

### Earn extra hearts

The game already has hearts: `player.lives` and `player.maxLives` start at 3, and `drawHUD()` draws them. This stretch goal makes them something you earn.

```text
Add earned hearts to public/game/ibcs_trainer.html. All client side. No Fabric data service, no API calls, localStorage only if something must be remembered, no new files.

1. Every 2,000 points, give one extra heart: raise player.lives by 1, and raise player.maxLives too if needed, up to a maximum of 5.
2. Play sfxItem() and show a short "Extra heart!" message for two seconds, the same way cheatMsg and cheatMsgTimer show a message.
3. Track the next threshold so a heart is given once per 2,000 points, also when a boss gives 500 at once.
4. Make sure drawHUD() draws up to 5 hearts without overlapping the score.
5. Reset the threshold in startGame().
```

**Why this prompt works**

Pointing at `player.lives`, `player.maxLives`, and `drawHUD()` builds on the hearts the game already has instead of adding a second system. Reusing the `cheatMsg` pattern for the message keeps the code style. Item 3 heads off the bug where a big score jump skips a threshold or gives two hearts.

**Quick check:** at 2,000 points a fourth heart appears with a message. The HUD never shows more than five.

### Streak multiplier

```text
Add a streak multiplier to public/game/ibcs_trainer.html. All client side. No Fabric data service, no API calls, localStorage only if something must be remembered, no new files.

1. A streak counts correct actions in a row: stomping or zapping an enemy (the bad chart) and collecting a chartItems item (the good chart).
2. The multiplier is x1 for a streak of 0 to 4, x2 from 5, and x3 from 10. Apply it to the points for those actions in updateGame().
3. Getting hit, falling, or touching water or lava resets the streak to 0. Find every place player.lives is lowered and reset it there.
4. Draw "Streak N  xM" in drawHUD(). Flash it gold when the multiplier goes up, and play sfxLevelUp().
5. Add best_streak to the stats object, reset it in stats.reset(), and include it in stats.toJSON().
```

**Why this prompt works**

The streak only counts actions that follow the IBCS rule, so the multiplier rewards reading the chart. "Find every place `player.lives` is lowered" matters because there are five of them in `updateGame()` (enemy, boss, lava, water, and falling), and missing one is the most likely bug. Putting `best_streak` in `toJSON()` means the local store saves it with each run.

**Quick check:** five correct actions in a row show x2. Getting hit drops back to x1. The saved run has `best_streak`.

### Local high-score table

This one lives in the React host, so finish section 5 first.

```text
Add a local high-score table to the host app. All client side. No Fabric data service, no API calls, localStorage only. Do not call getRayfinClient().

1. Create src/components/HighScores.tsx. It reads runs with listLocalRuns() from src/services/localStatsStore.ts and shows the top 10 by score: rank, player_name, score, level_reached, and the date from savedAt.
2. Show it in src/pages/GamePage.tsx to the right of the iframe on a wide window, and below it on a narrow one. Match the dark style of the page with Tailwind classes.
3. Refresh the table after saveRun saves a run, so a new score appears without reloading.
4. Highlight the newest run's row.
5. Add a "Clear scores" button that asks for confirmation and removes the ibcs-trainer:runs key.
6. Only show the table when isLocalOnly is true.
7. Add a Vitest test in src/__tests__/HighScores.test.tsx that puts three runs in localStorage and checks they render in score order.
```

**Why this prompt works**

It reuses `listLocalRuns()` from section 5, so the store stays in one place. Saying "do not call `getRayfinClient()`" and "only when `isLocalOnly`" keeps the Fabric path separate. The test gives you proof that the sort works without playing ten games.

**Quick check:** play two runs. Both appear, best score on top, newest highlighted. `npm test` passes.

### Difficulty levels

```text
Add Easy, Normal, and Hard to public/game/ibcs_trainer.html. All client side. No Fabric data service, no API calls, localStorage only if something must be remembered, no new files.

1. On the title screen in drawTitle(), show "1 Easy   2 Normal   3 Hard" and highlight the current choice. Keys 1, 2, and 3 pick it on the title screen only, so they do not clash with the L level jump.
2. Easy: 5 hearts, enemy speed times 0.7, 30 percent fewer enemies. Normal: today's values. Hard: 2 hearts, enemy speed times 1.3, 30 percent more enemies.
3. Apply speed and enemy count in generateLevel(), where it reads eSpd and enemies from LEVELS. Do not edit the LEVELS array itself.
4. Apply hearts in startGame() by setting player.lives and player.maxLives.
5. Remember the last choice in localStorage under ibcs-trainer:difficulty.
6. Add difficulty to the stats object and to stats.toJSON().
```

**Why this prompt works**

It applies the multipliers in `generateLevel()` and `startGame()` instead of copying `LEVELS` three times, so there is one level list to maintain. Limiting keys 1 to 3 to the title screen avoids a clash with the existing L plus number cheat. Saving the choice in `localStorage` is the one thing worth remembering between visits.

**Quick check:** Easy starts with 5 hearts and slower monsters. Reload the page and the choice is still selected.

### Sound: mute key and rule sounds

The game already makes sound with the Web Audio API: `playTone()` and the `sfx...` functions near the top of the file. This stretch goal adds control and two new sounds.

```text
Improve sound in public/game/ibcs_trainer.html with the Web Audio API it already uses. All client side. No audio files, no Fabric data service, no API calls, localStorage only if something must be remembered, no new files.

1. Press M to mute and unmute. Check the mute flag in playTone(), so every sfx function respects it. Draw a small speaker or "Muted" label in drawHUD().
2. Remember mute in localStorage under ibcs-trainer:muted.
3. Add sfxRight(), a short rising two-note chime, and play it when a chartItems item is collected instead of sfxItem().
4. Add sfxWrong(), a low buzz with a square wave, and play it when the player loses a heart to an enemy, together with sfxHit().
5. Handle M in the existing keydown listener on cv, next to the KeyF and KeyG handling.
```

**Why this prompt works**

Putting the mute check in `playTone()` covers every sound in one place. Naming the keydown listener on `cv` puts the new key next to F and G instead of in a second listener. Telling it to use the existing Web Audio code and no audio files keeps the game a single file that works offline.

**Quick check:** M silences everything and the label shows. Reload and it stays muted. Collecting a good chart plays a new chime.

### Pause and help keys

```text
Add pause and help to public/game/ibcs_trainer.html. All client side. No Fabric data service, no API calls, localStorage only if something must be remembered, no new files.

1. P pauses and resumes while playing. Add a 'paused' value for the state variable. In loop(), when paused, draw the last game frame with drawGame(), a dark overlay, and "Paused. Press P to resume." Do not call updateGame() while paused.
2. H opens a help overlay that pauses the game and lists every rule in RULE_LEARNED with its level number, plus the controls from drawTitle(). H or Escape closes it.
3. Handle both keys in the existing keydown listener on cv.
4. Show "P Pause   H Help" in small text in drawHUD().
5. If you added a countdown timer, it must not run while paused.
```

**Why this prompt works**

A new state value fits how `loop()` already switches between `title`, `playing`, `levelcomplete`, and `gameover`. Skipping `updateGame()` freezes everything at once: enemies, timers, and physics. The help overlay reads `RULE_LEARNED`, so it is a study sheet that updates when you add rules.

**Quick check:** P freezes the game and P resumes it. H lists all rules, including your level 10.

### Results card you can save as a PNG

```text
Add a results card to the game over screen in public/game/ibcs_trainer.html. All client side. No Fabric data service, no API calls, no upload, localStorage only if something must be remembered, no new files.

1. In drawGameOver(), add "S = Save card" next to "R = Restart    Q = Quit".
2. When S is pressed on the game over screen, draw a 1200 by 627 card on an offscreen canvas: "IBCS Trainer", the player name, the score, the level reached, won or game over, and the list of rules mastered from RULE_LEARNED for each level completed.
3. Use the game's dark blue and green colors. Draw small column chart icons with the existing drawChartGlyph() for decoration.
4. Download it as ibcs-trainer-<name>-<score>.png with canvas.toBlob and a temporary link. Do not upload it anywhere.
5. Make sure one press saves one file.
```

**Why this prompt works**

An offscreen canvas at a fixed 1200 by 627 gives you a sharp file at LinkedIn size, the same idea as the Lab 2 card. Reusing `drawChartGlyph()` makes the card look like the game without new art. "Do not upload" and "one press saves one file" block the two things that go wrong: a share API call and a keydown that fires every frame.

**Quick check:** on game over, S downloads one PNG, 1200 by 627, with your name, score, and rules.

### Achievements

```text
Add achievements to public/game/ibcs_trainer.html. All client side. No Fabric data service, no API calls, localStorage only if something must be remembered, no new files.

1. Define an ACHIEVEMENTS list near IBCS_RULES, each with an id, a name, and a description:
   - Pie Slayer: stomp 10 pie charts in one run.
   - Clean Sheet: finish a level without losing a heart.
   - Rule Reader: collect every good chart in a level.
   - Halfway: reach level 8.
   - Time Lord: reach level 10.
   - Champion: win the game.
2. Check them where the event happens, in updateGame(), completeLevel(), and advanceLevel().
3. When one unlocks for the first time, play sfxItem() and show a toast for three seconds: "Achievement: <name>".
4. Store unlocked ids in localStorage under ibcs-trainer:achievements, so they stay after a reload.
5. On the title screen, draw "Achievements N / 6" and the names, unlocked ones in green, locked ones in grey.
```

**Why this prompt works**

Each achievement is tied to a real event the agent already found: stomps in `updateGame()`, level ends in `completeLevel()`, and the win in `advanceLevel()`. Most of them reward following the IBCS rule, not just surviving. Storing ids in `localStorage` keeps them between visits with no database. Six fixed achievements are enough to test in a few minutes with the L level jump.

**Quick check:** finish level 1 without a hit and the Clean Sheet toast shows. Reload, and the title screen still shows it unlocked.

### Hard mode: deploy it to Fabric later

Everything above runs offline. When you are back at a desk with a Fabric workspace, you can turn local only mode off and run the original `npm run dev`. The Fabric path in `GamePage.tsx` and `bootstrap.ts` is still there. This is not part of the lab and it is the only step that talks to Fabric. Ask the instructor before you try it on the conference Wi-Fi.

## If something fails

- **`npm create` fails or hangs.** Check internet and that `node -v` is 22.12 or later. On a managed PC, npm may be blocked by a proxy. Ask the instructor for a zip of the project.
  > **Note:** On Windows, you can install Node.js 24 with `winget install -e --id OpenJS.NodeJS.24`. Open a new terminal after it finishes so `node` is on your PATH.
- **"No workspace targeting context".** You ran `npm run dev`. That deploys to Fabric. Use `npx vite` before section 5 and `npm run dev:local` after.
- **The host app stays on the sign-in page.** Local only mode is not on. Check that `.env.offline` is in the project root (not in `src/` or `rayfin/`), that it says `VITE_LOCAL_ONLY=true`, and that you started with `npm run dev:local`. Restart Vite after you change an env file.
- **"VITE_RAYFIN_PUBLISHABLE_KEY environment variable is required".** The local only check in `bootstrapAuth()` is below the publishable key check. Move it to the very first line of the function.
- **"Could not save run" in the header.** `saveRun` still calls `getRayfinClient()` in local mode. Ask the agent to return right after `saveLocalRun`.
- **Run saved twice, or never.** The game can publish the same run more than once. `GamePage.tsx` already guards with `lastSavedKey`. Make sure the agent kept that guard above the local only branch.
- **The game does not react to keys.** Click inside the game first. The canvas needs focus.
- **No sound.** Browsers block audio until you click. Click the game once.
- **Level 10 still shows an old rule.** The browser cached the game file. Hard reload with Ctrl+Shift+R. Also check that key 10 is inside the `IBCS_RULES` object, not after it.
- **The bonus keeps growing on the level complete screen.** The bonus is added inside `drawLevelComplete()`, which runs every frame. Ask the agent to add it once in `completeLevel()` and only draw it in `drawLevelComplete()`.
- **The agent wants to add a table to `rayfin/data/` or run `rayfin up`.** Say no. Paste the line "No Fabric data service, no API calls, localStorage only" and ask it to try again.
- **Port 5173 is busy.** Another Vite is running. Stop it, or open the port Vite prints.

## After this lab

This is the last lab. Block 7 wraps up the day: the decision map, the skills and prompt library, and how to version your skills. The [workshop README](../README.md) lists all six labs if you want to finish one at home.

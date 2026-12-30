<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/line-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/line-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/line-dark.avif">
  <source type="image/avif" srcset="assets/taller/line-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/line-dark.webp">
  <img src="assets/taller/line-light.webp" width="100%" alt="Carlos López Parga, in 3D letters, in front of a small production line: loose orange pieces go into a machine, equal cyan cubes come out, and a robot arm stacks them.">
</picture>

### I turn manual operations into automated systems.

Industrial Engineering student at ETSII-UPM (Madrid) and Tech Operations Intern at PropHero. I look for the manual work in a process and replace it with code, low-code and AI.

**[LinkedIn](https://www.linkedin.com/in/carloslopezparga)** &nbsp;·&nbsp; **[At&nbsp;PropHero](#at-prophero)** &nbsp;·&nbsp; **[Projects](#projects)** &nbsp;·&nbsp; **[En&nbsp;español](README.es.md)** &nbsp;·&nbsp; Open to internships in 2027: AI, automation and data

## Right now

- **Work.** Tech Operations Intern at PropHero since November 2026: the link between Operations and Tech. [Nine projects so far](#at-prophero), three of them in production.
- **Building.** [CoolEvolve](https://github.com/carloslopezparga/coolevolve), my final-year project: an agent that evolves control code for data-centre cooling. In simulation, [the winner of its first run](https://github.com/carloslopezparga/coolevolve/blob/main/engine/README.md#the-first-run) saves 32.8% of the cooling electricity in 18 lines.
- **Degree.** Industrial Technologies Engineering, Intelligent Systems and Structures track, graduating in June 2028. *Matrícula de Honor*, the top grade, in Statistics and in Design of Experiments and Regression.
- **Learning.** Harvard's CS50 courses in Python, SQL and AI.

## At PropHero

<a href="https://motionforge-gamma.vercel.app/workshop/prophero">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/sheets-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/sheets-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/sheets-dark.avif">
  <source type="image/avif" srcset="assets/taller/sheets-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/sheets-dark.webp">
  <img align="right" src="assets/taller/sheets-light.webp" width="440" alt="Three spreadsheets stand on the left; one by one, their orange cells fly to a screen on the right and turn cyan, each in its row. One row stays orange until a pointer clicks on it.">
</picture>
</a>

PropHero is a property technology company. I sit with the person who runs a process, write down what they need and build the tool, with Claude Code on Next.js, Supabase, Airtable and Google Sheets.

The code is private, so this is what changed with each project and where it stands, without company data. [Open it in 3D](https://motionforge-gamma.vercel.app/workshop/prophero): each row of the screen is a project.

<br clear="all">

| Project | What changed |
| --- | --- |
| **Weekly project report**<br>In production | *Before:* written by hand every week.<br>*Now:* it reads the team's notes, sums them up with AI and sends itself every Monday. A person can edit it or stop it first. |
| **Renovation queue**<br>In production | *Before:* open another platform to see what was stuck.<br>*Now:* one screen shows which projects are waiting for building work, for how long and what each one lacks. |
| **Launch readiness**<br>In production | *Before:* a spreadsheet per team.<br>*Now:* one place, updated every morning: what each property still needs before it goes on sale, and whether it will make its date. |
| **Revenue dashboard**<br>Being validated | *Before:* two spreadsheets, side by side.<br>*Now:* invoices matched one by one with Finance. Each difference becomes an alert for whoever can settle it. |
| **Revenue by contract**<br>Being validated | *Before:* open the contract and redo the sum.<br>*Now:* the terms, written once as rules, applied to every sale, every hour. |
| **Partner pipeline**<br>Being validated | *Before:* a sheet you had to know how to read.<br>*Now:* the funnel, the map and the last two weeks at a glance, and which contacts have no next step. |
| **Client timeline**<br>Being validated | *Before:* the dates in a client's document were filled in by hand.<br>*Now:* they are worked out from those of the building work, ready to copy. |
| **Leadership brief**<br>Ready, not sending yet | *Before:* an email written by hand from a long sheet.<br>*Now:* rules pick what matters, AI writes it, and every figure is checked against the sheet. |
| **From sheet to invoice**<br>Prototype | *Before:* figures copied by hand from one sheet to another.<br>*Now:* the row that gets billed fills itself in, and two checks say whether it adds up. |

<details>
<summary>How each one works, with a machine for each</summary>

Press a machine and its project opens in 3D. Orange goes in, cyan comes out.

<a href="https://motionforge-gamma.vercel.app/workshop/prophero#2">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/weekly-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/weekly-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/weekly-dark.avif">
  <source type="image/avif" srcset="assets/taller/weekly-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/weekly-dark.webp">
  <img align="right" src="assets/taller/weekly-light.webp" width="400" alt="Three orange notes jump one by one into a machine. A cyan letter comes out, closes itself and goes into the letter box when the first day of the calendar lights up.">
</picture>
</a>

**Weekly project report.** A person confirms which projects are in. The tool reminds on Slack whoever has not updated theirs and turns each note into one or two sentences. The draft can be edited until it leaves, on Monday, from the account of whoever signs it. [Turn its machine around](assets/solids/weekly.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/workshop/prophero#3">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/waiting-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/waiting-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/waiting-dark.avif">
  <source type="image/avif" srcset="assets/taller/waiting-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/waiting-dark.webp">
  <img align="right" src="assets/taller/waiting-light.webp" width="400" alt="Three trays in line before a barrier, under a clock. Orange papers drop into them and turn cyan. The first one has them all: the barrier goes up, the tray goes into the building site and the rest move up one place.">
</picture>
</a>

**Renovation queue.** It reads the platform where the project files are kept, in real time, and cannot change anything there. For each project it says which stage it is in, how long it has been waiting, which documents are missing and whose turn it is. Past a set number of days, the wait turns red. It also goes out in the weekly report. [Turn its machine around](assets/solids/waiting.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/workshop/prophero#4">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/launch-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/launch-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/launch-dark.avif">
  <source type="image/avif" srcset="assets/taller/launch-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/launch-dark.webp">
  <img align="right" src="assets/taller/launch-light.webp" width="400" alt="A small house on a launch pad, held by the four arms of a tower. They let go one by one, and each lamp turns from orange to cyan. Then the house gives a jump and a sign with a tick goes up.">
</picture>
</a>

**Launch readiness.** Every morning it reads the database and each team's sheet, counts what is left, flags what is running late and compares the promised date with the real one. Hover over a figure and it says how it was worked out. Next: the checklist kept in each project's financial model. [Turn its machine around](assets/solids/launch.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/workshop/prophero#5">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/match-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/match-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/match-dark.avif">
  <source type="image/avif" srcset="assets/taller/match-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/match-dark.webp">
  <img align="right" src="assets/taller/match-light.webp" width="400" alt="Two boards with five bars each. A line of light goes down them and joins the bars that match. One pair does not: it turns orange and raises a flag until both bars are the same length.">
</picture>
</a>

**Revenue dashboard.** It reads the master sheet every hour and Finance's collections every day, and matches them invoice by invoice, not by totals. An alert closes itself once both agree. With made-up invoices, [you can match them yourself](https://motionforge-gamma.vercel.app/workshop/prophero#cuadra). [Turn its machine around](assets/solids/match.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/workshop/prophero#6">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/terms-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/terms-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/terms-dark.avif">
  <source type="image/avif" srcset="assets/taller/terms-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/terms-dark.webp">
  <img align="right" src="assets/taller/terms-light.webp" width="400" alt="Small houses go along a belt under three arms. Each arm lights up a line of the contract that stands behind, and drops a coin on the tray of the house.">
</picture>
</a>

**Revenue by contract.** Each term is a rule, applied sale by sale. The result sits next to the figures of the database and of the team, and you see which term a difference comes from. [Turn its machine around](assets/solids/terms.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/workshop/prophero#7">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/funnel-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/funnel-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/funnel-dark.avif">
  <source type="image/avif" srcset="assets/taller/funnel-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/funnel-dark.webp">
  <img align="right" src="assets/taller/funnel-light.webp" width="400" alt="Orange balls go round and down a funnel with four rings and come out cyan. Next to it, a map with four pins; one of them is orange and keeps calling.">
</picture>
</a>

**Partner pipeline.** One definition for each stage, how many contacts are in it, overall and by area, and a summary of the fortnight ready to paste into an email. It contacts nobody. [Turn its machine around](assets/solids/funnel.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/workshop/prophero#8">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/dates-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/dates-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/dates-dark.avif">
  <source type="image/avif" srcset="assets/taller/dates-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/dates-dark.webp">
  <img align="right" src="assets/taller/dates-light.webp" width="400" alt="A small house on a ruler of days and, after it, three signs: a paper, a bolt and a key. A pointer moves the house; the signs turn orange, go after it and turn cyan again once they are back at their distance.">
</picture>
</a>

**Client timeline.** Each date is counted in days from the end of the building work: the real one if it is over and, if not, the planned one, and it says which. It warns if a date is missing, or if something would come before the work ends. One button copies the whole block. [Turn its machine around](assets/solids/dates.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/workshop/prophero#9">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/brief-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/brief-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/brief-dark.avif">
  <source type="image/avif" srcset="assets/taller/brief-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/brief-dark.webp">
  <img align="right" src="assets/taller/brief-light.webp" width="400" alt="Three lines leave a long sheet in orange and settle on a short page in cyan. A magnifying glass goes over them one by one and leaves a tick.">
</picture>
</a>

**Leadership brief.** It compares the new update with the last one and puts first what has a close date and money at stake. A person reviews it on screen before it goes anywhere. [Turn its machine around](assets/solids/brief.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/workshop/prophero#10">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/invoice-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/invoice-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/invoice-dark.avif">
  <source type="image/avif" srcset="assets/taller/invoice-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/invoice-dark.webp">
  <img align="right" src="assets/taller/invoice-light.webp" width="400" alt="The amounts of a sheet pile up in orange next to a cyan tower, the total. A rule laid across both comes out tilted: one is missing, further down the sheet. It flies over and fits, the rule sits level and the pile turns cyan.">
</picture>
</a>

**From sheet to invoice.** First, a study of what each tab holds and where each column comes from. Then a pilot with one project: a row that reads its sheet through formulas. The first sum was off: some small costs, noted further down, were missing. Without the check, nobody would have noticed. [Turn its machine around](assets/solids/invoice.stl).

<br clear="all">

</details>

<details>
<summary>The decisions behind them</summary>

- **The report does not depend on the AI.** If the model fails, or someone changes a note after it was summed up, the original note goes out.
- **The tools read; people decide.** They never write in a team's spreadsheet, and what a person sets by hand wins.
- **When two sources disagree, the tool says so.** It does not pick one: it shows the difference and drafts the question for whoever can answer it.
- **A gap is a gap.** What nobody has estimated yet is reported as missing. Counting it as zero would give a neat total, and a false one.
- **Tested like a product.** Launch readiness alone runs over 600 automated tests, and over 100 more in a real browser, before every change.

</details>

## Projects

What I build outside work, in the open. Each one is a machine that does what the project does. Orange is what goes in, cyan is what comes out. Five of them [open in 3D](https://motionforge-gamma.vercel.app/workshop): turn them, stop them and click their parts.

Those five also have something to try in your browser: [evolve a controller](https://motionforge-gamma.vercel.app/workshop/coolevolve#evoluciona), [score a job posting](https://motionforge-gamma.vercel.app/workshop/job-hunt-copilot#puntua), [price a contract](https://motionforge-gamma.vercel.app/workshop/quant-vol-stack#precio), [make a video with your own title](https://motionforge-gamma.vercel.app/gallery/revelado#lo-tuyo) or [move the numbers of a plant](https://oleacarb.vercel.app/en#simulador).

And each has a story of a few minutes: [the controller that raised the bill](https://github.com/carloslopezparga/coolevolve/blob/main/docs/CASE_STUDY.md), [an edge of +10% that was not there](https://github.com/carloslopezparga/quant-vol-stack/blob/main/docs/CASE_STUDY.md), [what a job posting says and what it means](https://github.com/carloslopezparga/job-hunt-copilot/blob/main/docs/CASE_STUDY.md), [the same second, everywhere](https://github.com/carloslopezparga/motionforge/blob/main/docs/CASE_STUDY.md) and [a website that agrees with its report](https://github.com/carloslopezparga/oleacarb-project/blob/main/docs/CASE_STUDY.md).

<a href="https://github.com/carloslopezparga/coolevolve">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/racks-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/racks-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/racks-dark.avif">
  <source type="image/avif" srcset="assets/taller/racks-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/racks-dark.webp">
  <img align="right" src="assets/taller/racks-light.webp" width="440" alt="A small data hall: cyan beads of cold air run along the floor into the server racks and come out orange, up to the fans of the cooling unit; in front, a page of controller code.">
</picture>
</a>

### [CoolEvolve](https://github.com/carloslopezparga/coolevolve) &nbsp;·&nbsp; [in 3D](https://motionforge-gamma.vercel.app/workshop/coolevolve)

An AI agent that writes, tests and evolves controllers as readable code. First mission: cooling data centres. Final-year project. The engine works, and in simulation [the winner of its first run](https://github.com/carloslopezparga/coolevolve/blob/main/engine/README.md#the-first-run) saves 32.8% of the cooling electricity in 18 lines of Python. In your browser you can [watch it decide](https://motionforge-gamma.vercel.app/workshop/coolevolve#ganador), line by line, or [evolve a toy one](https://motionforge-gamma.vercel.app/workshop/coolevolve#evoluciona).

<sub>Python · LLMs · Sinergym + EnergyPlus</sub>

<br clear="all">

<details>
<summary>How it works, and what could go wrong</summary>

- **The loop.** An LLM proposes controllers as plain Python, a simulator runs the data centre with each one, and the best breed the next generation.
- **What comes out** is a short program that an engineer can read and audit, not a network that nobody can.
- **Against two networks** with the same plant and the same weeks to learn from, it saves more and keeps the temperature limit. [They break it in the exam](https://github.com/carloslopezparga/coolevolve/blob/main/engine/README.md#against-the-networks).
- **What could go wrong** is the score, because the agent will exploit whatever it measures. In the benchmark's own model, a controller that only warms the rooms spends 16% less on cooling and [makes the whole site pay 13% more](https://github.com/carloslopezparga/coolevolve/blob/main/engine/README.md#what-counts-as-better).
- **Where it is.** One run, in one simulated building: [what that does not show](https://github.com/carloslopezparga/coolevolve/blob/main/engine/README.md#what-it-does-not-show). The design is [written](https://github.com/carloslopezparga/coolevolve/blob/main/docs/PROJECT.en.md), with its risks and sources.

</details>

<a href="https://github.com/carloslopezparga/job-hunt-copilot">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/sorter-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/sorter-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/sorter-dark.avif">
  <source type="image/avif" srcset="assets/taller/sorter-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/sorter-dark.webp">
  <img align="left" src="assets/taller/sorter-light.webp" width="440" alt="Job postings leave a cabinet with three drawers, ride a rail through a scanning ring, and only the good match reaches the drafts tray; the others drop into an orange bin.">
</picture>
</a>

### [Job Hunt Copilot](https://github.com/carloslopezparga/job-hunt-copilot) &nbsp;·&nbsp; [in 3D](https://motionforge-gamma.vercel.app/workshop/job-hunt-copilot)

Reads public job boards (Greenhouse, Lever, Ashby), scores every posting against your profile and drafts the application. It never applies on its own. This is [a report it writes](https://motionforge-gamma.vercel.app/demo/job-hunt/report.html).

<sub>Python · SQLite · Telegram bot · pytest</sub>

<br clear="all">

<details>
<summary>How a posting gets its score</summary>

- **Seven criteria add up to 100:** role, contract, place, skills, sector, dates, and remote or on site. The place then weighs on the total.
- **Some facts end it.** A language you do not speak, or an internship on site in the middle of the course, and it never goes above 40.
- **Every score says why,** in one line. The rules have been tried on 12,539 real postings, and you can [try them](https://motionforge-gamma.vercel.app/workshop/job-hunt-copilot#puntua) on one of yours.
- **The hard part is reading.** *Remote* may not be remote from here, and *French* may be a plus: [what a posting says and what it means](https://github.com/carloslopezparga/job-hunt-copilot/blob/main/docs/CASE_STUDY.md).
- **The drafts only use facts you wrote.** An LLM may rephrase them, and a guard throws away any text that adds a number, a name or a link.

</details>

<a href="https://github.com/carloslopezparga/quant-vol-stack">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/slices-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/slices-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/slices-dark.avif">
  <source type="image/avif" srcset="assets/taller/slices-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/slices-dark.webp">
  <img align="right" src="assets/taller/slices-light.webp" width="440" alt="Twelve translucent sheets in a row, each one a Student-t density: tall and narrow at 3 minutes, low and wide at 14, split at the price to beat into a cyan half (Up) and an orange half (Down).">
</picture>
</a>

### [Quant Vol Stack](https://github.com/carloslopezparga/quant-vol-stack) &nbsp;·&nbsp; [in 3D](https://motionforge-gamma.vercel.app/workshop/quant-vol-stack)

Prices Polymarket's 5- and 15-minute Up/Down markets with HAR volatility and a Student-t. Paper trading only. The sculpture is the fitted model: one sheet per horizon, from 3 to 14 minutes. You can [price one yourself](https://motionforge-gamma.vercel.app/workshop/quant-vol-stack#precio) with the same formula, or [open the dashboard](https://motionforge-gamma.vercel.app/demo/quant/panel.html?lang=en) with made-up data.

<sub>Python · HAR · Student-t · WebSockets</sub>

<br clear="all">

<details>
<summary>What it gets right, and what it does not</summary>

- **The probabilities are good.** In 1.51 million decisions it had not seen, their log loss is 6–7% better than the naive model's, and better in [each of the 20 months](https://motionforge-gamma.vercel.app/workshop/quant-vol-stack#backtest), which you can go through one by one.
- **They do not beat the market.** The best rule of a study made +10% per dollar; with nothing changed, seven new days gave zero. [How I found out](https://github.com/carloslopezparga/quant-vol-stack/blob/main/docs/CASE_STUDY.md).
- **The simulator** trades made-up money against the live order book, fees included.

</details>

<a href="https://github.com/carloslopezparga/motionforge">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/forge-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/forge-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/forge-dark.avif">
  <source type="image/avif" srcset="assets/taller/forge-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/forge-dark.webp">
  <img align="left" src="assets/taller/forge-light.webp" width="440" alt="A faceted orange core turns inside two rings; a browser window and a phone show the same object at the same instant, driven by one playhead on a timeline.">
</picture>
</a>

### [MotionForge](https://github.com/carloslopezparga/motionforge) &nbsp;·&nbsp; [live gallery](https://motionforge-gamma.vercel.app/gallery) &nbsp;·&nbsp; [in 3D](https://motionforge-gamma.vercel.app/workshop/motionforge)

Open-source template for 3D motion graphics: animate a scene once, with one timeline, and get both the web page and the video.

<sub>TypeScript · React Three Fiber · GSAP · Remotion</sub>

<br clear="all">

<details>
<summary>One timeline, two outputs: how</summary>

- **A scene is drawn in its final pose** and does not move. One function puts all the motion on a GSAP timeline.
- **The web plays that timeline.** The video asks it for every frame, one by one, so the same second is the same picture everywhere. [What that takes](https://github.com/carloslopezparga/motionforge/blob/main/docs/CASE_STUDY.md).
- **Seven formats and twenty templates** to start from. In a video with a voice, every beat falls on its word.
- **Try it:** [write your own title](https://motionforge-gamma.vercel.app/gallery/revelado#lo-tuyo) and your browser makes the video for you, or [open the timeline](https://motionforge-gamma.vercel.app/gallery/datos#timeline) of one of them and drag it.

</details>

<a href="https://github.com/carloslopezparga/oleacarb-project">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/kiln-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/kiln-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/kiln-dark.avif">
  <source type="image/avif" srcset="assets/taller/kiln-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/kiln-dark.webp">
  <img align="right" src="assets/taller/kiln-light.webp" width="440" alt="Olive pits climb a belt into a rotary kiln with glowing orange bands, black carbon falls into a tray, and next to it a battery charges in cyan.">
</picture>
</a>

### [Oleacarb](https://github.com/carloslopezparga/oleacarb-project) &nbsp;·&nbsp; [live site](https://oleacarb.vercel.app/en) &nbsp;·&nbsp; [in 3D](https://motionforge-gamma.vercel.app/workshop/oleacarb)

University team project: a plant that turns olive pits into hard carbon for sodium-ion batteries. The site has a live process diagram, a 3D plant and a Monte Carlo of its economics.

<sub>Astro · Svelte · d3 · three.js</sub>

<br clear="all">

<details>
<summary>The plant in numbers</summary>

- **In and out.** 24,157 tonnes of olive pits a year become 4,071 of hard carbon.
- **The money.** €71 million to build it (±30%). It breaks even if the hard carbon sells at €6.30 a kilo.
- **The risk.** In the Monte Carlo, 79% of the futures end with a positive net present value.
- **Move the numbers yourself** in [the simulator](https://oleacarb.vercel.app/en#simulador). Its results are tested against the model of the team's report: [how, and how closely](https://github.com/carloslopezparga/oleacarb-project/blob/main/docs/CASE_STUDY.md).

</details>

<a href="https://github.com/carloslopezparga/portfolio">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/network-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/network-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/network-dark.avif">
  <source type="image/avif" srcset="assets/taller/network-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/network-dark.webp">
  <img align="left" src="assets/taller/network-light.webp" width="440" alt="A neural network built as a desk instrument: pulses of light cross four layers of beads, from cyan to orange.">
</picture>
</a>

### [Portfolio](https://github.com/carloslopezparga/portfolio)

My bilingual site, in progress: a neural network in 3D and an AI agent that answers questions about my work.

<sub>Next.js · three.js · Claude API</sub>

<br clear="all">

<a href="https://github.com/carloslopezparga/handover-demo">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/record-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/record-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/record-dark.avif">
  <source type="image/avif" srcset="assets/taller/record-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/record-dark.webp">
  <img align="right" src="assets/taller/record-light.webp" width="440" alt="A house, a board where five fields fill in one by one, and a barrier that only opens for the folder when all five are there.">
</picture>
</a>

### [Handover demo](https://github.com/carloslopezparga/handover-demo) &nbsp;·&nbsp; [live demo](https://handover-demo.vercel.app)

Prototype of a property record that will not let you sign until every required field is in, and then writes the handover by itself. Fictional data.

<sub>Next.js · TypeScript · Tailwind CSS</sub>

<br clear="all">

<details>
<summary>Six more, without a public repository</summary>

Press a machine and it opens in GitHub's 3D viewer, where you can turn it around.

<a href="assets/solids/payouts.stl">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/payouts-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/payouts-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/payouts-dark.avif">
  <source type="image/avif" srcset="assets/taller/payouts-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/payouts-dark.webp">
  <img align="right" src="assets/taller/payouts-light.webp" width="400" alt="Orange tickets jump into a spreadsheet, next to a mirror ball. Its rows fill up, and cyan coins fall on three trays: five for the microphone, three for the door and two for the person.">
</picture>
</a>

**Event payouts** (Classy Night Society). An Excel and VBA system that settles what each artist, venue and staff member is owed, on their own terms. The payment cycle became 80% shorter.

<br clear="all">

<a href="assets/solids/office.stl">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/office-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/office-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/office-dark.avif">
  <source type="image/avif" srcset="assets/taller/office-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/office-dark.webp">
  <img align="right" src="assets/taller/office-light.webp" width="400" alt="Three little robots type at their desks. The one in the middle turns round and raises its hand under an orange speech bubble; a pointer presses it, the bubble turns cyan with a tick and the robot goes back to work.">
</picture>
</a>

**3D office** (half built). A miniature office where each desk is a project and each character a coding agent, live. The one waiting for an answer stands out.

<br clear="all">

<a href="assets/solids/inbox.stl">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/inbox-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/inbox-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/inbox-dark.avif">
  <source type="image/avif" srcset="assets/taller/inbox-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/inbox-dark.webp">
  <img align="right" src="assets/taller/inbox-light.webp" width="400" alt="Three blocks joined by cables. Orange envelopes fall into the first one, the star of the second turns while sparks of light reach it, and a cyan page comes out of the third.">
</picture>
</a>

**Email summary** (first version). My first n8n workflow: it collects the day's email, hands it to Claude and leaves one summary in the inbox. It never replies for me.

<br clear="all">

<a href="assets/solids/odds.stl">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/odds-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/odds-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/odds-dark.avif">
  <source type="image/avif" srcset="assets/taller/odds-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/odds-dark.webp">
  <img align="right" src="assets/taller/odds-light.webp" width="400" alt="A pair of scales in front of three boards with prices that change. Two orange coins jump to the lighter side until both weigh the same; then everything turns cyan and a paper plane flies off.">
</picture>
</a>

**Arbitrage detector** (prototype). Reads live odds on several platforms and sends a Telegram alert when the right split would win whatever the result.

<br clear="all">

<a href="assets/solids/signs.stl">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/signs-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/signs-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/signs-dark.avif">
  <source type="image/avif" srcset="assets/taller/signs-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/signs-dark.webp">
  <img align="right" src="assets/taller/signs-light.webp" width="400" alt="Traffic signs go by on a small road, in front of a camera. A network of beads lights up from left to right, and on a board the shape of the sign appears in cyan: a triangle, a circle or an octagon.">
</picture>
</a>

**CS50 AI** (course finished). Harvard's projects: a network that reads traffic signs, a Nim player that learns against itself, Bayesian networks, search, and a look at what BERT pays attention to.

<br clear="all">

<a href="assets/solids/lathe.stl">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/lathe-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/lathe-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/lathe-dark.avif">
  <source type="image/avif" srcset="assets/taller/lathe-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/lathe-dark.webp">
  <img align="right" src="assets/taller/lathe-light.webp" width="400" alt="A lathe turns an orange bar. The tool takes off what is not needed in four phases, with a lamp for each, and leaves a cyan part with four widths that ends up on a tray.">
</picture>
</a>

**A part in 316L steel** (ETSII-UPM). The full process to machine it, in four phases, with drawings and a workbook that works out times and cost.

<br clear="all">

</details>

## Stack

- **Languages.** Python, TypeScript, SQL
- **AI and automation.** Claude API, Claude Code, LLM agents, n8n, Airtable, Telegram bots, GitHub Actions
- **Web.** Next.js, Astro, Svelte, Tailwind CSS, d3, Supabase, Vercel
- **3D and motion.** three.js, React Three Fiber, GSAP, Remotion, Blender
- **Data and testing.** SQLite, HAR and Student-t models, pytest, Playwright

<details>
<summary>How the machines are made</summary>

<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/stages-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/stages-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/stages-dark.avif">
  <source type="image/avif" srcset="assets/taller/stages-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/stages-dark.webp">
  <img src="assets/taller/stages-light.webp" width="100%" alt="The machine of the top of the page at work, parted by two slanted lines that sway from side to side. On the left it is only a mesh of lines, in the middle grey plaster with light and shadow, and on the right it has its colours.">
</picture>

On the left, the mesh that the code writes. In the middle, the same one in plaster, under the lights. On the right, finished. They are scenes written in Python and path-traced with Blender on GitHub Actions: [the scripts](scripts/blender/README.md), or [step by step](https://motionforge-gamma.vercel.app/workshop/making-of) with one in front of you.

</details>

---

<sub>The pictures follow your theme, and stay still if you prefer reduced motion.</sub>

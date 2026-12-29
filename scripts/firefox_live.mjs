/* Do the live sites work in Firefox? The pages that the READMEs link to, on a computer and as wide as a phone.
 *
 *   npm i --no-save --prefix scripts playwright && npx --prefix scripts playwright install --with-deps firefox
 *   xvfb-run -a node scripts/firefox_live.mjs          # every page of scripts/live_pages.json
 *   node scripts/firefox_live.mjs https://…/workshop   # only these
 *
 * `scripts/safari_live.py` asks the same of Safari, with the same list. Here each page has to answer, say what it says,
 * fit in the window and give no error; the machines of the workshop have to move, and to stop when the system asks for
 * less motion. The screenshots are left in out-firefox/, to look at them. Exit code 1 if something is wrong.
 */
import { appendFileSync, mkdirSync, readFileSync } from "node:fs";
import { firefox } from "playwright";

const OUT = "out-firefox";
const PAGES = JSON.parse(readFileSync(new URL("live_pages.json", import.meta.url), "utf8"));
const SIZES = { computer: { width: 1280, height: 900 }, phone: { width: 390, height: 844 } };
/** What a page may write in the console without being broken. The icon of the site, Firefox asks for on its own. */
const HARMLESS = /THREE\.Clock|WebGL warning|downloadable font|Feature Policy|preload|favicon\.ico/i;

mkdirSync(OUT, { recursive: true });
const wanted = process.argv.slice(2);
const pages = wanted.length ? wanted : Object.keys(PAGES);
// Without a graphics card Firefox gives no 3D, and the machines show their recording. Forced, and with a screen (xvfb-run
// makes one up), it draws with the processor.
const browser = await firefox.launch({ firefoxUserPrefs: { "webgl.force-enabled": true } });
const lines = ["| Page | Window | Result |", "| --- | --- | --- |"];
let bad = 0;

/** /workshop/<machine>, and /workshop/<machine>#3, which opens it at a part. A word after the # is something to try. */
const isMachine = (url) => /\/(workshop|taller)\/[\w-]+(#\d+)?$/.test(url);

async function look(url, size, calm = false) {
  const context = await browser.newContext({ viewport: SIZES[size], reducedMotion: calm ? "reduce" : "no-preference" });
  const page = await context.newPage();
  const problems = [];
  page.on("pageerror", (error) => problems.push(`error: ${error.message.slice(0, 160)}`));
  page.on("console", (message) => {
    if (message.type() === "error" && !HARMLESS.test(message.text())) problems.push(`console: ${message.text().slice(0, 160)}`);
  });
  page.on("response", (answer) => {
    if (answer.status() >= 400) problems.push(`${answer.status()} ${answer.url().slice(0, 120)}`);
  });
  const notes = [];
  try {
    await page.goto(url, { waitUntil: "load", timeout: 60_000 });
    const says = [PAGES[url] ?? []].flat();
    if (says.length) {
      const words = new RegExp(says.map((text) => text.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|"), "i");
      const any = page.getByText(words).filter({ visible: true }).first(); // a closed part also says where it leads
      await any.waitFor({ state: "visible", timeout: 30_000 }).catch(() => problems.push(`does not say «${says.join("» nor «")}»`));
    }
    await page.waitForTimeout(isMachine(url) ? 6000 : 2500);
    const sideways = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    if (sideways > 0) problems.push(`${sideways} px wider than the window`);
    if (isMachine(url)) {
      const mode = await page.locator(".mf-bench").getAttribute("data-mode");
      const shots = [];
      for (let i = 0; i < 4; i++) {
        shots.push((await page.locator(".mf-bench").screenshot()).toString("base64"));
        await page.waitForTimeout(700);
      }
      const moves = new Set(shots).size > 1;
      notes.push(`${mode}, ${moves ? "moves" : "still"}`);
      if (moves === calm) problems.push(calm ? "moves with less motion asked for" : "does not move");
    }
  } catch (error) {
    problems.push(error.message.split("\n")[0]);
  }
  const name = url.replace(/^https:\/\//, "").replace(/[^\w-]+/g, "_");
  await page.screenshot({ path: `${OUT}/${name}-${size}${calm ? "-calm" : ""}.png` }).catch(() => {});
  await context.close();
  if (problems.length) bad++;
  const result = [...notes, ...(problems.length ? [...new Set(problems)].map((p) => `**${p}**`) : ["ok"])].join("; ");
  lines.push(`| ${url.replace(/^https:\/\//, "")} | ${size}${calm ? ", less motion" : ""} | ${result} |`);
  console.log(lines.at(-1));
}

for (const url of pages) for (const size of Object.keys(SIZES)) await look(url, size);
const machine = pages.find(isMachine);
if (machine) await look(machine, "computer", true);
await browser.close();
const report = `### Firefox ${bad ? "✗" : "✓"}\n\n${lines.join("\n")}\n`;
if (process.env.GITHUB_STEP_SUMMARY) appendFileSync(process.env.GITHUB_STEP_SUMMARY, report);
process.exit(bad ? 1 : 0);

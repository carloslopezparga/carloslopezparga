/* What the READMEs look like inside GitHub: real page, real diagrams, on a phone and on a computer.
 *
 *   npm i --no-save playwright-core
 *   node scripts/github_view.mjs profile coolevolve motionforge@a-branch handover-demo:README.es.md
 *
 * For each page, in light and dark, it checks that every picture loads, every diagram is drawn and nothing is wider
 * than a phone, and saves a screenshot in out-github/. It also reports the size of the letters of the diagrams.
 * It uses the Chrome of the machine (or CHROME_PATH). Exit code 1 if something is wrong.
 */
import { appendFileSync, mkdirSync } from "node:fs";
import { chromium } from "playwright-core";

const OWNER = "carloslopezparga";
const OUT = "out-github";
const SMALLEST_LETTER = 7; // px on a phone, where the reader can also open the diagram full screen

mkdirSync(OUT, { recursive: true });
const browser = await chromium.launch({
  channel: process.env.CHROME_PATH ? undefined : "chrome",
  executablePath: process.env.CHROME_PATH,
  proxy: process.env.HTTPS_PROXY ? { server: process.env.HTTPS_PROXY } : undefined,
});

/** Runs in the page: what the README holds and what does not fit. */
function measure() {
  const article = document.querySelector("article.markdown-body");
  const images = [...article.querySelectorAll("img")].filter((i) => !i.closest("svg"));
  const wide = [...article.querySelectorAll("table")].filter((t) => t.scrollWidth > t.clientWidth + 1);
  return {
    images: images.length,
    broken: images.filter((i) => !i.complete || !i.naturalWidth).map((i) => i.getAttribute("src")),
    tables: article.querySelectorAll("table").length,
    wide: wide.map((t) => `${t.rows[0].textContent.trim().replace(/\s+/g, " ").slice(0, 40)} (+${t.scrollWidth - t.clientWidth} px)`),
    sideways: document.documentElement.scrollWidth - window.innerWidth,
    height: document.documentElement.scrollHeight,
  };
}

async function look(spec, theme, phone) {
  const [, repo, ref = "main", file = "README.md"] = spec.match(/^([\w-]+)(?:@([\w./-]+?))?(?::(.+))?$/);
  const url = repo === "profile" ? `https://github.com/${OWNER}` : `https://github.com/${OWNER}/${repo}/blob/${ref}/${file}`;
  const context = await browser.newContext({
    viewport: phone ? { width: 390, height: 844 } : { width: 1280, height: 900 },
    deviceScaleFactor: phone ? 2 : 1, isMobile: phone, hasTouch: phone, colorScheme: theme,
  });
  const page = await context.newPage();
  const refused = new Map(); // picture -> the answer GitHub gave instead of it
  page.on("response", (a) => a.status() >= 400 && refused.set(a.url().split("/").pop().split("?")[0], a.status()));
  const problems = [];
  try {
    for (let attempt = 1; ; attempt++) {
      const answer = await page.goto(url, { waitUntil: "domcontentloaded", timeout: 60_000 }).catch(() => null);
      if (answer?.ok()) break;
      if (attempt === 4) throw new Error(`GitHub answered ${answer?.status() ?? "nothing"}`);
      await page.waitForTimeout(15_000 * attempt); // it slows down whoever asks for many pages
    }
    await page.waitForSelector("article.markdown-body", { timeout: 30_000 });
    const height = await page.evaluate(() => document.documentElement.scrollHeight);
    for (let y = 0; y < height; y += 600) {
      await page.evaluate((to) => window.scrollTo(0, to), y);
      await page.waitForTimeout(150);
    }
    await page.waitForLoadState("networkidle", { timeout: 20_000 }).catch(() => {});

    const letters = [];
    const diagrams = page.locator("article.markdown-body section[data-type=mermaid] iframe, article.markdown-body iframe[src*=viewscreen]");
    for (let i = 0; i < (await diagrams.count()); i++) {
      await diagrams.nth(i).scrollIntoViewIfNeeded();
      const svg = diagrams.nth(i).contentFrame().locator("svg[id^=mermaid], .mermaid svg, svg[aria-roledescription]").first();
      try {
        await svg.waitFor({ state: "visible", timeout: 25_000 });
        letters.push(await svg.evaluate((s) => (16 * s.getBoundingClientRect().width) / s.viewBox.baseVal.width));
        await diagrams.nth(i).screenshot({ path: `${OUT}/${name()}-diagram-${i + 1}.png` });
      } catch {
        problems.push(`diagram ${i + 1} is not drawn`);
      }
    }
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(500);
    let m = await page.evaluate(measure);
    // GitHub refuses (429) whoever asks for many pictures in a row, like this script: wait and ask again for those.
    for (let attempt = 1; m.broken.length && attempt <= 5; attempt++) {
      await page.waitForTimeout(12_000 * attempt);
      await page.evaluate(async () => {
        for (const img of document.querySelectorAll("article.markdown-body img")) {
          if (img.naturalWidth) continue;
          const picture = img.closest("picture");
          const copy = (picture ?? img).cloneNode(true);
          (picture ?? img).replaceWith(copy);
          await new Promise((done) => setTimeout(done, 1500));
        }
      });
      await page.waitForTimeout(3000);
      m = await page.evaluate(measure);
    }
    if (m.broken.length) {
      const answers = m.broken.map((src) => src.split("/").pop()).map((f) => `${f} (${refused.get(f) ?? [...refused.values()].at(-1) ?? "no answer"})`);
      problems.push(`pictures that do not load: ${answers.join(", ")}`);
    }
    if (phone && m.wide.length) problems.push(`tables wider than the phone: ${m.wide.join(", ")}`);
    if (m.sideways > 1) problems.push(`the page scrolls ${m.sideways} px sideways`);
    if (phone && letters.some((l) => l < SMALLEST_LETTER)) problems.push("a diagram with letters too small for a phone");
    await page.screenshot({ path: `${OUT}/${name()}.jpg`, type: "jpeg", quality: 80, fullPage: true });
    return { m, letters, problems, refused: [...new Set(refused.values())] };
  } catch (error) {
    return { problems: [error.message.split("\n")[0]] };
  } finally {
    await context.close();
  }

  function name() {
    return `${repo}${file === "README.md" ? "" : `-${file.replace(/\W/g, "-")}`}-${phone ? "phone" : "computer"}-${theme}`;
  }
}

const lines = ["| Page | Screen | Pictures | Tables | Letters of the diagrams | Result |", "| --- | --- | --- | --- | --- | --- |"];
let failed = 0;
for (const spec of process.argv.slice(2)) {
  for (const phone of [true, false]) {
    for (const theme of ["light", "dark"]) {
      const { m, letters = [], problems, refused = [] } = await look(spec, theme, phone);
      failed += problems.length;
      lines.push(`| ${spec} | ${phone ? "phone" : "computer"}, ${theme} | ${m?.images ?? "?"} | ${m?.tables ?? "?"} | ${letters.map((l) => `${l.toFixed(1)} px`).join(", ") || "—"} | ${problems.join("; ") || "✓"} |`);
      console.log(lines.at(-1), refused.length ? `(first answers: ${refused.join(", ")})` : "");
    }
  }
}
await browser.close();
if (process.env.GITHUB_STEP_SUMMARY) appendFileSync(process.env.GITHUB_STEP_SUMMARY, `${lines.join("\n")}\n`);
process.exit(failed ? 1 : 0);

/* Accessibility check of a running site: axe (WCAG 2.2 A and AA) at the width of a computer and of a phone,
 * plus sideways scroll.
 *
 *   npm i --no-save axe-core playwright-core
 *   node scripts/a11y.mjs http://localhost:3000 / /other-page
 *
 * It uses the Chrome of the machine (or CHROME_PATH). Exit code 1 if anything fails.
 */
import { createRequire } from "node:module";
import { readFileSync } from "node:fs";
import { chromium } from "playwright-core";

const [base, ...paths] = process.argv.slice(2);
const axe = readFileSync(createRequire(import.meta.url).resolve("axe-core/axe.min.js"), "utf8");
const browser = await chromium.launch({ channel: process.env.CHROME_PATH ? undefined : "chrome", executablePath: process.env.CHROME_PATH });
let failures = 0;

for (const path of paths.length ? paths : ["/"]) {
  for (const width of [1280, 390]) {
    // Reduced motion: the check looks at the page as it ends up, not half way through an entrance.
    const context = await browser.newContext({ viewport: { width, height: 900 }, reducedMotion: "reduce", bypassCSP: true });
    const page = await context.newPage();
    await page.goto(base + path, { waitUntil: "load" });
    await page.waitForTimeout(2500);
    await page.evaluate(axe);
    const { violations, overflow } = await page.evaluate(async () => {
      const tags = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"];
      const { violations } = await window.axe.run(document, { runOnly: tags });
      return { violations, overflow: document.documentElement.scrollWidth - window.innerWidth };
    });
    console.log(`${violations.length || overflow > 0 ? "✗" : "✓"} ${path} at ${width} px`);
    if (overflow > 0) console.log(`    the page is ${overflow} px wider than the screen`);
    for (const v of violations) {
      console.log(`    ${v.id} (${v.impact}): ${v.help}`);
      for (const node of v.nodes.slice(0, 5)) console.log(`      ${node.target.join(" ")}`);
    }
    failures += violations.length + (overflow > 0 ? 1 : 0);
    await context.close();
  }
}
await browser.close();
process.exit(failures ? 1 : 0);

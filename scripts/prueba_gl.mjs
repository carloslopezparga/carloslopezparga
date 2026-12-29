import { firefox } from "playwright";
for (const [name, options] of [["headless", {}], ["headless + force", { firefoxUserPrefs: { "webgl.force-enabled": true, "webgl.disabled": false } }], ["window", { headless: false }], ["window + force", { headless: false, firefoxUserPrefs: { "webgl.force-enabled": true, "webgl.disabled": false } }]]) {
  try {
    const b = await firefox.launch(options); const p = await b.newPage(); await p.goto("https://motionforge-gamma.vercel.app/workshop/coolevolve");
    await p.waitForTimeout(12000);
    console.log(name, await p.evaluate(() => { const g = document.createElement("canvas").getContext("webgl2"); const x = g?.getExtension("WEBGL_debug_renderer_info"); return [Boolean(g), x && g.getParameter(x.UNMASKED_RENDERER_WEBGL), document.querySelector(".mf-bench")?.dataset.mode]; }));
    await p.screenshot({ path: `out-firefox/gl-${name.replace(/\W+/g, "-")}.png` }); await b.close();
  } catch (e) { console.log(name, "✗", e.message.split("\n")[0]); }
}

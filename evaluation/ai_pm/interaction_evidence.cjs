// Run with an existing Playwright installation and a local Chromium binary.
const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");
const { pathToFileURL } = require("node:url");

function designReference(value) {
  const url = new URL(value.url);
  if (url.protocol !== "https:" || url.username || url.password
      || !["figma.com", "www.figma.com"].includes(url.hostname)
      || typeof value.node_id !== "string" || !value.node_id.trim()
      || typeof value.revision !== "string" || !value.revision.trim()) {
    throw new Error("Figma reference needs an HTTPS Figma URL, node ID and revision");
  }
  return { url: url.href, node_id: value.node_id, revision: value.revision,
           provenance: "Supplied design reference; no Figma request performed" };
}

async function run(outputDirectory, design) {
  const report = { scope: "Local synthetic UI fixture", tested_at: new Date().toISOString(),
                   fixture: "fixtures/prototype.html", design_reference: design, steps: [] };
  async function saveReport() {
    await fs.writeFile(path.join(outputDirectory, "interaction-report.json"),
                       JSON.stringify(report, null, 2) + "\n", { flag: "wx" });
  }

  let browser;
  try {
    const { chromium } = require("playwright");
    browser = await chromium.launch({
      headless: true,
      executablePath: process.env.PM_SKILLS_CHROMIUM_PATH || undefined,
    });
  } catch (error) {
    report.status = "BLOCKED";
    report.diagnostic = error.message;
    await saveReport();
    return false;
  }

  report.browser = { engine: "Chromium", version: browser.version() };
  try {
    const context = await browser.newContext({ serviceWorkers: "block" });
    await context.route(/^https?:/, (route) => route.abort());
    const page = await context.newPage();
    await page.goto(pathToFileURL(path.join(__dirname, "fixtures", "prototype.html")).href);
    const input = page.getByRole("textbox", { name: "Record ID" });
    const submit = page.getByRole("button", { name: "Find evidence" });
    const status = page.getByRole("status");

    async function record(step, expected, interaction) {
      await interaction();
      const observed = await status.innerText();
      const screenshot = step + ".png";
      await page.screenshot({ path: path.join(outputDirectory, screenshot) });
      const result = { step, expected, observed, screenshot,
                       status: observed === expected ? "PASS" : "FAIL" };
      report.steps.push(result);
    }

    await record("found", "Approval policy · Revision 3", async () => {
      await input.fill("approval");
      await submit.click();
    });
    await record("empty", "Record unavailable. Try a different ID.", async () => {
      await input.fill("missing");
      await submit.click();
    });
    await record("recovered", "Approval policy · Revision 3", async () => {
      await page.getByRole("button", { name: "Clear search" }).click();
      assert.equal(await input.inputValue(), "");
      assert.equal(await input.evaluate((field) => field === document.activeElement), true);
      await input.fill("approval");
      await input.press("Enter");
    });
  } catch (error) {
    report.steps.push({ step: "interaction error", status: "FAIL", diagnostic: error.message });
  } finally {
    await browser.close();
  }
  const passed = report.steps.length === 3 && report.steps.every((step) => step.status === "PASS");
  report.status = passed ? "PASS" : "FAIL";
  await saveReport();
  return passed;
}

async function main() {
  const [output, designFile, ...extra] = process.argv.slice(2);
  if (!output || extra.length) {
    throw new Error("usage: node interaction_evidence.cjs NEW_DIRECTORY [FIGMA_REFERENCE_JSON]");
  }
  const design = designFile
    ? designReference(JSON.parse(await fs.readFile(designFile, "utf8")))
    : null;
  await fs.mkdir(output);
  const passed = await run(output, design);
  console.log(path.join(output, "interaction-report.json"));
  if (!passed) {
    process.exitCode = 1;
  }
}

if (require.main === module) {
  main().catch((error) => {
    console.error(error.message);
    process.exitCode = 2;
  });
}
module.exports = { designReference, run };

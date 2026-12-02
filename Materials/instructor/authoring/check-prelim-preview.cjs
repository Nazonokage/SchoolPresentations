const { chromium } = require('C:/Users/Someone/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const { pathToFileURL } = require('node:url');
const path = require('node:path');
const root = path.resolve(__dirname, '../..');
(async () => {
  const browser = await chromium.launch({ channel: 'msedge', headless: true });
  try {
    const page = await browser.newPage();
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.goto(pathToFileURL(path.join(root, 'examples/prelims/index.html')).href);
    if (await page.title() !== 'JavaScript Prelim Console') throw Error('Wrong console page');
    await page.goto(pathToFileURL(path.join(root, 'examples/prelims/event-preview.html')).href);
    const button = page.getByRole('button', { name: 'Show order total' });
    await button.click();
    if (await page.locator('#message').textContent() !== 'Total: ₱65. Clicks: 1') throw Error('First click failed');
    await button.click();
    if (await page.locator('#message').textContent() !== 'Total: ₱65. Clicks: 2') throw Error('Second click failed');
    await page.reload();
    if (await page.locator('#message').textContent() !== 'Click the button to calculate.') throw Error('Reset failed');
    await button.focus();
    await page.keyboard.press('Enter');
    if (await page.locator('#message').textContent() !== 'Total: ₱65. Clicks: 1') throw Error('Keyboard activation failed');
    await page.screenshot({ path: path.join(root, 'instructor/prelim-preview.png') });
    if (errors.length) throw Error(errors.join('; '));
    console.log(JSON.stringify({ browser: 'Microsoft Edge, headless', checks: ['console HTML loads', 'first click', 'second click', 'reload resets state', 'keyboard Enter activation'], pageErrors: errors }));
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exit(1); });

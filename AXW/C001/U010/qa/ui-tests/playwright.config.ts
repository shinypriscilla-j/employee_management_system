/**
 * playwright.config.ts for a unit's UI tests (qa-unit-ui-test). Copy next to the spec file unchanged.
 *
 * Run:  QA_BASE_URL=<UI URL> QA_API_PATTERNS=<glob of the API path, ending in the path> [QA_BROWSERS=chromium,firefox,webkit]
 *       [QA_STORAGE_STATE=<signed-in state.json>] npx playwright test
 * Results: results/playwright.json (JSON reporter) and a screenshot per test in results/artifacts/.
 */
import { defineConfig, devices } from '@playwright/test';

const DEVICE: Record<string, string> = { chromium: 'Desktop Chrome', firefox: 'Desktop Firefox', webkit: 'Desktop Safari' };
const browsers = (process.env.QA_BROWSERS || 'chromium').split(',').map((b) => b.trim()).filter(Boolean);

export default defineConfig({
  testDir: '.',
  testMatch: '*.spec.ts',
  retries: 0,
  reporter: [['list'], ['json', { outputFile: 'results/playwright.json' }]],
  outputDir: 'results/artifacts',
  use: {
    baseURL: process.env.QA_BASE_URL,
    screenshot: 'on',
    trace: 'off',
    storageState: process.env.QA_STORAGE_STATE || undefined,
  },
  projects: browsers.map((b) => ({ name: b, use: { ...devices[DEVICE[b]] } })),
});

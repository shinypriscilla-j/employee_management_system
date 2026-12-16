/**
 * fixtures.ts for a unit's UI tests (qa-unit-ui-test). Copy next to the spec file unchanged.
 *
 * Works for any web UI. The `api` fixture controls the calls the BROWSER makes (single-page apps, or any page that
 * fetches from the browser). A server-rendered page calls its API from the server, out of the browser's reach: its
 * failure states need the API stopped or stubbed on the server side (an Environment need), not this fixture.
 *
 * Each test names its test case with tc():
 *   test('TU01 Positive even', tc({ id: 'TU01', covers: 'AC-01/Positive even', source: 'E02 · UI §4', group: 'Accepted' }), …)
 *   tc({ …, manual: 'Listen with a screen reader: the message is announced' })   // a part left for a person
 *   test.skip('TU27 Timeout', tc({ …, blocked: 'No timeout value (owner: Architect)' }), async () => {})   // can't run yet
 * scripts/pw_to_results.py turns Playwright's JSON report into results/results.json from these annotations.
 */
import { test as base, expect, type Page, type Route } from '@playwright/test';

export { expect };

export type Case = { id: string; covers: string; source: string; group: string; manual?: string; blocked?: string };

/** The test case a test runs, as Playwright annotations. */
export function tc(c: Case) {
  const annotation = [
    { type: 'case', description: c.id },
    { type: 'covers', description: c.covers },
    { type: 'source', description: c.source },
    { type: 'group', description: c.group },
  ];
  if (c.manual) annotation.push({ type: 'manual', description: c.manual });
  if (c.blocked) annotation.push({ type: 'blocked', description: c.blocked });
  return { annotation };
}

// The API calls the screen makes: QA_API_PATTERNS, comma-separated globs, e.g. **/odd-even-checks.
const patterns = (process.env.QA_API_PATTERNS || '**/*').split(',').map((p) => p.trim()).filter(Boolean);

/** Control the screen's API calls in one test. Every method affects only this page. */
export class Api {
  held: Route[] = [];
  constructor(private page: Page) {}

  private async route(handler: (route: Route) => unknown) {
    for (const p of patterns) await this.page.route(p, handler);
  }

  /** The API can't be reached: every call fails at the network level. */
  async down() {
    await this.route((r) => r.abort('connectionrefused'));
  }

  /** The API answers with this status (e.g. 500) and body. */
  async status(code: number, body = '{}', contentType = 'application/json') {
    await this.route((r) => r.fulfill({ status: code, body, headers: { 'Content-Type': contentType } }));
  }

  /** Calls wait until release(): use for the Loading state and actions during loading. */
  async hold() {
    await this.route((r) => {
      this.held.push(r);
    });
  }

  /** Let every held call go through to the real API. Returns how many were held. */
  async release() {
    const held = this.held;
    this.held = [];
    for (const r of held) await r.continue();
    return held.length;
  }

  /** Stop intercepting: calls go to the real API again. */
  async restore() {
    for (const p of patterns) await this.page.unroute(p);
  }

  /** Calls made so far while held (a second press while loading should add none). */
  count() {
    return this.held.length;
  }
}

type Seen = { method: string; url: string; body: string | null }[];

export const test = base.extend<{ api: Api; requestsSeen: Seen }>({
  api: async ({ page }, use) => {
    await use(new Api(page));
  },
  /** Every request the screen sends to the API: method, url and body text. */
  requestsSeen: async ({ page }, use) => {
    const seen: Seen = [];
    const re = patterns.map((p) => new RegExp('^' + p.split('**').map((s) => s.split('*').map(escape).join('[^/]*')).join('.*') + '$'));
    page.on('request', (r) => {
      const url = r.url().split('?')[0];
      if (re.some((x) => x.test(url))) seen.push({ method: r.method(), url: r.url(), body: r.postData() });
    });
    await use(seen);
  },
});

function escape(s: string) {
  return s.replace(/[.+?^${}()|[\]\\]/g, '\\$&');
}

/**
 * UI tests for AXW-C001-U010, Odd or Even Checker, from the approved test cases v3 (TU01–TU33). Built by
 * qa-unit-ui-test from templates/ui_test_template.spec.ts. Elements are found by role and name as UI §4 names them.
 * Run with fixtures.ts and playwright.config.ts next to this file (see the config for the command).
 */
import { readFileSync } from 'node:fs';
import { test, expect, tc } from './fixtures';
import type { Page } from '@playwright/test';

// ---- From ui-design.md §4 and the test cases ----
const SCREEN = {
  path: '/',
  heading: 'Odd or Even Checker',
  field: 'Number',
  primary: 'Check',
  secondary: 'Clear',
  failureText: 'Something went wrong. Please try again.',
};
const MSG: Record<string, string> = {
  'OEC-4001': 'Please enter a number',
  'OEC-4002': 'Please enter a valid number',
  'OEC-4003': 'Please enter a whole number',
};
const EARLIER = '7 is an Odd number';
const ANY_RESULT = /is an (Even|Odd) number$/;

// Guard: the file won't load while a placeholder is left in a quoted string (this header comment is not checked).
const code = readFileSync(__filename, 'utf8').split('*/').slice(1).join('*/');
const left = (code.match(/(['"`])(?:\\.|(?!\1)[^\n])*\1/g) || []).flatMap((s) => s.match(/<[A-Za-z][^<>\n]*>/g) || []);
if (left.length) throw new Error(`fill these placeholders from the design and the test cases first: ${[...new Set(left)]}`);

async function openScreen(page: Page) {
  await page.goto(SCREEN.path);
  await expect(page.getByRole('heading', { name: SCREEN.heading })).toBeVisible();
}

const number = (page: Page) => page.getByRole('textbox', { name: SCREEN.field });
const checkBtn = (page: Page) => page.getByRole('button', { name: SCREEN.primary, exact: true });
const clearBtn = (page: Page) => page.getByRole('button', { name: SCREEN.secondary, exact: true });

async function check(page: Page, value: string) {
  await number(page).fill(value);
  await checkBtn(page).click();
}

/** ui-tasks E01 fixture 'Earlier result 7'. */
async function earlierResult7(page: Page) {
  await openScreen(page);
  await check(page, '7');
  await expect(page.getByText(EARLIER, { exact: true })).toBeVisible();
}

/** The message shows under the Number field. */
async function belowNumber(page: Page, text: string) {
  const f = (await number(page).boundingBox())!;
  const m = (await page.getByText(text, { exact: true }).boundingBox())!;
  expect(m.y, `'${text}' is not under the Number field`).toBeGreaterThanOrEqual(f.y + f.height);
}

const errorBody = (code: string, message: string) =>
  JSON.stringify({ error: { code, message, correlationId: 'qa-ui', timestamp: '2026-12-16T10:00:00Z' } });

// ---- Accepted (Given: Earlier result 7) ----
const ACCEPTED: [string, string, string, string, string][] = [
  ['TU01', 'Positive even', '8', '8 is an Even number', 'AC-01/Positive even, BR-01, FR-01'],
  ['TU02', 'Positive odd', '7', '7 is an Odd number', 'AC-01/Positive odd, BR-01'],
  ['TU03', 'Zero is even', '0', '0 is an Even number', 'AC-01/Zero, BR-02'],
  ['TU04', 'Negative odd', '-3', '-3 is an Odd number', 'AC-01/Negative odd, BR-03'],
  ['TU05', 'Negative even', '-4', '-4 is an Even number', 'AC-01/Negative even, BR-03'],
  ['TU06', 'Negative zero shown as 0', '-0', '0 is an Even number', 'AC-01/Negative zero, BR-09'],
  ['TU07', 'Spaces before and after', ' 5 ', '5 is an Odd number', 'AC-01/Spaces before and after, BR-08'],
  ['TU08', 'Leading plus', '+5', '5 is an Odd number', 'AC-01/Leading plus, BR-08, BR-09'],
  ['TU09', 'Leading zeros', '007', '7 is an Odd number', 'AC-01/Leading zeros, BR-09'],
];

for (const [id, title, entry, shown, covers] of ACCEPTED) {
  test(`${id} ${title}`, tc({ id, covers, source: 'E02 · UI §4 Result', group: 'Accepted' }), async ({ page }) => {
    await earlierResult7(page);
    await check(page, entry);
    await expect(page.getByText(shown, { exact: true })).toBeVisible();
    if (shown !== EARLIER) await expect(page.getByText(EARLIER, { exact: true })).toHaveCount(0);
    await expect(page.getByText(ANY_RESULT)).toHaveCount(1);
    await expect(number(page)).toHaveValue(entry);
  });
}

test('TU10 Very long number shown in full',
  tc({ id: 'TU10', covers: 'AC-01/Beyond standard integer range, BR-07', source: 'E02 · UI §4 Result · UI §5 Edge Cases', group: 'Accepted' }),
  async ({ page }) => {
    const big = '123456789012345678901234567890';
    await earlierResult7(page);
    await check(page, big);
    const r = page.getByText(`${big} is an Even number`, { exact: true });
    await expect(r).toBeVisible();
    const box = (await r.boundingBox())!;
    const vw = page.viewportSize()!.width;
    expect(box.x >= 0 && box.x + box.width <= vw, `result overflows the screen: ${JSON.stringify(box)}, width ${vw}`).toBe(true);
    await expect(number(page)).toHaveValue(big);
  });

// ---- Refused (Given: Earlier result 7) ----
const REFUSED: [string, string, string, string, string][] = [
  ['TU11', 'Empty entry', '', 'OEC-4001', 'AC-02/Empty, BR-04, FR-02, OEC-4001'],
  ['TU12', 'Only spaces', '   ', 'OEC-4001', 'AC-02/Only spaces, BR-04'],
  ['TU13', 'Letters', 'abc', 'OEC-4002', 'AC-02/Letters, BR-05, OEC-4002'],
  ['TU14', 'Symbols', '#', 'OEC-4002', 'AC-02/Symbols, BR-05'],
  ['TU15', 'Scientific notation', '1e3', 'OEC-4002', 'AC-02/Scientific notation, BR-10'],
  ['TU16', 'Thousands separator', '1,000', 'OEC-4002', 'AC-02/Thousands separator, BR-10'],
  ['TU17', 'Space inside the number', '1 000', 'OEC-4002', 'AC-02/Space inside the number, BR-10'],
  ['TU18', 'Decimal', '4.5', 'OEC-4003', 'AC-02/Decimal, BR-06, OEC-4003'],
  ['TU19', 'Decimal with zero fraction', '4.0', 'OEC-4003', 'AC-02/Decimal with zero fraction, BR-06'],
];

for (const [id, title, entry, code, covers] of REFUSED) {
  test(`${id} ${title}`, tc({ id, covers, source: 'E02 · UI §8', group: 'Refused' }), async ({ page }) => {
    await earlierResult7(page);
    await check(page, entry);
    await expect(page.getByText(MSG[code], { exact: true })).toBeVisible();
    await belowNumber(page, MSG[code]);
    await expect(number(page)).toHaveValue(entry);
    await expect(page.getByText(ANY_RESULT)).toHaveCount(0);
    await expect(number(page)).toBeFocused();
  });
}

// ---- Clear ----
test('TU20 Clear a result', tc({ id: 'TU20', covers: 'AC-03, FR-03', source: 'E02 Clear · UI §4', group: 'Clear' }), async ({ page }) => {
  await earlierResult7(page);
  await clearBtn(page).click();
  await expect(number(page)).toHaveValue('');
  await expect(page.getByText(ANY_RESULT)).toHaveCount(0);
  for (const m of [...Object.values(MSG), SCREEN.failureText]) await expect(page.getByText(m, { exact: true })).toHaveCount(0);
});

test('TU21 Clear a refusal', tc({ id: 'TU21', covers: 'AC-03', source: 'E02 Clear after a refusal', group: 'Clear' }), async ({ page }) => {
  await openScreen(page);
  await check(page, 'abc');
  await expect(page.getByText(MSG['OEC-4002'], { exact: true })).toBeVisible();
  await clearBtn(page).click();
  await expect(number(page)).toHaveValue('');
  await expect(page.getByText(MSG['OEC-4002'], { exact: true })).toHaveCount(0);
});

// ---- Screen states ----
test('TU22 Empty on open', tc({ id: 'TU22', covers: 'UI §5 Empty, FR-01', source: 'F02 · UI §4', group: 'Screen states' }), async ({ page }) => {
  await openScreen(page);
  await expect(number(page)).toHaveValue('');
  await expect(checkBtn(page)).toBeVisible();
  await expect(clearBtn(page)).toBeVisible();
  await expect(page.getByText(ANY_RESULT)).toHaveCount(0);
  for (const m of [...Object.values(MSG), SCREEN.failureText]) await expect(page.getByText(m, { exact: true })).toHaveCount(0);
});

test('TU23 Loading', tc({ id: 'TU23', covers: 'UI §5 Loading, FR-01', source: 'E02 Loading · F06', group: 'Screen states' }), async ({ page, api }) => {
  await earlierResult7(page);
  await api.hold();
  await check(page, '8');
  await expect(checkBtn(page)).toBeDisabled();
  await expect(number(page)).toBeEditable();
  await expect(clearBtn(page)).toBeEnabled();
  await expect(page.getByText(EARLIER, { exact: true })).toBeVisible();
  await expect.poll(() => api.count()).toBe(1);
  await api.release();
  await expect(page.getByText('8 is an Even number', { exact: true })).toBeVisible();
  await expect(checkBtn(page)).toBeEnabled();
});

async function failedCheck(page: Page) {
  await expect(page.getByText(SCREEN.failureText, { exact: true })).toBeVisible();
  await belowNumber(page, SCREEN.failureText);
  await expect(number(page)).toHaveValue('8');
  await expect(number(page)).toBeFocused();
  await expect(page.getByText(ANY_RESULT)).toHaveCount(0);
}

test('TU24 Request not valid', tc({ id: 'TU24', covers: 'UI §5 Error, OEC-4000', source: 'E02 Request not valid · UI §8', group: 'Screen states' }), async ({ page, api }) => {
  await openScreen(page);
  await api.status(400, errorBody('OEC-4000', 'The request is not valid'));
  await check(page, '8');
  await failedCheck(page);
});

test('TU25 Internal error', tc({ id: 'TU25', covers: 'UI §5 Error, OEC-5000', source: 'E02 Internal error · UI §8', group: 'Screen states' }), async ({ page, api }) => {
  await earlierResult7(page);
  await api.status(500, errorBody('OEC-5000', 'Internal server error'));
  await check(page, '8');
  await failedCheck(page);
  await expect(page.getByText(EARLIER, { exact: true })).toHaveCount(0);
});

test('TU26 No network', tc({ id: 'TU26', covers: 'UI §5 Error (no network), D-004', source: 'E02 No answer · UI §8', group: 'Screen states' }), async ({ page, api }) => {
  await openScreen(page);
  await api.down();
  await check(page, '8');
  await failedCheck(page);
});

test.skip('TU27 Timeout',
  tc({ id: 'TU27', covers: 'UI §5 Error (timeout), D-004', source: 'UI §5 · UI §8', group: 'Screen states',
       blocked: 'No timeout value in UI §5/§8 (Gap 6) (owner: Architect, architect-unit-design)' }),
  async () => {});

// ---- Edge cases ----
test('TU28 Entry kept as typed', tc({ id: 'TU28', covers: 'BR-08, BR-09', source: 'UI §5 Edge Cases · F03', group: 'Edge cases' }), async ({ page }) => {
  await openScreen(page);
  await check(page, '+007');
  await expect(page.getByText('7 is an Odd number', { exact: true })).toBeVisible();
  await expect(number(page)).toHaveValue('+007');
});

test('TU29 Latest check wins',
  tc({ id: 'TU29', covers: 'UI §5 Edge Cases (Check clicked again), FR-01', source: 'E02 Latest check wins · F03', group: 'Edge cases' }),
  async ({ page, api }) => {
    await openScreen(page);
    await api.hold();
    await check(page, '8');
    await number(page).fill('9');
    await checkBtn(page).click({ timeout: 5000 });
    await expect.poll(() => api.count()).toBe(2);
    const [first, second] = api.held;
    api.held = [];
    await Promise.all([page.waitForResponse('**/odd-even-checks'), second.continue()]);
    await Promise.all([page.waitForResponse('**/odd-even-checks'), first.continue()]);
    await expect(page.getByText('9 is an Odd number', { exact: true })).toBeVisible();
    await expect(page.getByText('8 is an Even number', { exact: true })).toHaveCount(0);
  });

test('TU30 Clear during a check',
  tc({ id: 'TU30', covers: 'UI §5 Edge Cases (Clear while in progress), AC-03', source: 'E02 Clear during a check · F05', group: 'Edge cases' }),
  async ({ page, api }) => {
    await openScreen(page);
    await api.hold();
    await check(page, '8');
    await clearBtn(page).click();
    await expect.poll(() => api.count()).toBe(1);
    await Promise.all([page.waitForResponse('**/odd-even-checks'), api.release()]);
    await expect(number(page)).toHaveValue('');
    await expect(page.getByText(ANY_RESULT)).toHaveCount(0);
  });

// ---- Responsive ----
async function column(page: Page) {
  const boxes = await Promise.all([
    page.getByRole('heading', { name: SCREEN.heading }).boundingBox(), number(page).boundingBox(),
    checkBtn(page).boundingBox(), clearBtn(page).boundingBox(),
  ]);
  const b = boxes.map((x) => x!);
  const left = Math.min(...b.map((x) => x.x));
  const right = Math.max(...b.map((x) => x.x + x.width));
  return { boxes: b, left, right };
}

async function singleColumn(page: Page) {
  const [h, f, c, k] = (await column(page)).boxes;
  expect(h.y + h.height <= f.y + 1, `heading not above the field: ${JSON.stringify([h, f])}`).toBe(true);
  expect(f.y + f.height <= Math.min(c.y, k.y) + 1, `field not above the buttons: ${JSON.stringify([f, c, k])}`).toBe(true);
}

test('TU31 Mobile layout', tc({ id: 'TU31', covers: 'UI §6 Mobile', source: 'E02 Mobile · F07', group: 'Responsive' }), async ({ page }) => {
  await page.setViewportSize({ width: 375, height: 800 });
  await openScreen(page);
  await singleColumn(page);
  const { boxes: [, f, c, k], left, right } = await column(page);
  expect(left > 0 && 375 - right > 0, `no side margins: column ${left}–${right} of 375`).toBe(true);
  expect(Math.abs(left - (375 - right)), `side margins differ: ${left} vs ${375 - right}`).toBeLessThanOrEqual(2);
  expect(Math.abs(f.width - (right - left)), `field not full width of the column: ${f.width} vs ${right - left}`).toBeLessThanOrEqual(1);
  expect(Math.abs(c.y - k.y), `Check and Clear not side by side`).toBeLessThanOrEqual(1);
});

async function desktopLayout(page: Page, width: number) {
  await page.setViewportSize({ width, height: 900 });
  await openScreen(page);
  await singleColumn(page);
  const { left, right } = await column(page);
  expect(right - left, `column wider than 480px`).toBeLessThanOrEqual(480);
  expect(Math.abs(left - (width - right)), `not centred: margins ${left} vs ${width - right}`).toBeLessThanOrEqual(2);
}

test('TU32 Tablet layout', tc({ id: 'TU32', covers: 'UI §6 Tablet', source: 'UI §6 · F07', group: 'Responsive' }), async ({ page }) => {
  await desktopLayout(page, 768);
});

test('TU33 Desktop layout', tc({ id: 'TU33', covers: 'UI §6 Desktop', source: 'E02 Desktop · F07', group: 'Responsive' }), async ({ page }) => {
  await desktopLayout(page, 1280);
});

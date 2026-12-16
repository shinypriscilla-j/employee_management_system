"""conftest.py for a unit's UI tests (qa-unit-ui-test). Copy into $RUN/ui-tests/ unchanged.

Needs: pip install pytest-playwright  &&  python -m playwright install chromium
Run:   pytest $RUN/ui-tests --base-url <UI URL> [--browser chromium --browser firefox ...] \
           --api-pattern "**/<api path>" [--api-pattern "**/<another path>"] --target-kind deployed \
           [--storage-state <signed-in state.json>]

Works for any web UI. The `api` fixture controls the calls the BROWSER makes (single-page apps, or any page that
fetches from the browser). A server-rendered page calls its API from the server, out of the browser's reach: its
failure states need the API stopped or stubbed on the server side (an Environment need), not this fixture.

Each test is tagged with its test case:
    @pytest.mark.case("TU01", covers="AC-01/<row>, FR-01", source="E02 · UI §4")
    @pytest.mark.manual("Listen with a screen reader: the message is announced")   # optional, a part left for a person
    @pytest.mark.blocked("Q-001 — accessibility target (owner: Product Owner)")     # optional, not run
Results (one row per test and browser) go to <test dir>/results/results.json; screenshots to results/evidence/.
"""
import fnmatch
import json
from datetime import datetime, timezone
from pathlib import Path

import pytest

ROWS = []
STARTED = datetime.now(timezone.utc).isoformat()


def pytest_addoption(parser):
    parser.addoption("--api-pattern", action="append", default=[],
                     help="glob for the API calls the screen makes (repeat for several), e.g. **/api/v1/orders*")
    parser.addoption("--storage-state", default=None,
                     help="a Playwright storage-state file of a signed-in QA account, for screens behind sign-in")
    parser.addoption("--target-kind", default="deployed", choices=["deployed", "local", "prototype"])


def pytest_configure(config):
    config.addinivalue_line("markers", "case(id, covers, source): the test case this test runs")
    config.addinivalue_line("markers", "manual(note): part of the case a person must still check")
    config.addinivalue_line("markers", "blocked(reason): the case can't run yet")


def pytest_collection_modifyitems(items):
    for item in items:
        m = item.get_closest_marker("blocked")
        if m:
            item.add_marker(pytest.mark.skip(reason="BLOCKED: " + m.args[0]))


# ---------- API control: the states a deployed screen can only show when the API misbehaves ----------

class Api:
    """Control the screen's API calls in one test. Every method affects only this page."""

    def __init__(self, page, patterns):
        self.page, self.patterns, self.held = page, patterns or ["**/*"], []

    def _route(self, handler):
        for p in self.patterns:
            self.page.route(p, handler)

    def down(self):
        """The API can't be reached: every call fails at the network level."""
        self._route(lambda route: route.abort("connectionrefused"))

    def status(self, code, body="{}", content_type="application/json"):
        """The API answers with this status (e.g. 500) and body."""
        self._route(lambda route: route.fulfill(status=code, body=body, headers={"Content-Type": content_type}))

    def hold(self):
        """Calls wait until release(): use for the Loading state and actions during loading."""
        self._route(lambda route: self.held.append(route))

    def release(self):
        """Let every held call go through to the real API."""
        held, self.held = self.held, []
        for route in held:
            route.continue_()
        return len(held)

    def restore(self):
        """Stop intercepting: calls go to the real API again."""
        for p in self.patterns:
            self.page.unroute(p)

    def count(self):
        """Calls made so far while held (a second press while loading should add none)."""
        return len(self.held)


@pytest.fixture
def api(page, pytestconfig):
    return Api(page, pytestconfig.getoption("--api-pattern"))


@pytest.fixture
def requests_seen(page, pytestconfig):
    """Every request the screen sends to the API: list of (method, url, body text)."""
    seen, patterns = [], pytestconfig.getoption("--api-pattern") or ["**/*"]
    page.on("request", lambda r: seen.append((r.method, r.url, r.post_data))
            if any(fnmatch.fnmatch(r.url.split("?")[0], p) for p in patterns) else None)
    return seen


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, pytestconfig):
    """Sign-in: start every test from the saved state of a signed-in QA account, when one is given."""
    state = pytestconfig.getoption("--storage-state")
    return {**browser_context_args, **({"storage_state": state} if state else {})}


# ---------- results and evidence ----------

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "setup" and rep.skipped:
        _record(item, rep, None)
    if rep.when != "call":
        return
    shot = None
    page = item.funcargs.get("page")
    if page is not None:
        ev = Path(item.fspath).parent / "results" / "evidence"
        ev.mkdir(parents=True, exist_ok=True)
        browser = item.funcargs.get("browser_name", "browser")
        case = item.get_closest_marker("case")
        shot = ev / f"{case.args[0] if case else item.originalname}_{browser}.png"
        try:
            page.screenshot(path=str(shot), full_page=True)
        except Exception:
            shot = None
    _record(item, rep, shot)


def _record(item, rep, shot):
    case = item.get_closest_marker("case")
    manual = item.get_closest_marker("manual")
    blocked = item.get_closest_marker("blocked")
    if rep.skipped:
        result = "blocked" if blocked else "skipped"
    else:
        result = "pass" if rep.passed else "fail"
    error = None
    if rep.failed:
        text = str(rep.longrepr)
        error = next((l.strip() for l in text.splitlines() if l.strip().startswith(("E ", "AssertionError"))), text[-400:])
    doc = (item.function.__doc__ or "").strip().splitlines()
    ROWS.append({
        "id": case.args[0] if case else item.name,
        "title": doc[0] if doc else item.name,
        "covers": case.kwargs.get("covers", "") if case else "",
        "source": case.kwargs.get("source", "") if case else "",
        "group": getattr(item.module, "GROUPS", {}).get(case.args[0] if case else "", item.module.__name__),
        "browser": item.funcargs.get("browser_name", item.callspec.params.get("browser_name", "") if hasattr(item, "callspec") else ""),
        "result": result,
        "error": error,
        "manual": manual.args[0] if manual else None,
        "blocked_reason": blocked.args[0] if blocked else None,
        "screenshot": f"evidence/{shot.name}" if shot else None,
        "duration_s": round(getattr(rep, "duration", 0), 2),
    })


def pytest_sessionfinish(session):
    if not ROWS or not session.items:
        return
    out = Path(session.items[0].fspath).parent / "results"
    out.mkdir(parents=True, exist_ok=True)
    cfg = session.config
    (out / "results.json").write_text(json.dumps({
        "target": cfg.getoption("--base-url", default=None),
        "target_kind": cfg.getoption("--target-kind"),
        "browsers": sorted({r["browser"] for r in ROWS if r["browser"]}),
        "runner": "pytest-playwright",
        "started": STARTED,
        "finished": datetime.now(timezone.utc).isoformat(),
        "results": ROWS,
    }, indent=1))

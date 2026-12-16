"""UI tests for AXW-C001-U010, Odd or Even Checker, from the approved test cases v3 (TU01–TU33). Built by
qa-unit-ui-test from templates/ui_test_template.py. Elements are found by role and name as UI §4 names them.

Run:  pytest . --base-url <UI URL> --api-pattern "**/odd-even-checks" --target-kind <kind> --browser chromium
"""
import json
import re

import pytest
from playwright.sync_api import Page, expect

# ---- From ui-design.md §4 and test-cases.md ----
SCREEN = {
    "path": "/",
    "heading": "Odd or Even Checker",
    "fields": {"Number": "textbox"},
    "primary": "Check",
    "secondary": "Clear",
    "failure_text": "Something went wrong. Please try again.",
}
MSG = {"OEC-4001": "Please enter a number", "OEC-4002": "Please enter a valid number",
       "OEC-4003": "Please enter a whole number"}
EARLIER = "7 is an Odd number"
ANY_RESULT = re.compile(r"is an (Even|Odd) number$")
GROUPS = {**{f"TU{i:02d}": "Accepted" for i in range(1, 11)}, **{f"TU{i:02d}": "Refused" for i in range(11, 20)},
          "TU20": "Clear", "TU21": "Clear", **{f"TU{i}": "Screen states" for i in range(22, 28)},
          "TU28": "Edge cases", "TU29": "Edge cases", "TU30": "Edge cases",
          "TU31": "Responsive", "TU32": "Responsive", "TU33": "Responsive"}

# Guard: the file won't load while a placeholder is left (the module docstring is not checked).
_LEFT = sorted(set(re.findall(r"<[A-Za-z][^<>\n]*>", open(__file__).read().split('"""', 2)[2].split("# Guard:")[0])))
if _LEFT:
    raise RuntimeError(f"fill these placeholders from the design and test-cases.md first: {_LEFT}")


def open_screen(page: Page):
    page.goto(SCREEN["path"])
    expect(page.get_by_role("heading", name=SCREEN["heading"])).to_be_visible()
    return page


def number(page):
    return page.get_by_role("textbox", name="Number")


def check_btn(page):
    return page.get_by_role("button", name=SCREEN["primary"], exact=True)


def clear_btn(page):
    return page.get_by_role("button", name=SCREEN["secondary"], exact=True)


def check(page, value):
    number(page).fill(value)
    check_btn(page).click()


def earlier_result_7(page):
    """ui-tasks E01 fixture 'Earlier result 7'."""
    open_screen(page)
    check(page, "7")
    expect(page.get_by_text(EARLIER, exact=True)).to_be_visible()


def below_number(page, text):
    """The message shows under the Number field."""
    f, m = number(page).bounding_box(), page.get_by_text(text, exact=True).bounding_box()
    assert m["y"] >= f["y"] + f["height"], f"'{text}' is not under the Number field ({m} vs {f})"


def error_body(code, message):
    return json.dumps({"error": {"code": code, "message": message, "correlationId": "qa-ui",
                                 "timestamp": "2026-12-16T10:00:00Z"}})


# ---- Accepted (Given: Earlier result 7) ----
ACCEPTED = [("TU01", "Positive even", "8", "8 is an Even number", "AC-01/Positive even, BR-01, FR-01"),
            ("TU02", "Positive odd", "7", "7 is an Odd number", "AC-01/Positive odd, BR-01"),
            ("TU03", "Zero is even", "0", "0 is an Even number", "AC-01/Zero, BR-02"),
            ("TU04", "Negative odd", "-3", "-3 is an Odd number", "AC-01/Negative odd, BR-03"),
            ("TU05", "Negative even", "-4", "-4 is an Even number", "AC-01/Negative even, BR-03"),
            ("TU06", "Negative zero shown as 0", "-0", "0 is an Even number", "AC-01/Negative zero, BR-09"),
            ("TU07", "Spaces before and after", " 5 ", "5 is an Odd number", "AC-01/Spaces before and after, BR-08"),
            ("TU08", "Leading plus", "+5", "5 is an Odd number", "AC-01/Leading plus, BR-08, BR-09"),
            ("TU09", "Leading zeros", "007", "7 is an Odd number", "AC-01/Leading zeros, BR-09")]


def _accepted(case_id, title, entry, shown, covers):
    @pytest.mark.case(case_id, covers=covers, source="E02 · UI §4 Result")
    def test(page: Page):
        earlier_result_7(page)
        check(page, entry)
        expect(page.get_by_text(shown, exact=True)).to_be_visible()
        if shown != EARLIER:
            expect(page.get_by_text(EARLIER, exact=True)).to_have_count(0)
        expect(page.get_by_text(ANY_RESULT)).to_have_count(1)
        expect(number(page)).to_have_value(entry)
    test.__doc__ = title
    return test


for _row in ACCEPTED:
    globals()[f"test_{_row[0].lower()}"] = _accepted(*_row)


@pytest.mark.case("TU10", covers="AC-01/Beyond standard integer range, BR-07", source="E02 · UI §4 Result · UI §5 Edge Cases")
def test_tu10_long_number(page: Page):
    """Very long number shown in full"""
    big = "123456789012345678901234567890"
    earlier_result_7(page)
    check(page, big)
    r = page.get_by_text(f"{big} is an Even number", exact=True)
    expect(r).to_be_visible()
    box, vw = r.bounding_box(), page.viewport_size["width"]
    assert box["x"] >= 0 and box["x"] + box["width"] <= vw, f"result overflows the screen: {box}, width {vw}"
    expect(number(page)).to_have_value(big)


# ---- Refused (Given: Earlier result 7) ----
REFUSED = [("TU11", "Empty entry", "", "OEC-4001", "AC-02/Empty, BR-04, FR-02, OEC-4001"),
           ("TU12", "Only spaces", "   ", "OEC-4001", "AC-02/Only spaces, BR-04"),
           ("TU13", "Letters", "abc", "OEC-4002", "AC-02/Letters, BR-05, OEC-4002"),
           ("TU14", "Symbols", "#", "OEC-4002", "AC-02/Symbols, BR-05"),
           ("TU15", "Scientific notation", "1e3", "OEC-4002", "AC-02/Scientific notation, BR-10"),
           ("TU16", "Thousands separator", "1,000", "OEC-4002", "AC-02/Thousands separator, BR-10"),
           ("TU17", "Space inside the number", "1 000", "OEC-4002", "AC-02/Space inside the number, BR-10"),
           ("TU18", "Decimal", "4.5", "OEC-4003", "AC-02/Decimal, BR-06, OEC-4003"),
           ("TU19", "Decimal with zero fraction", "4.0", "OEC-4003", "AC-02/Decimal with zero fraction, BR-06")]


def _refused(case_id, title, entry, code, covers):
    @pytest.mark.case(case_id, covers=covers, source="E02 · UI §8")
    def test(page: Page):
        earlier_result_7(page)
        check(page, entry)
        expect(page.get_by_text(MSG[code], exact=True)).to_be_visible()
        below_number(page, MSG[code])
        expect(number(page)).to_have_value(entry)
        expect(page.get_by_text(ANY_RESULT)).to_have_count(0)
        expect(number(page)).to_be_focused()
    test.__doc__ = title
    return test


for _row in REFUSED:
    globals()[f"test_{_row[0].lower()}"] = _refused(*_row)


# ---- Clear ----
@pytest.mark.case("TU20", covers="AC-03, FR-03", source="E02 Clear · UI §4")
def test_tu20_clear_result(page: Page):
    """Clear a result"""
    earlier_result_7(page)
    clear_btn(page).click()
    expect(number(page)).to_have_value("")
    expect(page.get_by_text(ANY_RESULT)).to_have_count(0)
    for m in [*MSG.values(), SCREEN["failure_text"]]:
        expect(page.get_by_text(m, exact=True)).to_have_count(0)


@pytest.mark.case("TU21", covers="AC-03", source="E02 Clear after a refusal")
def test_tu21_clear_refusal(page: Page):
    """Clear a refusal"""
    open_screen(page)
    check(page, "abc")
    expect(page.get_by_text(MSG["OEC-4002"], exact=True)).to_be_visible()
    clear_btn(page).click()
    expect(number(page)).to_have_value("")
    expect(page.get_by_text(MSG["OEC-4002"], exact=True)).to_have_count(0)


# ---- Screen states ----
@pytest.mark.case("TU22", covers="UI §5 Empty, FR-01", source="F02 · UI §4")
def test_tu22_empty_on_open(page: Page):
    """Empty on open"""
    open_screen(page)
    expect(number(page)).to_have_value("")
    expect(check_btn(page)).to_be_visible()
    expect(clear_btn(page)).to_be_visible()
    expect(page.get_by_text(ANY_RESULT)).to_have_count(0)
    for m in [*MSG.values(), SCREEN["failure_text"]]:
        expect(page.get_by_text(m, exact=True)).to_have_count(0)


@pytest.mark.case("TU23", covers="UI §5 Loading, FR-01", source="E02 Loading · F06")
def test_tu23_loading(page: Page, api):
    """Loading"""
    earlier_result_7(page)
    api.hold()
    check(page, "8")
    expect(check_btn(page)).to_be_disabled()
    expect(number(page)).to_be_editable()
    expect(clear_btn(page)).to_be_enabled()
    expect(page.get_by_text(EARLIER, exact=True)).to_be_visible()
    with page.expect_response("**/odd-even-checks"):
        api.release()
    expect(page.get_by_text("8 is an Even number", exact=True)).to_be_visible()
    expect(check_btn(page)).to_be_enabled()


def failed_check(page):
    expect(page.get_by_text(SCREEN["failure_text"], exact=True)).to_be_visible()
    below_number(page, SCREEN["failure_text"])
    expect(number(page)).to_have_value("8")
    expect(number(page)).to_be_focused()
    expect(page.get_by_text(ANY_RESULT)).to_have_count(0)


@pytest.mark.case("TU24", covers="UI §5 Error, OEC-4000", source="E02 Request not valid · UI §8")
def test_tu24_request_not_valid(page: Page, api):
    """Request not valid"""
    open_screen(page)
    api.status(400, error_body("OEC-4000", "The request is not valid"))
    check(page, "8")
    failed_check(page)


@pytest.mark.case("TU25", covers="UI §5 Error, OEC-5000", source="E02 Internal error · UI §8")
def test_tu25_internal_error(page: Page, api):
    """Internal error"""
    earlier_result_7(page)
    api.status(500, error_body("OEC-5000", "Internal server error"))
    check(page, "8")
    failed_check(page)
    expect(page.get_by_text(EARLIER, exact=True)).to_have_count(0)


@pytest.mark.case("TU26", covers="UI §5 Error (no network), D-004", source="E02 No answer · UI §8")
def test_tu26_no_network(page: Page, api):
    """No network"""
    open_screen(page)
    api.down()
    check(page, "8")
    failed_check(page)


@pytest.mark.case("TU27", covers="UI §5 Error (timeout), D-004", source="UI §5 · UI §8")
@pytest.mark.blocked("No timeout value in UI §5/§8 (Gap 6) (owner: Architect, architect-unit-design)")
def test_tu27_timeout(page: Page):
    """Timeout"""


# ---- Edge cases ----
@pytest.mark.case("TU28", covers="BR-08, BR-09", source="UI §5 Edge Cases · F03")
def test_tu28_entry_kept(page: Page):
    """Entry kept as typed"""
    open_screen(page)
    check(page, "+007")
    expect(page.get_by_text("7 is an Odd number", exact=True)).to_be_visible()
    expect(number(page)).to_have_value("+007")


@pytest.mark.case("TU29", covers="UI §5 Edge Cases (Check clicked again), FR-01", source="E02 Latest check wins · F03")
def test_tu29_latest_check_wins(page: Page, api):
    """Latest check wins"""
    open_screen(page)
    api.hold()
    check(page, "8")
    number(page).fill("9")
    check_btn(page).click(timeout=5000)
    expect.poll(lambda: len(api.held)).to_be(2)
    first, second = api.held
    api.held = []
    with page.expect_response("**/odd-even-checks"):
        second.continue_()
    with page.expect_response("**/odd-even-checks"):
        first.continue_()
    expect(page.get_by_text("9 is an Odd number", exact=True)).to_be_visible()
    expect(page.get_by_text("8 is an Even number", exact=True)).to_have_count(0)


@pytest.mark.case("TU30", covers="UI §5 Edge Cases (Clear while in progress), AC-03", source="E02 Clear during a check · F05")
def test_tu30_clear_during_check(page: Page, api):
    """Clear during a check"""
    open_screen(page)
    api.hold()
    check(page, "8")
    clear_btn(page).click()
    with page.expect_response("**/odd-even-checks"):
        api.release()
    expect(number(page)).to_have_value("")
    expect(page.get_by_text(ANY_RESULT)).to_have_count(0)


# ---- Responsive ----
def column(page):
    boxes = [page.get_by_role("heading", name=SCREEN["heading"]).bounding_box(), number(page).bounding_box(),
             check_btn(page).bounding_box(), clear_btn(page).bounding_box()]
    left = min(b["x"] for b in boxes)
    right = max(b["x"] + b["width"] for b in boxes)
    return boxes, left, right


def single_column(page):
    h, f, c, k = column(page)[0]
    assert h["y"] + h["height"] <= f["y"] + 1, f"heading not above the field: {h} {f}"
    assert f["y"] + f["height"] <= min(c["y"], k["y"]) + 1, f"field not above the buttons: {f} {c} {k}"


@pytest.mark.case("TU31", covers="UI §6 Mobile", source="E02 Mobile · F07")
def test_tu31_mobile(page: Page):
    """Mobile layout"""
    page.set_viewport_size({"width": 375, "height": 800})
    open_screen(page)
    single_column(page)
    (h, f, c, k), left, right = column(page)
    assert left > 0 and 375 - right > 0, f"no side margins: column {left}–{right} of 375"
    assert abs(left - (375 - right)) <= 2, f"side margins differ: {left} vs {375 - right}"
    assert abs(f["width"] - (right - left)) <= 1, f"field not full width of the column: {f['width']} vs {right - left}"
    assert abs(c["y"] - k["y"]) <= 1, f"Check and Clear not side by side: {c} {k}"


def desktop_layout(page, width):
    page.set_viewport_size({"width": width, "height": 900})
    open_screen(page)
    single_column(page)
    _, left, right = column(page)
    assert right - left <= 480, f"column wider than 480px: {right - left}"
    assert abs(left - (width - right)) <= 2, f"not centred: margins {left} vs {width - right}"


@pytest.mark.case("TU32", covers="UI §6 Tablet", source="UI §6 · F07")
def test_tu32_tablet(page: Page):
    """Tablet layout"""
    desktop_layout(page, 768)


@pytest.mark.case("TU33", covers="UI §6 Desktop", source="E02 Desktop · F07")
def test_tu33_desktop(page: Page):
    """Desktop layout"""
    desktop_layout(page, 1280)

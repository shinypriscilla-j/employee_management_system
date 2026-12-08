# Readiness – AXW-C001-U011 odd-or-even-checker

**Not ready**: 0 blocker · 0 major · 0 minor
ui-design.md does not link its screens to the HTML mockup: §2 Screens and the §4 Screen 1 mock-up link are still template placeholders, so the spec review was not run.

| | |
|---|---|
| **Type** | API + UI |
| **Date** | 2026-12-08 |
| **Checked by** | @shinypriscilla-j |
| **Status** | designed, unchanged · signal `blocking` |
| **Model** | spec review: not run |
| **Documents** | [intent.md](https://github.com/shinypriscilla-j/employee_management_system/blob/aa32f40fbc557683444e7fc53fb249cb7fb34129/AXW/C001/U011/intent.md) · [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/a8bee3a7d7d7eee21f682fe2156220f0802232ba/AXW/C001/U011/requirements.md) · [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/1e3e73866d352341a7188bdfcf0d16d4aaebdee9/AXW/C001/U011/api/api-design.md) · [openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/3c1311bffb689a3e6fb8d8a673b270c4af8b3869/AXW/C001/U011/contracts/openapi.yaml) · [ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/859757c9f66c3bf286f76e6a5d66136a5e4883f1/AXW/C001/U011/ui/ui-design.md) · [screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/219c642774defefcc96828366afa96292c6b0245/AXW/C001/U011/contracts/screens.html) |

## Completeness

| Missing or incomplete | Detail |
|---|---|
| ui-design.md §2 Screens | still the `<screens link>` placeholder; the mockup is linked only under Prototype |
| ui-design.md §4 Screen 1 Mock-up | no Mock-up row linking a `contracts/` path; a Figma Frame row with the `<Figma frame link>` placeholder instead |

## Next step

- **architect-unit-design:** ui-design.md §2 Screens and §4 Screen 1 Mock-up – link `contracts/screens.html` (and its frames); remove the unused Figma placeholders.

Then re-run ba-unit-readiness.

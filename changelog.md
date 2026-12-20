# Cypherlicious changelog

## [0.3.5](Cypherlicious_v0.3.5.HTML) · Stability and usability

- An incomplete numeric limit now stays invalid after switching object types, undoing edits or restoring a draft. Re-enter a number or choose **Clear limit** to request all rows. Count still works independently.
- Reports now offer **Copy editable** and **Copy Cypher only**. Editable copies preserve the existing restore comment. Both formats may include typed values. The manual copy dialog follows the same choice.
- Advanced queries distinguish local checks from deployment compatibility. Invalid SKIP and LIMIT values link to the relevant field. Other compiler errors remain in the preview.
- All eight offline Chromium regression tests passed, including 322 report round trips and 82 object/count cases. See the [roadmap](roadmap.md) for coverage and remaining checks.

**Upgrading locally** — Export saved queries and preserve the current draft before opening the new file. Browsers can isolate storage by file path. The original index.html and clipboard and save format versions are unchanged.

## 0.3.4 · Reviewed baseline

The uploaded file matched index.html byte for byte. The baseline review identified an incomplete limit becoming unlimited after switching types. Four regression tests passed and one reproduced that bug.

SHA-256 `9493f2ceb576cfa77f6feefdb489874cbab996a839151cd18a3a75545677a85b`

## Release practice

Keep prior HTML files intact. Give every revised build a new number in the filename, title and header. Update both Markdown files with each release. Get explicit permission before removing code or functionality.

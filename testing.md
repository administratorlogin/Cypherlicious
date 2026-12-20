# Regression testing · 3.3.6

All 11 tests passed in offline Chromium. Run the [test suite](review_test.py) with Python, Playwright and a local Chromium installation.

```sh
python review_test.py Cypherlicious_v3.3.6.HTML
```

- Layout checks cover five initial widths from 320 to 1280 pixels and duplicate IDs.
- The library checks restore 322 reports to the same ID with nonempty previews. All six adjustable reports also preserve a custom window and query text.
- The 82 unfiltered Objects and Count cases preserve query text across editable copies.
- Three limit checks cover bounds, unfinished input across types, history, clearing and in-memory draft restoration.
- Clipboard tests simulate success and denial for the report workflow.
- Two Advanced tests cover validation focus, scope, aliases, step navigation and editable restore.
- Graph-change tests replace both confirmation and window opening with local stubs. Cancel blocked all seven launches and acceptance reached the stub once.

The suite loads HTML in memory. It does not verify native clipboard permissions, actual file storage, real phone browsers, BloodHound execution, query speed or the correctness of returned data. See [known issues](known-issues.md).

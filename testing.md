# Regression testing · 3.3.8

All 22 tests passed in offline Chromium. Run the [test suite](review_test.py) with Python, Playwright and a local Chromium installation. Keep Cypherlicious_v3.3.6.HTML and Cypherlicious_v3.3.7.HTML beside the test script for the cross-version test.

```sh
python review_test.py Cypherlicious_v3.3.8.HTML
```

- Layout checks cover five initial widths from 320 to 1280 pixels and duplicate IDs.
- The library checks restore 322 reports to the same ID with nonempty previews. All six adjustable reports also preserve a custom window and query text.
- The 82 unfiltered Objects and Count cases preserve query text across editable copies.
- Three limit checks cover bounds, unfinished input across types, history, clearing and in-memory draft restoration.
- Clipboard tests simulate success and denial for the report workflow.
- Two Advanced tests cover validation focus, scope, aliases, step navigation and editable restore.
- Graph-change tests replace both confirmation and window opening with local stubs. Cancel blocked all seven launches and acceptance reached the stub once.

- Group tests cover parentheses, empty and malformed groups, the depth cap, undo and redo, and page width at 320, 375, 390 and 768 CSS pixels.
- Property tests check a node alias and retention of manually entered values. Fold tests cover jump navigation and error focus.
- A saved entry and clipboard payload generated in 3.3.6 restored with identical text. A grouped 3.3.8 query survived saved-entry and draft restoration.

- Keyboard and pointer tests select variables, properties and functions. Inline checks cover unknown names, user-defined properties, advisory types and sorting after alias changes.
- Duplicate actions use independent copies and support undo. Navigation opens the folded card containing an error.
- Preview checks cover widths from 320 to 1440 CSS pixels. A grouped save and clipboard payload created in 3.3.7 restored with identical text.

The suite loads HTML in memory. It does not verify native clipboard permissions, actual file storage, real phone browsers, BloodHound execution, query speed or the correctness of returned data. See [known issues](known-issues.md).

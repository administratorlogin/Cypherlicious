# Regression testing · 3.5.1

All 49 tests passed in offline Chromium. Run the [test suite](review_test.py) with Python, Playwright and a local Chromium installation. Keep the 3.3.6, 3.3.7, 3.3.8 and 3.3.9 HTML files beside the test script for the cross-version test.

```sh
python review_test.py index.html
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

- The complete catalog and report data blocks match 3.3.8. The 322 IDs contain 320 distinct trimmed bodies and no empty display descriptions.
- Tests combine filters, clear searches, paginate and check all three views at five widths. They exercise draft cancellation, return focus, reference search, template copy and Markdown copy.
- Personal organization tests cover tags, notes, stars, malformed imports and collection merging. An offline synthetic origin also verified persistence across reloads and JSON transfer between two isolated profiles.

- Outline tests move a step out of scope, verify the error, undo and redo the move, then restore order with the keyboard. A 20-step draft exercises edge scrolling and Escape cancellation at 320 CSS pixels.
- Preview tests check alias propagation, projected names, expected types, expression order, folded navigation and unchanged clipboard text.
- The 3.3.9 catalog and report block matches exactly. A saved entry, clipboard payload and starred collection with notes transfer from 3.3.9.

The suite loads HTML in memory. It does not verify native clipboard permissions, actual file storage, real phone browsers, BloodHound execution, query speed or the correctness of returned data. See [known issues](known-issues.md).


## 3.5.1 checks

All 322 library entries were recognized. Two pairs share query text. The importer asks for a source when a plain query matches a pair.

| Original library bodies | Entries | Offline verification |
| --- | ---: | --- |
| Basic builder | 2 | Compile, render, regenerate and restore an editable clipboard copy |
| Advanced builder | 116 | Same checks, including preservation of the compiled query after reopening |
| Text editor | 204 | A reason is supplied and the editor retains the exact body |

The **118 visual conversions** count catalog records, including duplicates. Visual regeneration can change formatting. These checks cover no live database execution.

Five additional tests cover the catalog, the 375-pixel report workflow, nested groups with OPTIONAL MATCH, aliases and return order, quoted comment markers, malformed restore data, comment preservation, multiple statements, cancellation, duplicate source selection and undo. Run the catalog check alone with `python review_test.py index.html Builder.test_import_coverage`.

## 3.5.0 checks

Six additional tests check the editor and backup workflows. All 322 report texts survived editor preview and saved-state compilation. The seven known graph-changing examples and a free-form sample were intercepted by stubbed launch confirmation. No query was executed.

The report example covers editing, comparison, undo, redo, returning to the builder, reopening the original, resuming a copy, canceling replacement and resetting. Tests exercise Unicode, literal markup, long lines at 320–1280 CSS pixels, a CRLF file, draft file transfer, local reload, cross-profile saved-query transfer, denied storage and collection write failure.

## 3.4.2 checks

Offline Chromium tests cover recovery after reload with an unfinished target, nested Advanced groups, a competing tab, simulated quota failures, temporary storage and the report header at 375 CSS pixels. Fresh browser contexts restored a named query, star, note, tag and folder from separate downloads. Tests include canceling both imports and rolling back a failed saved-query write.

Reloads use a local Playwright route. Managed Chromium blocked direct file navigation with ERR_BLOCKED_BY_ADMINISTRATOR. Actual file reopening, physical phones and live BloodHound remain unverified.

## 3.4.1 checks

- Verify all target choices in Paths, empty and mismatched input handling, inline errors, Copy, Save and Run availability, editable round trips and undo/redo.
- Verify pending target recovery across type changes and draft serialization. Check widths from 320 to 1280 pixels and keep mandatory fields required.
- Check that unchanged explanation and result rows are reused and that editing an alias refreshes output.

In a local Chromium comparison, 30 measured synchronous updates after five warmups on a synthetic 20-step draft with 60 nested conditions had medians of 3.3 ms on 3.4.0 and 2.4 ms on the 3.4.1 development build. Timing excludes rendering frames and server execution. Device performance varies.

# Regression testing · 3.8.4

## 3.8.4 checks

Three focused offline Chromium tests passed. Run them with Python, Playwright and local Chromium.

```sh
python review_test.py index.html Builder.test_visual_save_keeps_generated_text Builder.test_newer_saved_state_can_be_recovered_from_backup Builder.test_saved_text_keeps_original_relative_date_cutoff
```

- A new Basic save reopens visually and as the original generated text. At 320 CSS pixels, the saved text action fits and cancelling replacement keeps the current editor copy.
- A backup containing changed output and newer state imports both entries. The saved controls are offered only if they reproduce the saved query, and the original text can be opened from the backup.
- A relative date is verified using the saved timestamp. Opening the visual controls recalculates the date as usual.
- Both scripts passed syntax checks. The bundled report block is byte identical to 3.8.3. Earlier suite results are recorded below. Downloaded file navigation and live BloodHound execution remain open checks.

## 3.8.3 checks

Three focused offline Chromium tests passed. Run them with Python, Playwright and local Chromium.

```sh
python review_test.py index.html Builder.test_search_directions_and_wrap Builder.test_type_existing_closer Builder.test_legacy_advanced_save_and_copy_reopen
```

- Search checks cover forward and backward controls, keyboard shortcuts, wrapping, match numbers, replacement and the controls at 320 CSS pixels.
- Pairing checks cover all three closing brackets, typing inside a string, cursor position and normal typing with pairing off.
- Two 3.8.2 Advanced fixtures reopen from saved entries and editable copies with the original Cypher. They reproduce the tab value and variable name collision from the review.
- Both scripts passed syntax checks. The embedded logo rendered offline in both themes at 320, 375, 390 and 768 CSS pixels. All 322 report records match 3.8.2 byte for byte.
- The full suite result below is from 3.8.2. Managed Chromium blocked local file navigation with `ERR_BLOCKED_BY_ADMINISTRATOR`, so the 3.8.3 browser checks loaded the source in memory. Live BloodHound and physical devices were outside this check.

## 3.8.2 regression suite

All 76 tests passed in offline Chromium. Run the [test suite](review_test.py) with Python, Playwright and a local Chromium installation. Keep the 3.3.6, 3.3.7, 3.3.8 and 3.3.9 HTML files beside the test script for the cross-version test.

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


## 3.8.2 checks

The [import comparison](visual-import-3.8.2.csv) records 2 Basic and 167 Advanced conversions. The other 153 entries remain editable as text. All previous visual conversions are retained.

The parser regression covers single-relationship path wrappers in both directions, omitted range bounds, preservation of an explicit zero bound, homogeneous UNWIND lists, save and clipboard restore, and a source position at the second relationship of a multi-hop pattern. Mixed lists, values that cannot fit the existing list control, and unsupported undirected shortest paths stay in text. Live server behavior remains unverified.

## 3.8.1 checks

- Value and limit edits preserve comment text, quote style, CRLF line endings and the statement terminator. Tests exercise undo, saved state and draft validation. A computed value, regex, compound statement and expression-based limit stay outside the supported controls.
- Golden tests assert exact Basic builder output and restore plain Cypher and legacy copies for AZUser, AZGroup, AZApp and AZServicePrincipal. Fixtures cover days, hours and weeks. Runtime comparisons remain unverified.
- The corpus audit found value fields for 101 entries, including 63 of the 175 text-only entries. The 147 fully visual conversions still pass.

## 3.8.0 checks

The import tests view and open all 322 bundled query bodies in the text editor through the import dialog. A file test checks exact CRLF content in the viewer, location jumping for comments and unsupported clauses, and matching selection offsets in the editor. The existing round-trip test covers 147 fully visual conversions.

## 3.7.1 checks

The visual WHERE test exercises qualified property suggestions, incomplete and unknown references, editable clipboard restore and WHERE after WITH. All 147 existing visual conversions are checked by the full suite.

## 3.7.0 checks

The [import comparison](visual-import-3.7.0.csv) records the first blocker for each text fallback. The original 118 visual entries still convert. Another 29 now open in Advanced. Of the 322 records, 2 open in Basic, 145 in Advanced, 0 in partial mode and 175 in text. The original catalog matches the 3.6.2 bytes.

New tests cover nested negation, function comparisons, blank strings, the epoch-seconds date helper, literal aliases and custom labels through visual import, editable clipboard and serialized state restoration. Invalid negation flags, functions, fallback types and day counts are rejected. Control tests exercise widths of 320, 375, 390 and 768 CSS pixels. Physical device and live server checks remain pending.

## 3.6.2 checks

The editor regression verifies advisory navigation, local catalog warnings, the simple WITH scope check, missing RETURN and LIMIT guidance, pagination expressions, optional pairing and undo after snippet insertion. Physical screen-reader and live server checks remain pending.

## 3.6.1 checks

The editor regression checks case-insensitive search, match counts, literal punctuation, Replace all, undo, Go to line and toggling comments. All 322 report bodies remain unchanged. Live server and physical screen-reader checks remain pending.

## 3.6.0 checks

- The tokenizer and rendered preview retain the source of all 322 library entries. Regression cases cover block comments, backticks, decimals with exponents, property names and write warnings.
- Suggestions cover labels, relationship types, properties and projected variables. The tests exercise typing, the touch button, Ctrl+Space, arrow keys, Enter, Escape and layout at 320 CSS pixels. The full suite also checks layout at 375, 390, 768 and 1280 CSS pixels. Physical iOS and Android screen-reader checks remain pending.
- The Advanced compiler retains the expected generated body while adding notes for missing limits, unlabeled matches and unbounded depth. Bounded and aggregate-only queries exercise suppression. Depth checks cover plain, shortest and all-shortest modes.
- SpecterOps identifies both relationship shortcuts in its [release notes](https://github.com/SpecterOps/bloodhound-docs/blob/0e36b2a41eceaad9a985d0f6855cd09a8a71ffe1/docs/resources/release-notes/2026-05-28.mdx). The app reports names absent from the local catalog. Live support by edition and version remains unverified.

- The managed Chromium environment blocked local file navigation with `ERR_BLOCKED_BY_ADMINISTRATOR`. The offline suite loaded the HTML source directly.

The [per-entry baseline](visual-import-baseline.csv) records the first reason returned by the 3.5.3 importer. Later blockers can surface once the first one is resolved. The 3.6.0 import regression confirms the same totals.

| Import outcome | Entries |
| --- | ---: |
| Fully visual | 118 |
| Partially visual | 0 |
| Text only | 204 |

Among the text-only entries, 69 first stop at comment preservation, 32 at an unsupported clause or pattern near a hyphen and 19 at an unsupported pattern near `shortestPath`. All 322 original bodies remain byte-identical.

## 3.5.3 checks

Five tests exercise the offline worksheets. Run them with the command below from the repository root.

```sh
python review_test.py index.html -k compatibility
python review_test.py index.html Builder.test_synthetic_expectations
```

- **Comparison** distinguishes column names, count, order, value, JSON type, explicit null, zero rows and a pending fixture control. Error categories stay distinct.
- **Worksheet isolation** records a simulated CE observation and a separate Enterprise status, reopens the worksheet and checks the exported CE record. Invalid JSON stays unscored.
- **Test pack** checks ten unique cases, six literal and four graph-dependent. The tests scan for write clauses and check manual copying when clipboard access fails. At widths from 320 to 1280 CSS pixels the dialog fits horizontally. The query draft remains unchanged.
- **OpenGraph name comparison** checks known and unknown kinds, duplicates, literal display of markup and rejection of collector JSON.
- **Reference expectations** recomputes the expected rows from synthetic values in Python. This is independent of the UI comparator. It is not a Cypher interpreter.

The [fixture](fixtures/synthetic-v1.json) matches the app’s offline test pack. Use the [recording guide](compatibility.md#recording-a-run) for live runs. No test above contacts a graph or establishes CE, Enterprise, PostgreSQL or Neo4j behavior. No deployment result is marked verified.

## 3.5.2 checks

The six new regression cases exercise text and visual comparison, cancellation, switching versions after draft restoration, full-screen tools, an alias conflict, nested reference updates, move review and single-action undo. They also cover the date boundary, library context, write warnings, Paths, QueryKit aliases, damaged restore data, a long output alias, Unicode and escaped literals. The quoted identifier example stayed in text mode. Existing tests also cover six time-window reports and all 322 catalog IDs. No report was executed.

The clock test advances time on every read. It checks that the preview, clipboard body, serialized state and displayed calculation time agree for the same action. It makes no claim that separate actions share the same cutoff.

### Editing measurements

On this Cloud machine with headless Chromium 156.0.8078.79 at 1280 × 900, we measured 30 synchronous updates after five warmups. Each build had 20 MATCH steps and 60 conditions in six groups. Each update changed a single condition value and refreshed the UI. Median times were 20.45 ms for 3.4.1 and 20.40 ms for 3.5.2. The difference is too small to infer an improvement. Compare the two builds from this run only. Machine load, browser builds and the synthetic input affect the numbers. Rendering frames and server time are excluded.

### Mobile checks still needed

Full-screen text editing fit simulated widths of 320, 375, 640 and 768 CSS pixels, including landscape. At 375 pixels with 200% CSS zoom the editor used 188 CSS pixels without horizontal overflow. The editor uses a line and column indicator to avoid misaligning a line-number gutter when text wraps. The main actions remain outside full screen. Exit full screen to use them.

These tests do not cover the software keyboard or assistive technology on a physical device. On iOS Safari with VoiceOver and Android Chrome with TalkBack, record device and OS versions, browser version, orientation and zoom. Verify a nested edit, focus on a folded error, reordering, undo, draft recovery, save and both clipboard paths. Actual file reopening is still pending.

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

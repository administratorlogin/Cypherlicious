# Cypherlicious roadmap

## Completed in [3.4.1](index.html)

- [x] Make optional target filtering explicit and test recovery, undo and mobile widths.
- [x] Reduce repeated work in the Advanced panel and profile a 20-step draft.
- [x] Improve focus, keyboard shortcut discoverability and inline error descriptions.

## Remaining device checks

- [ ] Verify keyboard, screen reader and touch behavior on physical phones.
- [ ] Check 200% zoom and landscape mode on iOS Safari and Android Chrome.

## Completed in [3.4.0](Cypherlicious_v3.4.0.HTML)

- [x] Add an interactive outline with variable names, step errors and direct navigation.
- [x] Support pointer and keyboard reordering with undo and redo.
- [x] Explain steps and estimate columns locally without executing a query.
- [x] Compare library content, saved states and collection imports with 3.3.9.

## Stability and accessibility follow-up

- [ ] Check touch dragging, scrolling, screen reader navigation and zoom on physical devices.
- [x] Profile a 20-step draft with nested conditions.
- [ ] Check longer names and maximum-size condition lists.
- [ ] Compare estimated result types with authorized synthetic fixtures in CE and Enterprise.

## Completed in [3.3.9](Cypherlicious_v3.3.9.HTML)

- [x] Add full-text search, combined filters, sorting and persistent layouts.
- [x] Keep personal stars, tags, collections and recent history separate from community votes.
- [x] Add collection export and merge, source details, template previews, duplicate references and offline help.
- [x] Verify all 322 entries against 3.3.8 and recheck same-revision differences.

## Library follow-up

- [ ] Replace generated context with individually reviewed summaries when available.
- [ ] Collect edition-specific test evidence before exposing verified compatibility filters.
- [ ] Review differences across source revisions without silently replacing any report.

## Completed in [3.3.8](Cypherlicious_v3.3.8.HTML)

- [x] Search for variables, properties and functions with contextual hints.
- [x] Display inline validation, step counts, first-error navigation and advisory warnings.
- [x] Duplicate steps and conditions, toggle all cards and preview the query while editing.
- [x] Check previous saves, aliases, mobile widths and keyboard selection.

## Completed in [3.3.7](Cypherlicious_v3.3.7.HTML)

- [x] Add nested AND and OR groups to Advanced MATCH and WITH conditions.
- [x] Collapse steps and reopen them from navigation or pagination errors.
- [x] Add node property suggestions with direct alias tracking.
- [x] Check nested layouts at 320, 375, 390 and 768 CSS pixels.
- [x] Test prior-release saves and clipboard restoration.

## Next mobile checks

- [ ] Verify property suggestions and keyboard behavior on physical iOS and Android devices.
- [ ] Check grouped editing with screen readers and 200% zoom.

## Completed in [3.3.6](Cypherlicious_v3.3.6.HTML)

- [x] Compare Advanced controls with the official [syntax reference](compatibility.md).
- [x] Add live scope hints, step navigation and refreshed suggestions.
- [x] [Audit all 322 reports](query-audit.md) and flag seven graph-changing examples.
- [x] Expand [offline testing](testing.md) to cover edited report windows, scope and warning behavior.

## Next priorities

- [ ] Review four snapshot-only IDs. Keep saved references intact.
- [ ] Fill the 132 description gaps with reviewed summaries.
- [ ] Test quoted identifiers with synthetic data before adding controls.
- [ ] Verify [remaining limitations](known-issues.md) across CE and Enterprise.

## Completed in [0.3.5](Cypherlicious_v0.3.5.HTML)

- [x] Preserve unfinished limits across type switches, draft restoration and history. In 0.3.4, typing `1e` and switching from Users to Computers and back silently selected All.
- [x] Provide separate editable and plain report copies, including the manual fallback.
- [x] Explain the scope of local validation and link advanced SKIP and LIMIT errors to their fields.

## Regression record

Eight offline Chromium tests passed against the standalone HTML loaded in memory. Clipboard success and denial were simulated. No live BloodHound instance was contacted.

| Check | Result |
| --- | --- |
| Initial layout and IDs | No duplicate IDs or horizontal page overflow at 320, 375, 390, 768 and 1280 CSS pixels |
| Report round trips | All 322 restored the selected report with a nonempty preview. Changing days changed all six adjustable bodies |
| Objects and Count | All 82 unfiltered queries across 41 types retained the same text after an editable round trip |
| Limit bounds | 1 and 100000 accepted, 0 and 100001 blocked |
| Incomplete limit | Switching types kept Copy, Save and Run disabled |
| Recovery | In-memory draft restoration, Count, clear, undo and redo passed |
| Report clipboard | Both formats, required hostname, manual fallback and 320 px width passed |
| Advanced | RETURN skip and limit errors, focus, correction and editable round trip passed |

## Remaining verification

- [ ] Verify on iOS Safari and Android Chrome with the keyboard open, landscape orientation and 200% zoom. Test native clipboard permissions.
- [ ] Test persistent storage, blocked storage, quota errors, competing tabs and draft recovery after reopening the actual versioned file.
- [ ] Extend field-level errors to other Advanced steps. Check keyboard navigation and screen reader announcements.
- [ ] Test Paths, malformed imports, modified restore comments, Unicode, quotes, backslashes, legacy saves and custom report days.
- [ ] Record CE and Enterprise versions separately on authorized synthetic fixtures. Compare rows, counts and path shapes. Distinguish missing collector data from empty results.

## Quality of life and features

- **Phone workflow.** Keep the existing 44 px tall actions. Try a compact Save and Copy bar only while the normal controls are offscreen. Test with the keyboard open, landscape orientation and 200% zoom. Never cover the last input.
- **Upgrade help.** Put an export reminder beside Saved queries. A versioned filename can change local storage access. Show import counts and verify that existing names survive conflicts.
- **Relative dates.** Show when the cutoff was calculated. A simulated one-minute delay changed the cutoff by 60 seconds when rebuilding the payload. Copy already refreshes the preview. Use one timestamp for preview and payload within each action and keep intentional recalculation on later actions.
- **Library details.** Show result shape, source revision, required data and any existing row cap before opening a report. A simple text scan found numeric LIMIT clauses in 155 of 322 reports. Review the others by result shape. Adding a cap to every report could distort totals.
- **OpenGraph.** If custom schemas become a priority, let users inspect required labels and relationships against a locally supplied schema. Mark unknown coverage separately from unsupported syntax. No extension changes are needed for this review.

## Cleanup requiring explicit approval

- Consider consolidating the two builder copy branches after tests cover the distinct v1 and adv1 markers. Keep both formats.
- Consider a shared history-size constant for the 30-entry checks in checkpoint and draft recovery. Verify the 31st edit, undo and redo before any consolidation.
- Retain QueryKit import aliases, storage keys, manual copy and temporary storage. These are compatibility and recovery paths. No feature removal is recommended from this review.


# Cypherlicious roadmap

**Current release [3.5.3](index.html)** · [60 offline tests passed](testing.md) · [322 library entries](query-audit.md) · [Live CE and Enterprise verification pending](compatibility.md)

**Next priority** · Collect edition-specific compatibility evidence with authorized synthetic fixtures and finish physical accessibility checks.

The milestones below are proposed targets. Check items off only after recording the result in [testing.md](testing.md). Track shipped changes in the [changelog](changelog.md) and outstanding limitations in [known issues](known-issues.md).

**Open release check** · Reopen an actual downloaded HTML file in a browser that permits local file navigation. See [testing](testing.md).

## Open checks · Mobile editing and accessibility

- [ ] Test Safari on iOS with VoiceOver and Chrome on Android with TalkBack. Record browser and OS versions. Cover suggestions, grouped conditions, step ordering, validation and clipboard denial.
- [ ] Check portrait, landscape, 200% zoom and the on-screen keyboard. Try a compact Save and Copy bar only when normal actions are offscreen. Keep touch targets at least 44 CSS pixels tall.
- [ ] Keep focus on the relevant field after validation, undo and recovery. Verify that every drag action has a usable button or keyboard alternative.

**Ready when** a user can edit a nested draft, correct a hidden error, reorder a step, undo, save and copy on both devices without an obscured field or unreachable control. Record any untested device explicitly.

## Outstanding deployment evidence

The 3.5.3 release provides the worksheets and test cases. The tasks below require results from real deployments or representative installed schemas.

Start collecting evidence in parallel when authorized test environments are available. Publish verified labels only for the combinations actually tested.

- [ ] Record CE and Enterprise independently, including edition, version, backend where known, fixture revision and test date.
- [ ] Use read-only synthetic fixtures for nulls, mixed case, dates, duplicates, empty results and missing data. Compare expected columns, types, counts, ordering and path shapes. Exclude graph-changing examples.
- [ ] Distinguish unsupported syntax, unavailable schema, incomplete collection, valid empty results and untested behavior. Link each verified status to a reproducible test record.
- [ ] Evaluate optional offline OpenGraph schema comparison if a representative schema is available. Keep unknown coverage visible.

**Ready when** the [compatibility matrix](compatibility.md) identifies evidence for each verified claim. Offline parsing and successful clipboard restoration alone cannot establish deployment support.

## Every release

- Update [index.html](index.html) directly. **Never change [index_old_stable.html](index_old_stable.html).** Preserve earlier versioned builds and the single-file offline workflow.
- Preserve all SpecterOps entries, IDs and original query bodies. Obtain explicit permission before removing functionality or code.
- Run `python review_test.py index.html` with the historical files listed in [testing.md](testing.md). Add a regression test for each fixed bug. Check old saves, drafts and collection imports.
- Update the title, header, changelog, roadmap and test record. Verify the published file against the tested copy and confirm the stable backup is unchanged.

## Cleanup requiring explicit approval

- Consider consolidating the two builder copy branches after tests cover the distinct v1 and adv1 markers. Keep both formats.
- Consider a shared history-size constant for the 30-entry checks in checkpoint and draft recovery. Verify the 31st edit, undo and redo before any consolidation.
- Retain QueryKit import aliases, storage keys, manual copy and temporary storage. These are compatibility and recovery paths. No feature removal is recommended from this review.

## Completed milestones

### 3.5.3 · Offline compatibility checks

- [x] Add separate CE and Enterprise worksheets with version, backend, query surface, permission level, test date and fixture revision.
- [x] Publish [ten read-only test cases](fixtures/synthetic-v1.json) with expected output. Cover mixed case, dates, duplicates, nulls, empty results, missing properties, ordering and a directed path projection.
- [x] Compare manually entered rows, separate failure categories and export an observation record. Leave all live claims unverified.
- [x] Compare a supplied list of OpenGraph names with the local catalog. Show unknown kinds explicitly. Check that collector records cannot be mistaken for installed graph schemas.

[Offline test results](testing.md#353-checks) · [Recording guide](compatibility.md#recording-a-run)

### 3.5.2 · Advanced Builder integration

- [x] Switch between text and visual modes without silently losing edits. Preview differences and retain the previous version. Explore multiple working tabs.
- [x] Evaluate editor autocomplete, line numbers, find and replace, indentation, syntax diagnostics and full-screen mobile editing.

The editor holds one alternate version in the draft. This limits the number of copies stored on a phone. Use named saves for additional versions. A multi-tab workspace remains a possible follow-up. The editor has on-demand completion, cursor coordinates, literal search and replacement, indentation, delimiter checks and a full-screen layout. A line-number gutter and persistent mobile action bar remain deferred pending device checks.

See the [test record](testing.md#352-checks) for timing, phone-width checks and outstanding hardware tests. The [library audit](query-audit.md) lists all 112 descriptions still to review.

#### Predictable Advanced editing

- [x] Show which later references a rename or move would affect. Offer a review step before applying related edits. Preserve manual edits and single-action undo.
- [x] Make remaining step-level errors point to the relevant field where possible. Test long aliases, maximum-size condition lists and a 20-step draft.
- [x] Show the calculation time for relative dates. Use one timestamp for the preview and clipboard payload within each action. Test with a simulated clock.
- [x] Extend round-trip tests for Paths, quoted text, Unicode, backslashes, legacy saves, modified restore comments and custom report days. Evaluate quoted identifiers on synthetic data before adding controls.

**Ready when** undo restores the prior query text and aliases, rejected imports preserve the draft, and preview and copied query bodies agree at a time boundary. Compare editing timings with the [3.4.1 baseline](testing.md) using the same workload.

#### Library documentation and provenance

- [x] Replace generated descriptions in reviewed batches. Start with 20 of the 132 entries lacking individual summaries or review notes. Track the remaining count by report ID in the [audit](query-audit.md).
- [x] Show data requirements, source revision, estimated output and existing row caps together. Preserve each report’s original behavior. A numeric LIMIT was found in 155 entries.
- [x] Review the 86 different-revision text differences and four snapshot-only IDs. Record decisions separately from changes to the embedded library. Retain both duplicate pairs and their saved references.
- [x] Verify that all seven known graph-changing examples retain warnings and launch confirmation in every applicable view.

**Ready when** every newly reviewed description has a source and report ID, all 322 original entries still resolve, and existing saved queries and collection references reopen correctly.

### 3.5.1 · Intelligent imports and visual conversion

- [x] Distinguish restored builder data, recognized reports, fully supported visual queries and text-only imports. Explain unsupported clauses. Preserve the full original whenever conversion is uncertain.
- [x] Measure round-trip coverage across all 322 entries. Check comments, literals, aliases, optional patterns, nested groups and return order before offering conversion.

[Coverage results](testing.md#351-checks) · 118 visual conversions and 204 text fallbacks. All 322 original entries are preserved.

### 3.5.0 · Cypher editor and personal copies

- [x] Open a blank editor, paste plain Cypher or edit a copy of a library report. Retain the report ID and revision. Keep original queries unchanged.
- [x] Support undo, redo, draft recovery, local saves, JSON transfer, plain copy, a highlighted preview and comparison with the original. Protect unsaved edits and confirm launches of free-form text.
- [x] Check simulated phone layout, long lines, exact text preservation, restoration and graph-change warnings. Describe validation limits.

### 3.4.2 · Draft recovery and backups

- [x] Show whether the current draft is saved locally, temporary, paused by another tab or waiting for recovery. Keep an export action within reach when storage fails.
- [x] Put saved-query and collection exports together. Explain what each contains, including plain-text notes and history. Keep both existing formats readable.
- [x] Preview import counts, conflicts and rejected entries before merging. Let the user cancel without changing stored data.
- [x] Test reloads, temporary storage, quota errors, competing tabs, pending filters and nested groups.
- [ ] Reopen the actual HTML file on supported browsers. Managed Chromium blocked local file navigation.

**Recovery target** · A backup restores names, queries, stars, tags, collections and notes in a fresh browser profile. A failed or canceled import leaves existing data intact. A stale tab cannot silently overwrite a newer draft.

- [x] Keep a resumable report or Advanced query when returning to the builder or library results. Give source metadata its own line on phones.

### 3.4.1

- [x] Make optional target filtering explicit and test recovery, undo and mobile widths.
- [x] Reduce repeated work in the Advanced panel and profile a 20-step draft.
- [x] Improve focus, keyboard shortcut discoverability and inline error descriptions.

### [3.4.0](Cypherlicious_v3.4.0.HTML)

- [x] Add an interactive outline with variable names, step errors and direct navigation.
- [x] Support pointer and keyboard reordering with undo and redo.
- [x] Explain steps and estimate columns locally without executing a query.
- [x] Compare library content, saved states and collection imports with 3.3.9.

### [3.3.9](Cypherlicious_v3.3.9.HTML)

- [x] Add full-text search, combined filters, sorting and persistent layouts.
- [x] Keep personal stars, tags, collections and recent history separate from community votes.
- [x] Add collection export and merge, source details, template previews, duplicate references and offline help.
- [x] Verify all 322 entries against 3.3.8 and recheck same-revision differences.

### [3.3.8](Cypherlicious_v3.3.8.HTML)

- [x] Search for variables, properties and functions with contextual hints.
- [x] Display inline validation, step counts, first-error navigation and advisory warnings.
- [x] Duplicate steps and conditions, toggle all cards and preview the query while editing.
- [x] Check previous saves, aliases, mobile widths and keyboard selection.

### [3.3.7](Cypherlicious_v3.3.7.HTML)

- [x] Add nested AND and OR groups to Advanced MATCH and WITH conditions.
- [x] Collapse steps and reopen them from navigation or pagination errors.
- [x] Add node property suggestions with direct alias tracking.
- [x] Check nested layouts at 320, 375, 390 and 768 CSS pixels.
- [x] Test prior-release saves and clipboard restoration.

### [3.3.6](Cypherlicious_v3.3.6.HTML)

- [x] Compare Advanced controls with the official [syntax reference](compatibility.md).
- [x] Add live scope hints, step navigation and refreshed suggestions.
- [x] [Audit all 322 reports](query-audit.md) and flag seven graph-changing examples.
- [x] Expand [offline testing](testing.md) to cover edited report windows, scope and warning behavior.

### [0.3.5](Cypherlicious_v0.3.5.HTML)

- [x] Preserve unfinished limits across type switches, draft restoration and history. In 0.3.4, typing `1e` and switching from Users to Computers and back silently selected All.
- [x] Provide separate editable and plain report copies, including the manual fallback.
- [x] Explain the scope of local validation and link advanced SKIP and LIMIT errors to their fields.

### Historical 0.3.5 regression record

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

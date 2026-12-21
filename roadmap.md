# Cypherlicious roadmap

**Current release [3.5.3](index.html)** · [60 offline tests passed](testing.md) · [322 library entries](query-audit.md) · [Live CE and Enterprise verification pending](compatibility.md)

**Next priority** · Start 3.6.0 with editor improvements and a breakdown of the 204 text-only imports. Continue deployment and accessibility checks in parallel.

The milestones below are proposed targets. Check items off only after recording the result in [testing.md](testing.md). Track shipped changes in the [changelog](changelog.md) and outstanding limitations in [known issues](known-issues.md).

**Open release check** · Reopen an actual downloaded HTML file in a browser that permits local file navigation. See [testing](testing.md).

## Editor and builder milestones

**Goal** · Edit a library query or pasted Cypher, switch modes and keep every change. When only part of a query can be edited visually, show exactly which part and preserve the rest.

[Recorded baseline](testing.md#351-checks) · Of 322 library entries, 2 open in Basic and 116 in Advanced. The other 204 stay in text with a reason. These counts include duplicate bodies. Advanced already supports grouped `WHERE` conditions. Negation and expressions are the next gaps.

**Measure at each milestone** · Publish results in [testing.md](testing.md).

- Count fully visual, partially visual and text-only entries separately. The three counts must total 322. Compare only fully visual entries with the original 118.
- List changed outcomes by ID and the first remaining blocker for each incomplete conversion. Once the parser exists, report round-trip passes, mismatches and unsupported inputs separately.
- Confirm all original IDs and bodies are unchanged. Record the suite result, page errors, widths checked at 320, 375, 390 and 768 CSS pixels, and physical devices tested or still untested.

### 3.6.0 · Shared tokenizer and a smarter text editor

Keep the saved format unchanged. First record the initial blocker for each text-only import by library ID. Use those results to prioritize 3.7.0. Keyword counts alone cannot predict conversion gains.

- [ ] One tokenizer for strings, backtick identifiers, line and block comments, numbers including decimals, identifiers and punctuation. Direct unit tests through `page.evaluate`.
- [ ] Rebuild `highlight()` on the tokenizer. Add `OPTIONAL MATCH`, `UNWIND`, `ORDER BY`, `ASC`, `DESC`, `SKIP`, `IN`, `XOR`, `EXISTS`, `CASE`, quantifiers, function names, labels and relationship types. Fix `n.count` being highlighted, block comments, backtick names and decimals such as `-1.0`.
- [ ] Rebuild `syntaxHint()` on the same tokenizer. Check the doubled-quote escape and the backslash-in-backtick case against a server first.
- [ ] Ignore strings, quoted identifiers and comments when checking for write keywords. Retain the separate warnings for known graph-changing examples.
- [ ] Extend the existing word list with suggestions for node labels, relationship types, properties and in-scope variables. Reuse local catalogs, property hints and function help.
- [ ] Trigger completion with Ctrl+Space as well as typing. Keep the touch button outside the collapsed panel. Support arrow keys and Enter.
- [ ] Add Advanced advisories for unbounded variable depth in every path mode and fully unlabeled matches, including single nodes. Count tags as labels and show one label note per step. Suggest a final `LIMIT` when absent unless every returned item is an aggregate. Test positive and negative cases and byte-identical output for each advisory.
- [ ] Verify `AD_ATTACK_PATHS` and `AZ_ATTACK_PATHS` against SpecterOps documentation before special-casing either name. Distinguish absence from the local catalog from confirmed server behavior.

**Ready when** highlighting matches the tokenizer on every library body, completion offers valid context items in all four positions, no library body changes, and no page errors occur at phone widths.

### 3.6.1 · Editing ergonomics and diagnostics

- [ ] Replace all, case-insensitive find, match count, go to line.
- [ ] Auto-close brackets and quotes, Enter keeps indentation, Ctrl+/ toggles comments, Tab handling that does not trap keyboard users.
- [ ] Link each diagnostic to its source position. Skip uncertain scope checks until the parser is available.
- [ ] Advisory diagnostics with click-to-jump — missing `RETURN`, unknown label or relationship type, undefined variable, variable out of scope after `WITH`, unbounded `*`, undirected `shortestPath`, non-literal `SKIP` or `LIMIT`, missing `LIMIT`.
- [ ] Explain potential cost drivers beside the preview, including disconnected patterns and missing bounds. Keep backend-specific guidance conditional.
- [ ] Short snippet list drawn from the most common library shapes.

**Ready when** each diagnostic has a test with a true and a false case, and a screen-reader pass is recorded on at least iOS VoiceOver and Android TalkBack, or marked untested.

### 3.7.0 · Builder expressions that real queries need

Pair each control with validation, compilation, import and recovery tests. Review any saved-format changes before shipping.

- [ ] `NOT` on conditions and groups. Precedence — negated groups are always parenthesised. Older saves load with `not` defaulting to false.
- [ ] `WITH <literal> AS name` constants.
- [ ] Allow selected functions on the left of a condition — `toLower`, `toUpper`, `size`, `coalesce(x, literal)`.
- [ ] Accept an empty string literal.
- [ ] Add an “Older than N days” helper with explicit units and a documented evaluation time.
- [ ] Extra `Tag_*` labels and free label entry for custom kinds, with an advisory for names unknown to the local catalogue.
- [ ] Optional `WITH` carry-forward helper to reduce stale references when steps move.
- [ ] Show whether an edge is traversable in the relationship picker. Confirm SpecterOps behavior for non-traversable edges before adding any warning.

**Ready when** old saves, drafts and collection imports reopen, existing visual conversions still work and every new control survives copy and restore. Report gains against the 118-entry baseline and document older-reader limits.

### 3.8.0 · Parser and printer

Run the new parser alongside the importer until it preserves all supported cases. Retain input and complexity limits.

- [ ] Parse read-only patterns, `WHERE` expressions, `WITH`, `UNWIND`, projections, sorting and pagination. Track comments and source positions on each node.
- [ ] Reject unsupported input with a reason and a position. Never guess.
- [ ] Reuse the Advanced compiler to regenerate supported queries. Check identifier case, literal values, explicit groups, order and comment preservation separately.
- [ ] Round-trip invariant — tokens of the printed query equal tokens of the input, after only the documented normalisations (whitespace, keyword case, supported function names, quote style, final semicolon).
- [ ] Run the invariant across all 322 entries. Publish the pass rate and a reason for every failure.
- [ ] Extend existing fallback reasons with a jump to the first unsupported construct. Offer formatting only as a previewed, undoable edit after round-trip checks pass.

**Ready when** 322 of 322 either round-trip or fail with an explicit reason, no library body is altered, and parsing never blocks editing, copying or saving.

### 3.9.0 · Raw cards and partial visual import

Let users edit supported filters without losing the rest of a pasted query.

- [ ] Raw expression card for conditions, projection items and pattern fragments the builder has no control for. It stores exact original text and is checked by the tokenizer for delimiters and identifier scope.
- [ ] Only allow partial editing when fragment boundaries and dependencies are known. Prevent moves, renames and deletions that could invalidate hidden references. Keep ambiguous input and graph-changing examples in text.
- [ ] Raw cards round-trip byte for byte, support undo and redo, and are included in recovery drafts and named saves.
- [ ] Mark raw cards visibly so users know they have no visual controls.
- [ ] Re-measure conversion coverage and update known issues.

**Ready when** an edited filter survives switching modes and reopening an exported copy in a fresh profile, all untouched fragments remain exact and ambiguous cases fall back without data loss.

### 3.10.0 · Paths, risk and explanations

- [ ] Support ordered hops under one path variable in a single match card. Review migration first and keep version 3 drafts readable.
- [ ] Extend the local explainer to parsed queries. Identify fragments it cannot explain.
- [ ] Preview conversion of a literal to a named `WITH` constant. Check variable scope before applying it.
- [ ] Query review checklist panel — read-only, bounded, labelled, limited, fixture-tested. Ties into the 3.5.3 evidence process.
- [ ] Consider saved-query export after verifying the target format against official documentation.

**Ready when** a 20-step draft with multi-hop cards stays responsive and moving or renaming steps still shows affected references.

### 3.11.0 · Two-way sync and workspace

Offer synchronization only after the corpus audit and only for queries with a proven lossless round trip. Keep independent editing available.

- [ ] Treat text as authoritative. Reparse edits to update cards. Apply a card edit only to the intended source range and preserve the previous draft.
- [ ] Freeze stale controls on parse failure or conflicting changes. Show a reason and a link to the problem. Never overwrite newer text.
- [ ] Single undo history across both modes.
- [ ] Multi-tab workspace for comparing versions. Respect the existing limit on stored copies on phones.
- [ ] Limit share links to public library IDs. Keep private values and drafts out of URLs.
- [ ] Command palette and keyboard shortcut sheet.

**Ready when** ten mode switches without edits leave the source byte-identical, undo works across modes, conflicting edits survive recovery and physical device checks are recorded.

## Open checks · Mobile editing and accessibility

- [ ] Keep highlighting in the preview until an in-editor overlay and line numbers pass selection, input composition, scrolling and screen-reader checks on physical devices.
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
- [ ] Extend the 3.5.3 name comparison only after checking a representative installed OpenGraph schema. Keep unknown coverage visible.

**Ready when** the [compatibility matrix](compatibility.md) identifies evidence for each verified claim. Offline parsing and successful clipboard restoration alone cannot establish deployment support.

## Every release

- Update [index.html](index.html) directly. **Never change [index_old_stable.html](index_old_stable.html).** Preserve earlier versioned builds and the single-file offline workflow.
- Preserve all SpecterOps entries, IDs and original query bodies. Obtain explicit permission before removing functionality or code.
- Preserve save versions 1–4, both editable copy formats and recovery behavior at the 31st edit. Test undo and redo.
- Keep diagnostics advisory. They must leave generated text unchanged and never disable copying or saving. Retain existing validation errors, keep graph-changing examples in text with warnings and leave execution outside the offline app.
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

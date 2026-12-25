# Architecture and decisions

Cypherlicious ships as one standalone HTML file. The editor, visual builders, bundled catalog and browser storage all run in the page. GitHub Pages serves the same kind of artifact users can download and open locally. When the user chooses **Run**, the app opens the configured BloodHound instance with the generated query. BloodHound handles execution and results.

This guide describes the shipped design. Planned changes belong in the [roadmap](roadmap.md), and the [handoff review](handoff-review.md) records why individual proposals were adopted or deferred.

## Find your way around

Most application code and data live in [index.html](index.html). Search for these names when tracing a change.

| Area | Where to start | Responsibility |
| --- | --- | --- |
| Builder state and preview | `snapshot`, `compileState`, `compileAdv`, `update` | Read the current mode, validate its state, and generate the query and local guidance. |
| Import and restore | `inspectImport`, `parseCopy`, `verifiedState`, `visualPlan`, `readVisualSteps` | Recognize saved copies and library queries, try visual conversion, or keep the source open for text editing. |
| Text and partial editing | `cypherTokens`, `partialVisualPlan`, `renderPartialEditor`, `applyEditorSpan` | Locate clauses, verify pattern bindings and apply supported edits to the selected source range. |
| Library and schema hints | `reports`, `types`, `catalogue` | Provide original query bodies and local node and relationship metadata. |
| Undo and recovery | `captureDraft`, `checkpoint`, `validateDraft`, `displayDraft` | Record edits and restore drafts, including their active mode. |
| Named saves and collections | `validatedEntry`, `readSaved`, `exportList` | Validate stored query state and support portable exports. |

A plain-text visual import flows from source text to a candidate builder state and then back to Cypher. The comparison between source and regenerated tokens decides whether to offer visual editing. Once the user opens a mode, that mode supplies the active draft. An original text copy remains available when the import flow creates one.

A partial import keeps the exact source in the version 4 editor state. `partialVisualPlan` masks comments while checking the MATCH pattern with the existing parser and compiler, then maps eligible WHERE comparisons back to their source offsets. Raw cards display the preserved clauses and the regular text editor handles all other edits. The cards are rebuilt from source after undo, restore or reload.

Advanced conditions use the typed `arithmetic` value for one operator with two numbers or scoped references. The compiler validates both operands and prints parentheses only when requested. The same references participate in rename review. Earlier builds reject that value type and can recover the generated query through **Open saved text**.

## Decisions and trade-offs

| Decision | Why | What it means for changes |
| --- | --- | --- |
| Ship a single offline file | Users can download and share the app without installing a runtime or connecting to a service. | Keep runtime assets local to the HTML. A future source split needs to produce the same kind of standalone deliverable. |
| Check visual imports by regenerating Cypher | A pattern can look editable while the builder drops a predicate or changes a binding. | Compare tokens after documented normalizations. Preserve grouping, identifiers and values. Keep unsupported queries editable as text and provide a location when available. [Visual import rules](compatibility.md#visual-import) |
| Keep text edits local to known source ranges | A user may only want to change a filter value while retaining comments and the exact surrounding query. | Check that the source is still current, replace the intended range, and send the change through the usual undo and recovery path. |
| Keep whole relationship patterns together | The boundaries of a `MATCH` and the path binding can affect query results. | Use the `chain` step type for two to six relationships. Each ordered hop owns its relationship and next node. Earlier versions reject this shape so they never restore only the first hop. |
| Maintain compatibility with old saved state | Users reopen drafts and copies across releases, sometimes with a downloaded older build. | Keep reading existing formats and storage keys. Verify embedded state against its accompanying query before restoring it. Document when a new field requires a newer reader. |
| Preserve the original query catalog | Stable IDs, original query bodies and revisions let users trace and reopen library queries. | Record portability findings separately. Keep catalog changes and compatibility decisions visible in review. |
| Test local behavior and server behavior separately | A successful import or compile check confirms app behavior. BloodHound editions and backends can differ at execution time. | Run local regression tests for editor, import and data behavior. Use the compatibility worksheets to record edition-specific observations from synthetic fixtures. [Compatibility checks](compatibility.md#recording-a-run) |

## State and release checks

A version 3 MATCH step still uses the original shape when it has zero or one relationship. A multi-hop step uses `t: 'chain'` and an ordered `hops` list. `matchHops` exposes both shapes to the compiler, variable scope, property hints, rename review and flow preview. Older builds can open the captured Cypher through **Open saved text** if they support that action.

The state version describes the saved query shape, independently of the app release number. Version 1 covers Basic and default report state, version 2 adds custom report day settings, version 3 holds the Advanced builder, and version 4 holds a text-editor copy. Plain Cypher and editable clipboard copies have separate uses. Preserve the existing restore markers and historical QueryKit aliases when changing either path. Draft recovery and named saves have distinct validation entry points. Since 3.8.4, a visual named save can include an outer `body` field that stores the generated Cypher. `stateForSavedQuery` checks that the saved controls reproduce this text at the original timestamp before restoring them. If the check fails, the saved text is still editable and the original state remains in the backup. Legacy entries without a `body` use the existing state checks.

For an import change, test one accepted query and one fallback, then compare the affected library coverage with the current audit. For a state change, test an old copy, a new copy, and undo or recovery. For a preview or clipboard change, check that they use the intended query body. Keep [index_old_stable.html](index_old_stable.html) and historical fixtures available for comparison.

Run the suite with the historical HTML fixtures beside the current build.

```sh
python review_test.py index.html
```

Record what the run covered in [testing.md](testing.md). The [roadmap](roadmap.md#every-release) lists the release checks, including validation of the published file.

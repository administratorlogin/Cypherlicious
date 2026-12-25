# BloodHound compatibility · Cypherlicious 3.10.1

### Switching modes

The editor and visual builders remain independent. Switching to generated text uses the current preview. For time-relative basic filters, Copy refreshes the preview and builds its clipboard data using the same clock reading. A restored relative filter is recalculated at the new time. Use an editable builder copy to keep a moving window.

The alternate editor version is optional in recovery drafts. Older drafts continue to load. Named save and clipboard formats are unchanged. Identifiers requiring backticks remain text-only. Local completion uses the bundled catalog and simple scope hints. Delimiter checks handle doubled quote characters as an editing convention. Backslash escapes apply in strings. Backtick identifiers use doubled backticks. Confirm escape handling and relationship names on the target deployment.

### Visual import

The importer checks saved restore data against its accompanying query. For plain Cypher, it recognizes library templates and tests supported visual forms by compiling a candidate and comparing its tokens with the input. It can normalize whitespace, keyword case, supported function names, quote style and a final semicolon. It preserves identifier case, literal values, explicit filter groups and projection order.

The supported subset includes simple node and relationship patterns, optional matches, variable references, selected projections and aggregates, WITH, grouped conditions and ordering. The Advanced **Boolean property** option retains a property used directly as a predicate. Visual import is limited to 50,000 characters and 6,000 tokens. Comments and uncertain conversions stay in the text editor. Use a complete editable copy to restore time-relative builder controls.

The comparison checks the local representation only. It cannot certify query validity or equivalent behavior on a particular server.

The Cypher editor accepts free-form text. Its highlighted preview provides no execution or syntax guarantee. Editor saves use state version 4 inside the existing saved-query export. Builder and report restore formats stay unchanged. Use **Load query → Edit Cypher** to preserve unsupported clauses as text.

The Advanced panel offers a subset of the [SpecterOps syntax reference](https://github.com/SpecterOps/bloodhound-docs/blob/0e36b2a41eceaad9a985d0f6855cd09a8a71ffe1/docs/analyze-data/explore/cypher-supported.mdx). This comparison covers the controls and compiler in [the standalone build](index.html). A bundled example can use syntax that has no equivalent control.

| Reference feature | Advanced panel | Boundaries |
| --- | --- | --- |
| MATCH and OPTIONAL MATCH | Available | One node or up to six ordered relationships per plain card. Named variables can continue through multiple cards. Shortest path wrappers use one relationship in the builder. |
| WITH, UNWIND and RETURN | Available | WITH accepts named literal constants and explicit carry-forward of variables. Visual import supports homogeneous literal UNWIND lists when each value fits the comma-separated control. WITH resets scope. The name hints reflect entered identifiers and aliases, even during incomplete edits. A hint does not prove a query is valid. |
| Identifiers | Partial | Simple identifiers only. Quoted names with punctuation and spaces lack a control. Reserved words need separate checks. |
| Comparison, null, label, list and string tests | Partial | Comparisons, IS NULL, IS NOT NULL, IN, label checks, prefixes, suffixes, substrings and regex are offered. Check runtime types separately. |
| Boolean logic | Partial | AND and OR groups nest up to three levels in MATCH and WITH. NOT applies to conditions and groups. XOR requires the text editor. |
| Sorting and pagination | Available | Sort by projected output. Local limits are 1–100000 and skip is 0–100000. PostgreSQL requires literal pagination values. |
| Aggregates | Available | Six choices including count and collect. DISTINCT options depend on function. Mixed aggregates require checking grouping. |
| Scalar functions | Partial | Single function selections include case conversion, size and length. Conditions support toLower, toUpper, size and coalesce with a literal fallback. |
| Dates and arithmetic | Partial across the app | Some basic filters and six report windows handle dates. Advanced supports ordered comparisons against a query-time epoch-second cutoff, and one arithmetic operation on the right side of a comparison. |
| Pattern predicates and list quantifiers | Missing controls | The reference describes context restrictions, including PostgreSQL scalar quantifier projections. |
| Paths | Partial | Visual import supports the shortest-path wrappers already available in the builder. Plain patterns can use up to six relationships. Multi-hop shortest path wrappers require text editing. The compiler rejects undirected shortest paths and minimums above one. The documented PostgreSQL equal-endpoint zero-hop caveat still applies. |
| Graph changes | Library examples only | Seven syntax examples have warnings. No general mutation authoring control. |
| OpenGraph | Data dependent | The extra label field accepts simple custom identifiers. Local metadata cannot establish which extensions or collectors are installed. |

## Deployment verification still required

The [offline regression record](testing.md#353-checks) covers the comparison interface. There are no live execution records for either edition. Add a link to a sanitized, reproducible run before labeling any specific combination verified.

| Target | Status | Evidence to collect |
| --- | --- | --- |
| BloodHound CE | Unverified live | Release, backend, fixture version, expected and actual output |
| BloodHound Enterprise | Unverified live | Deployment version, query surface, permissions, fixture and output |
| PostgreSQL and Neo4j where applicable | Unverified live | Record backend explicitly. Do not infer parity from accepted syntax. |

Start with read-only synthetic fixtures containing nulls, mixed case, dates, duplicate names and empty result sets. Compare columns, row counts, ordering and null behavior separately. Exclude all graph-changing examples from routine runs. See [testing](testing.md) and [the library audit](query-audit.md).

## Recording a run

Use **Cypher reference → Compatibility checks**. The app never submits the worksheet queries. Choose an authorized synthetic deployment, record its exact version, backend if known, query surface, permission level and test date, then copy individual statements. Keep CE and Enterprise results separate, even when both accept the same syntax. Export before clearing or reloading. The worksheet can be reopened in the same tab until reload.

[Fixture revision cypherlicious-synthetic-1](fixtures/synthetic-v1.json) lists the exact queries, input graph and expected output. It is a test specification. Loading it into a collector or a graph database is not part of this workflow. The first six tests use no graph records. The remaining four assume exactly the synthetic objects defined in the specification and one directed edge. Run the control first. The missing description must be absent. The timestamp boundary is 2024-01-01 at 00:00 UTC, or 1704067200 seconds since the Unix epoch.

| Test | Expected observation |
| --- | --- |
| Mixed case | One lower-case string |
| Duplicates and ordering | Four numbers in descending order with two copies of 3 |
| Distinct names | One numeric count of 3 |
| Explicit null | One row with a JSON null |
| Valid empty result | The expected column and zero rows |
| UTC date boundary | One numeric epoch value |
| Fixture control | Two named synthetic users in name order with consecutive numeric creation times |
| Absent property | Only the second synthetic user |
| Inclusive timestamp filter | Only the record exactly at the boundary |
| One directed hop | Ordered source, edge type, destination and numeric hop count |

For **Observed rows**, transcribe the response into an object with a `columns` array and a `rows` array of arrays. For example, an empty table with one column can be represented as `{"columns":["item"],"rows":[]}`. A null cell would be `[[null]]`. Preserve the returned order and JSON types. Never substitute the expected values for missing output. An empty graph view with no column metadata is insufficient to confirm a table result.

### Interpreting observations

- **Matches expected rows** and **Matches expected empty result** refer to the supplied observations only. An exact match on a dependent graph test remains **Fixture control pending** until its control matches.
- **Column**, **row count**, **order**, **type** and **value** mismatches identify differences in the transcribed output. Check transcription, permissions and fixture contents before attributing a difference to a backend.
- Select **Unsupported syntax** only when a diagnostic establishes that limitation. Choose **Schema unavailable** for missing schema support, **Incomplete collection** for missing input records, or **Access denied** for a permissions failure. Otherwise use **Other error** or leave the entry **Untested**.
- A CE observation cannot establish an Enterprise result. A new deployment or backend needs its own worksheet. Preserve the exported JSON and a sanitized execution record for review. Do not publish tokens, hostnames or production data.

### Optional offline name comparison

Provide a JSON object such as `{"nodeKinds":["User","ExampleKind"],"relationshipKinds":["MemberOf"]}`. The app deduplicates names and compares case-sensitive spellings with its embedded lists. Names absent from those lists remain unknown. This does not inspect a live schema, property types, edge directions or ingestion coverage. A collector object schema alone cannot demonstrate that a graph kind is installed.

## Advanced editing in 3.3.8

Autocomplete uses local catalog data and in-scope names. Type hints infer common text, timestamp and boolean properties from filter operators. Unknown types are allowed. The compiler remains authoritative for local validity. Inline diagnostics do not execute queries or inspect a live schema.

## Advanced Builder 2.0

Version 3.4.0 adds local explanations and column estimates. The estimate follows direct aliases and selected functions. Expression types may vary by data and backend. Editing the order changes the draft and triggers the existing validation. The outline itself never runs a query.

## Target controls in 3.4.1

Previously saved blank, named and wildcard targets reopen in their corresponding modes. Incomplete choices are stored in recovery drafts only. Copy and save formats remain unchanged.

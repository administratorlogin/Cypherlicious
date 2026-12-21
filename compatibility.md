# BloodHound compatibility · Cypherlicious 3.5.2

### Switching modes

The editor and visual builders remain independent. Switching to generated text uses the current preview. For time-relative basic filters, Copy refreshes the preview and builds its clipboard data using the same clock reading. A restored relative filter is recalculated at the new time. Use an editable builder copy to keep a moving window.

The alternate editor version is optional in recovery drafts. Older drafts continue to load. Named save and clipboard formats are unchanged. Identifiers requiring backticks remain text-only. Local completion and delimiter checks do not certify server syntax.

### Visual import

The importer checks saved restore data against its accompanying query. For plain Cypher, it recognizes library templates and tests supported visual forms by compiling a candidate and comparing its tokens with the input. It can normalize whitespace, keyword case, supported function names, quote style and a final semicolon. It preserves identifier case, literal values, explicit filter groups and projection order.

The supported subset includes simple node and relationship patterns, optional matches, variable references, selected projections and aggregates, WITH, grouped conditions and ordering. The Advanced **Boolean property** option retains a property used directly as a predicate. Visual import is limited to 50,000 characters and 6,000 tokens. Comments and uncertain conversions stay in the text editor. Use a complete editable copy to restore time-relative builder controls.

The comparison checks the local representation only. It cannot certify query validity or equivalent behavior on a particular server.

The Cypher editor accepts free-form text. Its highlighted preview provides no execution or syntax guarantee. Editor saves use state version 4 inside the existing saved-query export. Builder and report restore formats stay unchanged. Use **Load query → Edit Cypher** to preserve unsupported clauses as text.

The Advanced panel offers a subset of the [SpecterOps syntax reference](https://github.com/SpecterOps/bloodhound-docs/blob/0e36b2a41eceaad9a985d0f6855cd09a8a71ffe1/docs/analyze-data/explore/cypher-supported.mdx). This comparison covers the controls and compiler in [the standalone build](index.html). A bundled example can use syntax that has no equivalent control.

| Reference feature | Advanced panel | Boundaries |
| --- | --- | --- |
| MATCH and OPTIONAL MATCH | Available | One node or one relationship per card. Named variables can continue through multiple cards. |
| WITH, UNWIND and RETURN | Available | WITH resets scope. The name hints reflect entered identifiers and aliases, even during incomplete edits. A hint does not prove a query is valid. |
| Identifiers | Partial | Simple identifiers only. Quoted names with punctuation and spaces lack a control. Reserved words need separate checks. |
| Comparison, null, label, list and string tests | Partial | Comparisons, IS NULL, IS NOT NULL, IN, label checks, prefixes, suffixes, substrings and regex are offered. Check runtime types separately. |
| Boolean logic | Partial | AND and OR groups nest up to three levels in MATCH and WITH. General NOT and XOR controls remain unavailable. |
| Sorting and pagination | Available | Sort by projected output. Local limits are 1–100000 and skip is 0–100000. PostgreSQL requires literal pagination values. |
| Aggregates | Available | Six choices including count and collect. DISTINCT options depend on function. Mixed aggregates require checking grouping. |
| Scalar functions | Partial | Single function selections include case conversion, size and length. No general composition, split or coalesce control. |
| Dates and arithmetic | Partial across the app | Some basic filters and six report windows handle dates. Advanced has no general temporal or arithmetic expression editor. |
| Pattern predicates and list quantifiers | Missing controls | The reference describes context restrictions, including PostgreSQL scalar quantifier projections. |
| Paths | Partial | The compiler rejects undirected shortest paths and minimums above one. The documented PostgreSQL equal-endpoint zero-hop caveat still applies. |
| Graph changes | Library examples only | Seven syntax examples have warnings. No general mutation authoring control. |
| OpenGraph | Data dependent | The node selector uses the local catalog. Local metadata cannot establish which extensions or collectors are installed. |

## Deployment verification still required

| Target | Status | Evidence to collect |
| --- | --- | --- |
| BloodHound CE | Unverified live | Release, backend, fixture version, expected and actual output |
| BloodHound Enterprise | Unverified live | Deployment version, query surface, permissions, fixture and output |
| PostgreSQL and Neo4j where applicable | Unverified live | Record backend explicitly. Do not infer parity from accepted syntax. |

Start with read-only synthetic fixtures containing nulls, mixed case, dates, duplicate names and empty result sets. Compare columns, row counts, ordering and null behavior separately. Exclude all graph-changing examples from routine runs. See [testing](testing.md) and [the library audit](query-audit.md).

## Advanced editing in 3.3.8

Autocomplete uses local catalog data and in-scope names. Type hints infer common text, timestamp and boolean properties from filter operators. Unknown types are allowed. The compiler remains authoritative for local validity. Inline diagnostics do not execute queries or inspect a live schema.

## Advanced Builder 2.0

Version 3.4.0 adds local explanations and column estimates. The estimate follows direct aliases and selected functions. Expression types may vary by data and backend. Editing the order changes the draft and triggers the existing validation. The outline itself never runs a query.

## Target controls in 3.4.1

Previously saved blank, named and wildcard targets reopen in their corresponding modes. Incomplete choices are stored in recovery drafts only. Copy and save formats remain unchanged.

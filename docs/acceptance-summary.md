# Wye 2.0 Release Acceptance — Public Summary

> **Acceptance snapshot:** 2026-12-18  
> **Build:** Wye 2.0.0+build.3146  
> **Evidence type:** Historical release-acceptance record  
> **Important:** This is a scoped acceptance summary, not a claim that every planned test passed or that the current product state is fully validated.

## What was executed

The recorded release checks included:

- TypeScript type checking: passed.
- Unit tests: 74 test files, 658 tests passed.
- Browser smoke checks: development and release builds passed.
- Real Salesforce test Org: the four Permission analysis perspectives were exercised and reviewed.
- Platform workflows included paginated SOQL, REST method checks, Bulk Query, and Bulk Ingest INSERT / UPDATE / DELETE paths.
- Permission CSV export was checked against retrieved record-access evidence.
- The printable report HTML was generated and the browser print flow was invoked.

## Permission acceptance matrix

The Permission-specific matrix contained 323 cases. Its recorded status was:

| Status | Cases |
|---|---:|
| PASS | 151 |
| FAIL | 3 |
| PARTIAL | 10 |
| NOT VERIFIABLE | 1 |
| BLOCKED | 158 |
| **Total** | **323** |

The matrix was not fully executed. BLOCKED and NOT VERIFIABLE cases are not passes. The three FAIL items were recorded as product-scope or wording inconsistencies, not as permission-calculation defects. This distinction describes the recorded report and should not be generalized beyond it.

## Platform and export validation boundaries

- Bulk Query and INSERT, UPDATE and DELETE paths were executed in the recorded test Org.
- UPSERT success was not verified because the test Org did not provide a suitable External ID field for the scenario.
- HARD DELETE success was not verified because the test user lacked the required Salesforce permission.
- The browser print view was generated, but the final operating-system Save as PDF interaction was not manually verified.

## The 512-case acceptance framework

A separate 512-case framework was defined:

- Permission: 307 cases
- Platform: 175 cases
- Release & Security: 30 cases

That framework was recorded as **NOT RUN** at the time of this snapshot. The number 512 is the size of the planned framework, not the number of passed tests.

## How to interpret this evidence

This summary distinguishes implementation evidence from executed acceptance evidence and remaining validation:

- **Implementation evidence** shows that code and architecture exist.
- **Executed acceptance evidence** shows what was actually exercised in the recorded build and Org.
- **Remaining validation** includes blocked, unverified, partial and not-run cases.

Permission Intelligence should be interpreted within the supported evaluator scope and the coverage reported by each analysis. This acceptance record does not establish complete reconstruction of every Salesforce sharing mechanism or completion of the long-term Metadata Intelligence direction.

For current shipped functionality, see the [Changelog](../changelog.html), [Features](../features.html) and [User Guide](../documentation.html).

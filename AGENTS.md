# Duration utility

Use Python 3.12 and the standard library.
Keep the work local. Do not install packages, publish changes, or commit.

## Specifications

Use OpenSpec to manage project specifications. The specifications in
`openspec/specs/` are authoritative for accepted behavior. Active changes in
`openspec/changes/` describe proposed revisions. The documents in
`docs/history/milestone-1/` are historical records only.

## Planning and implementation

Discuss requirements with the user before drafting a proposal.
If an unresolved requirement blocks work, stop and ask the user for clarification.

Before implementation, the coordinator must identify task dependencies, assign
file ownership, and explain the proposed division of responsibilities to the user.
Wait for explicit human approval before starting implementation.

When practical, delegate independent tasks concurrently. Respect task dependencies
and file ownership. Give each contributor the applicable requirements, interfaces,
examples, and file list. Contributors share one checkout and may edit only their
assigned files.

## Review and acceptance

The coordinator must verify the combined behavior. Ask a fresh, independent
reviewer to assess correctness and maintainability, including test maintainability,
against the accepted specifications and the approved change. The reviewer must
not edit files. Have each file owner fix confirmed defects. Repeat independent
review after fixes.

Run the full test suite with `python3 -m unittest -v`. Record verification results,
open questions, and remaining work in the change directory.
Wait for human acceptance of the change before updating the authoritative
specifications or archiving the change.

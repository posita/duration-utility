# Duration utility

Use Python 3.12 and the standard library.
Do not install packages.

## Specifications

Use OpenSpec to manage project specifications. The specifications in
`openspec/specs/` are authoritative for accepted behavior. Active changes in
`openspec/changes/` describe proposed revisions. The documents in
`docs/history/milestone-1/` are historical records only.

## Milestone approval

Discuss requirements with the user before drafting an OpenSpec proposal.
Obtain human approval of the milestone scope, proposed changes, and acceptance
criteria before implementation. Within that scope, agents may plan, implement,
review, and merge work without further approval. Ask the user to resolve blocking
requirements or approve scope changes. Pause only affected work.

## GitHub issues and pull requests

The coordinator groups issues by milestone. Before work starts, record each
issue's requirements, acceptance criteria, dependencies, interfaces, examples,
and file owners. Link the relevant OpenSpec change. Keep issue status and
blockers current. Delegate independent issues concurrently when practical.

Use a separate branch and worktree per concurrent issue. Edit only assigned
files. Sign every commit, push the branch, and open a pull request (PR) that
links and closes the issue. Include verification results.

## Review and merge

For each PR, have a fresh reviewer who did not contribute to it assess
correctness and maintainability, including test maintainability, against the
accepted specifications and approved change. Reviewers must not edit files.
Record findings and the review decision on the PR. File owners fix confirmed
defects. Repeat independent review after changes.

Agents may merge only after dependencies are merged, findings are resolved,
an independent reviewer approves the current revision, required checks pass,
and `python3 -m unittest -v` passes. Preserve signed commits when merging.

## Milestone acceptance

The coordinator verifies combined behavior on the merged milestone against
the acceptance criteria and reruns the full suite with `python3 -m unittest -v`.
Record results, open questions, and remaining work in each change directory.
Present the completed milestone to the user with issue and PR links and
verification results. Wait for human acceptance before updating authoritative
specifications or archiving changes.

# Duration utility

Use Python 3.12 and the standard library. Run tests with `python3 -m unittest -v`.
Keep the work local. Do not install packages, publish changes, or commit.

# Milestone workflow

Discuss the requirements with the user before writing a plan.
When asked to save the plan, create PLAN.md from PLAN.template.md.
Wait for explicit authorization before starting implementation.

The main session owns PLAN.md and test_integration.py.
For an approved milestone, start two implementation subagents in parallel.
Give each the agreed interface, examples, and its file list.
One owns parse_duration.py and test_parse_duration.py.
The other owns format_duration.py and test_format_duration.py.
Both work in the same checkout. Do not change another agent's files.

After both finish, test their combined behavior in test_integration.py.
Ask a fresh subagent to review all files against PLAN.md without editing.
Ask the responsible agent to fix confirmed defects. Repeat review after fixes.
Run the full test suite. Record results, open questions, and remaining work in PLAN.md.
Stop for human review after milestone 1 or if a requirement blocks progress.

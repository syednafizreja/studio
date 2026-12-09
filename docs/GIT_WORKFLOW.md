# Git workflow

At the start of a task, read `git status`, the branch, HEAD, and `origin/main`. If the working tree is clean, update with `git pull --ff-only`. If it is not clean, leave the uncommitted files in place and do not pull over them.

At the end of a task that has been pushed, run `git pull --ff-only` and check that local `main` and `origin/main` are the same commit.

Do not use reset, clean, or a force push to make the tree look tidy. Do not stage `docs/SOURCE_AND_EVIDENCE_REGISTER.md`, the untracked planning notes, the nested `studio/` directory, the Course 02 sample PDFs, or `courses/06` `samples/shell.svg`.

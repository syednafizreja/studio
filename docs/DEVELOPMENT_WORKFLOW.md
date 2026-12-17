# Development workflow

These rules apply to every later task on the Computational Engineering Academy. They do not authorise a force-push, and they do not merge a pull request that is about something else.

The public base at the time of Slice 01 is `e9c2e58c97f16a8236a95af8429126d0ce0477d6` on `main`. The original checkout `C:\Users\ASUS\studio` may hold uncommitted work. That work is preserved by not touching it, and by the snapshot `refs/backup/pre-audit-2026-12-17`. A later task uses a separate worktree.

## Start of every task

1. In the checkout you intend to use, record the branch, `HEAD`, and `git status --porcelain`.
2. Run `git fetch origin`.
3. Compare the local branch with `origin`. Record ahead, behind, and any uncommitted files.
4. Read open pull requests. Do not merge one because it is open. Pull request 2 changes homepage type tokens. Pull request 4 changes the Studio room card. Neither is part of a curriculum slice unless the task says so.
5. If the working tree is dirty, do not pull, reset, clean, or check out another branch over it. `git pull` does not save uncommitted edits. It will refuse or, with the wrong flags, destroy them.
6. Create a new worktree or a new branch from the verified base. Do the task there. Leave the dirty checkout alone.

## During the task

- Keep a recoverable point before the first edit. A worktree plus a patch outside the checkout is enough. Do not stash the dirty original tree.
- One task, one purpose. Do not mix a palette change, a laboratory rewrite, and a prerequisite edit.
- Keep a file-level manifest that separates inherited local work from the new diff.
- Do not install packages globally to make a test pass. Use an isolated environment and the dependencies already declared.
- Do not weaken a test so that a missing interpreter counts as success.

## End of every task

1. Run the tests that cover the change.
2. Run `node --test` with the Python the workflow names when that interpreter is available. Record the version. If it is not available, say so. Do not call the run a pass.
3. Read the diff. Look for generated PDFs, SVG samples, `__pycache__`, line-ending-only edits, secrets, and absolute machine paths.
4. Run `git apply --check` of the task patch against the tree it claims to start from. Do not apply it onto a checkout you were told to leave untouched.
5. Confirm the previous checkout's status is unchanged.
6. Show the manifest and wait for approval before any commit.
7. After approval, commit on the task branch and push that branch. The commit and the remote branch are what preserve the work. A local dirty tree is not.
8. Open or update the pull request for that branch only.

## After merge

1. Confirm the pull request is merged and note the merge commit.
2. `git fetch origin`.
3. On a clean `main` checkout, `git pull --ff-only`. If `main` is dirty, stop. Do not pull over uncommitted files.
4. Confirm local `main` equals `origin/main`.
5. If the task was published, confirm the GitHub Pages deployment for that commit. Pages serves `main` with no build.

## Never

- `git push --force`, `git reset --hard`, or `git clean` on a tree that holds someone else's uncommitted work.
- A merge of an unrelated pull request to "get it out of the way".
- A commit that includes `.env`, credentials, or a virtual environment.
- Treating `git pull` as a backup.

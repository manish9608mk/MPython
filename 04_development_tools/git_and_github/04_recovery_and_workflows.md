# Git recovery, review and release workflows

The original Git notes already describe reset, revert, stash, rebase, cherry-pick, tags and conflicts. The [isolated Git lab](03_isolated_git_lab.py) exercises several of these operations without touching your real project. The [conflict and recovery lab](05_conflict_and_recovery_lab.py) adds a real merge conflict, cherry-pick, soft reset, reflog and ignore-rule checks.

## Inspect before changing

git status --short, git diff, git diff --staged, git log --oneline --graph --all and git branch -vv help identify which layer contains a change. git reflog records recent local ref movements; it is local and expires. It is not a remote backup. A recovery branch from an inspected reflog commit preserves reachable work before more changes.

## Choose the appropriate operation

| Operation | Effect |
| --- | --- |
| restore --staged | Unstage paths without discarding working edits |
| revert | Add a new commit reversing a previous commit |
| reset --soft | Move current branch, keep index and working tree |
| reset --mixed | Move branch and reset index, keep working tree edits |
| reset --hard | Also overwrite tracked working files; can destroy work |
| cherry-pick | Replay selected changes as a new commit |
| rebase | Replay commits on a new base; commit IDs may change |
| merge | Integrate histories; fast-forward when possible |

Do not reset --hard, clean untracked files or rewrite shared branches as a routine workflow. Inspect and preserve changes first. Interactive rebase can reorder/squash/drop local commits; it rewrites history. Use only on private/scratch branches unless coordinated. Force-with-lease is safer than unconditional force, but still rewrites history and is not necessary for the MPython fast-forward workflow.

## Conflicts

Inspect status and conflict markers; understand both sides, edit to the intended result, stage the resolution and continue the operation (merge/rebase/cherry-pick). Run tests. Abort the specific operation if you cannot resolve safely. Avoid blindly accepting one side.

## Worktrees, ignore rules, release

A linked worktree has its own checkout/index but shares repository objects and refs. Detached HEAD points to a commit instead of a branch. Create a branch before making permanent changes. Remove only a known clean worktree with git worktree remove.

Ignore rules affect untracked files, not files already tracked. Use git check-ignore -v for matching rules. Do not hide secrets using .gitignore alone. Rotate an exposed credential before considering history cleanup.

Annotated tags are named release references with metadata. A GitHub release adds human-facing notes and optional artifacts; a tag by itself is not deployment. Review test results and release notes before publishing.

## GitHub collaboration

Use a focused issue, branch, pull request, diff review and required CI checks. Protect important branches with review/status checks where appropriate. Least privilege for collaborators and CI tokens. Avoid secrets in PR logs. A PR from an untrusted fork should not receive privileged secrets. The [CI template](../ci/python-checks.example.yml) is instructional, not an enabled repository workflow.

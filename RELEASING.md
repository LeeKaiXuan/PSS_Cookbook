# Branches and publishing

The site has no version numbers. Each merge into `main` publishes it, so `main` is always what readers see.

## Branches

| Branch | Purpose | Changes come from |
| --- | --- | --- |
| `main` | The published site. Protected. | Pull requests from `develop` or `hot-fix` only |
| `develop` | New pages and other development | Topic branches, and `hot-fix` |
| `hot-fix` | Fixes for reported bugs only. Each commit names its issue | Commits that the maintainer makes directly on it, and fast-forwards to `main` |

Nothing is ever merged into `hot-fix`, not even `main`. That keeps unfinished pages out of an urgent fix. The `branch-policy` check rejects pull requests into `hot-fix`, and rejects a pull request from `hot-fix` into `main` that contains a merge commit or a commit made on `develop`.

The title of each commit on `hot-fix` names the bug it fixes:

```text
[LRM 3.1/7.9.3 Lists] Correct the result of shuffle() (#12)
```

`branch-policy` reads these titles when `hot-fix` goes into `main`. Each `#<number>` must be an issue in this repository, not a pull request, with the `bug` label. The bug report form adds that label. Only a [security fix](#fix-a-security-vulnerability) names an advisory instead.

If a commit with a missing or wrong number is already on `hot-fix`, you cannot change its title, because the ruleset does not allow a force push. Add a line to the description of the pull request into `main` instead, with the commit and the right issue:

```text
1a2b3c4 #12
```

Write one line for each commit, and nothing else on that line. It replaces every number in the title, and `branch-policy` checks it in the same way. The check runs again when you save the description.

All pull requests use a merge commit. Squash and rebase merges are turned off, because `develop` and `hot-fix` live on after each merge and need to share history with `main`.

Never delete `develop` or `hot-fix` after merging them.

## Publish the site

1. Before you publish `develop`, bring in any fixes that wait on `hot-fix`. If there are none, this changes nothing.

   ```sh
   git fetch origin
   git switch develop
   git pull --ff-only
   git merge --no-ff origin/hot-fix
   git push origin develop
   ```

   Keep `--no-ff`. Without it, `branch-policy` cannot tell the fixes from work that was done on `develop`.

2. Open a pull request from `develop` or `hot-fix` into `main`, and merge it when the checks pass. The `CI` workflow then builds `main` and deploys it to GitHub Pages.
3. Right after the merge, fast-forward both branches to `main`. This needs no pull request, and does not wait for the deployment.

   ```sh
   git fetch origin
   git push origin origin/main:refs/heads/hot-fix
   git push origin origin/main:refs/heads/develop
   ```

   Git rejects a push that is not a fast-forward:

   - **`develop` is rejected** after `hot-fix` was published, when it has new work. Merge `hot-fix` into it with the commands from step 1.
   - **`hot-fix` is rejected** when it has fixes that are not in `main`, because step 1 was skipped. Leave it as it is, publish those fixes, and then fast-forward it.

4. Check that the `deploy` job passed under **Actions → CI**, and open the changed page on the site.

To deploy `main` again without a change, use **Actions → CI → Run workflow** on `main`. On any other branch it only runs the checks.

## Fix a security vulnerability

Keep the problem private until the fix is published. Do not open an issue for it. This is the one case where a commit on `hot-fix` names no issue. Its title names the advisory instead, for example `Escape the page title in the language switch (GHSA-xxxx-xxxx-xxxx)`.

1. In the **Security** tab, open the report and choose **Accept and open as draft**. If you found the problem yourself, create a draft security advisory. Reply to the reporter early, even if you cannot start yet.
2. In the advisory, choose **Start a temporary private fork**. Create a branch there from `hot-fix`, and fix the problem. CI does not run in this fork, so run `lint`, `test` and `build` on your machine. Put the advisory's ID in each commit title. Check it before you push in step 4, because the pull request description can add an issue but not an advisory.
3. Agree on a date with the reporter. Fill in the severity and the credits.
4. On that date, push the fix commits from your machine directly to `hot-fix` in this repository. The fix is public from here on, so do the remaining steps without a break.
5. Publish `hot-fix` as described above. `branch-policy` warns about each commit that names an advisory, because it cannot read drafts. Check that the ID is the right one.
6. Add the commit of the fix to the advisory, then publish it. Publishing deletes the private fork.

Do not use **Merge pull request(s)** in the advisory. It skips the rules that protect the branch, and no status checks run.

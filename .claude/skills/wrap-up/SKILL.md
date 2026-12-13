---
name: wrap-up
description: End-of-session routine that updates the knowledge base (progress, decisions, revisions, lessons, advisor feedback) and commits the workspace. Use at the end of every working session or when Adi says he is done.
---

# Wrap up a session

1. **Review the session.** List what changed:
   - documents built or published;
   - pipeline code changed;
   - decisions Adi made;
   - mistakes found;
   - questions still open.
2. **Update `knowledge/progress.md`.** Rewrite it in place: where things stand, page ranges from `thesis/build/page-ranges.json` if a build ran, open items (tick done ones, add new ones), and the next steps. Keep it under about 150 lines; move detail into the other files.
3. **Append** where relevant:
   - decisions to `knowledge/decisions.md`, with status confirmed or pending;
   - publishes to `knowledge/revisions.md`;
   - advisor points and status changes to `knowledge/advisor-feedback.md`;
   - any lesson not yet logged, through `log-lesson`.
4. **Check consistency.** Run `git status` in the workspace and in `pipeline/`. Flag:
   - uncommitted work;
   - built documents that were not published;
   - evidence files without a matching entry in `pipeline/docs/chapter-4-evidence.md`.
5. **Commit.**
   - Workspace: `git add -A && git commit -m "<english summary of the session>"`.
   - If `pipeline/` changed, commit there too.
   - Ask before pushing anything.
6. **Tell Adi** in a few lines what was done, what is open, and the next step.

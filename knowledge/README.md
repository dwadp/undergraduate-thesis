# Knowledge base

This folder is the workspace's long-term memory. Claude Code reads it to continue work where the last session stopped and to avoid repeating past mistakes. Every file is plain Markdown in English, kept in Git, so every change has a history.

| File | Purpose | Loaded | How it changes |
|---|---|---|---|
| `progress.md` | Current state, page ranges, open items, next steps | Always (imported by `CLAUDE.md`) | Rewritten in place at the end of every session; kept under about 150 lines |
| `lessons.md` | Mistakes that happened and the rule that prevents each one | Always (imported by `CLAUDE.md`) | New entry as soon as a mistake is found or Adi corrects something |
| `decisions.md` | Dated decisions with their reason | On demand | Append only; a reversed decision gets a new entry that points to the old one |
| `revisions.md` | History of every published document version and its `_lama` folder | On demand | One entry per publish |
| `advisor-feedback.md` | Feedback from the advisor and lecturers, with status per point | On demand | New entry per feedback; status updated when addressed |
| `references.md` | Register of every reference: Mendeley ID, DOI, volume, issue, pages, purpose, where cited | On demand | Updated by the `add-reference` skill |
| `archive/` | Older material kept for reference, such as the original Indonesian context file | Rarely | Never edited |

## Writing rules

- Write dated entries as `YYYY-MM-DD`.
- State facts, not plans that were not agreed. A decision Adi has not confirmed is marked **pending**.
- Keep entries short. Link to the commit, file, or `_lama` folder instead of copying content.
- Never delete an entry. Mark it **superseded by D-0xx** or **resolved** instead.

## Lesson format

```
### L-0xx Short title (YYYY-MM-DD)
- What happened: one or two sentences.
- Cause: why it happened.
- Rule: what to do from now on, written as an instruction.
- Check: how to verify the rule was followed (command, grep, or review step).
```

When the same kind of mistake happens twice, promote the rule into the relevant `CLAUDE.md` (root, `thesis/`, or `pipeline/`) and note "promoted to <file>" in the lesson.

## Decision format

```
### D-0xx Title (YYYY-MM-DD)
- Decision: what was decided.
- Reason: why.
- Affects: chapters, tables, figures, or code touched.
- Status: confirmed by Adi | pending advisor | superseded by D-0yy
```

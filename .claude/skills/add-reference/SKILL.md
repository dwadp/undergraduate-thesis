---
name: add-reference
description: Add a new literature reference to Mendeley, refs.json, and the references register, then cite it in a chapter. Use whenever the thesis needs a new source.
---

# Add a reference

1. **Define the need.** Write the claim that needs support and the chapter it goes into.
2. **Delegate** to the `citation-keeper` agent with:
   - the claim;
   - any candidate DOI or title;
   - the topic folder: "Landasan Teori", "Penelitian Terdahulu", "Metode Penelitian", or "Sumber Data Penelitian".

   It searches for duplicates, checks eligibility (2021–2026, journal, proceedings, or thesis, not retracted), adds the reference to Mendeley and `refs.json`, and updates `knowledge/references.md`.
3. **Read the source** (abstract at least) and confirm it supports the exact claim. If it does not, drop it and say so.
4. **Cite it** by adding `[@citekey]` at the claim in the chapter file (`thesis/content/`) or table file (`thesis/tables/`).
5. **Tell Adi** which volume, issue, and pages to enter in the Mendeley app, because the MCP cannot set them (L-004).
6. Continue with the `revise-document` procedure from step 5.

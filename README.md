# Thesis workspace

Workspace for the undergraduate thesis of I Dewa Made Adi Perdana Putra (Politeknik Negeri Bali). It holds the proposal and thesis document sources, the pipeline implementation, and a knowledge base that records progress, decisions, and lessons across sessions.

Open Claude Code at this folder:

```
cd ~/Projects/pnb/undergraduate-thesis
claude
```

`CLAUDE.md` explains how work is organised. `knowledge/README.md` explains the knowledge base.

## Layout

```
.
├── CLAUDE.md                 workspace rules, session protocol, subagents, skills
├── .claude/
│   ├── settings.json         permissions (Kuliah folder access, prompts for risky commands)
│   ├── agents/               subagents (thesis-reviewer, layout-checker, citation-keeper, ...)
│   └── skills/               workflow skills (revise-document, wrap-up, ...) and writing skills
├── knowledge/                progress, lessons, decisions, revisions, advisor feedback, references
├── thesis/                   document builders, figures, references; see thesis/README.md
└── pipeline/                 implementation repository (separate Git repository)
```

## One-time setup on the Mac

1. **Tools.**

   ```
   brew install uv poppler
   brew install --cask libreoffice
   uv tool install 'markitdown[all]'
   ```

   MarkItDown converts PDF, Word, PowerPoint, and Excel files to Markdown for reading.

   MarkItDown is already installed on Adi's Mac (confirmed 2026-12-13). Check with `markitdown --version`.

   Terraform, tflint, and terraform-docs are needed later for the pipeline.

2. **Workspace Git repository.**

   ```
   cd ~/Projects/pnb/undergraduate-thesis
   git init && git add -A && git commit -m "Set up thesis workspace"
   ```

3. **Thesis builder.**

   ```
   cd thesis
   uv sync
   uv run playwright install chromium
   uv run python scripts/build.py
   ```

   The build should report pages I 1–4, II 5–17, III 18–38, IV 39–52, V 53–54.

4. **Mendeley MCP.** Import it from Claude Desktop at user scope, so any credentials stay in `~/.claude.json` and out of Git. Run this outside a Claude Code session:

   ```
   claude mcp add-from-claude-desktop --scope user
   ```

   - Select `mendeley` in the list. Server names may contain only letters, numbers, hyphens, and underscores; if the Claude Desktop name has other characters, add it by hand instead:

     ```
     claude mcp add --scope user --transport stdio mendeley -- /Users/adiperdana/.local/bin/mendeley-mcp
     ```

     Copy any `env` values from `~/Library/Application Support/Claude/claude_desktop_config.json` with `--env NAME=value`, placed before `--transport`.
   - Check with `claude mcp list` (status should be connected) or `/mcp` inside Claude Code.

5. **Excalidraw diagram skill** (for diagrams in the pipeline repository):

   ```
   git clone https://github.com/coleam00/excalidraw-diagram-skill.git /tmp/excalidraw-diagram-skill
   cp -r /tmp/excalidraw-diagram-skill .claude/skills/excalidraw-diagram
   cd .claude/skills/excalidraw-diagram/references && uv sync && uv run playwright install chromium
   ```

6. **Word and PDF skills.**
   - Run `/skills` in Claude Code. If `docx` and `pdf` are not listed, add Anthropic's document skills from the plugin marketplace: `/plugin marketplace add anthropics/skills`, then install the document skills plugin from `/plugin`.
   - `humanizer` and `no-ai-slop` are included in `.claude/skills/` (MIT licensed).

7. **Firecrawl** (scraping public web pages):

   ```
   npx -y firecrawl-cli@latest init --all --browser
   ```

   This installs the CLI, signs in through the browser, stores the API key, and sets up the Firecrawl skill for Claude Code. Restart Claude Code afterwards. Requires Node.js.

   Firecrawl is already installed on Adi's Mac (confirmed 2026-12-13). Check with `firecrawl --version`.

8. **Pipeline repository.**

   ```
   cd pipeline
   git init && git add -A && git commit -m "Add implementation context"
   ```

   Connect it to a private GitHub repository when the Dataform setup starts.

## First session

Ask Claude Code to read `knowledge/progress.md` and confirm the open items, or start with a concrete task, such as "fix the Table 3.7 and 3.17 inconsistency". End each session with `/wrap-up`.

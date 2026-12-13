---
name: log-lesson
description: Record a mistake and the rule that prevents it in knowledge/lessons.md, immediately when it is found or when Adi corrects something. Promotes repeated lessons into CLAUDE.md rules.
---

# Log a lesson

1. **Read `knowledge/lessons.md`.**
   - If an existing lesson covers the same kind of mistake, it is now a repeat: add a dated line "Repeated on <date>: <what>" under that lesson.
   - Then promote its rule into the most specific `CLAUDE.md` (`thesis/CLAUDE.md`, `pipeline/CLAUDE.md`, or the root one) and write "Promoted to <file> on <date>" in the lesson.
2. **Otherwise add a new entry** with the next number, in the format from `knowledge/README.md`:
   - **What happened:** the concrete mistake, naming the chapter, table, file, or command.
   - **Cause:** the real reason, not "oversight".
   - **Rule:** an instruction that would have prevented it.
   - **Check:** a command, search, or agent step that detects it.
3. **Fix the mistake** itself if it is not fixed yet, and say in one line that the lesson was logged.
4. **Watch the rule's shape.** Keep it specific and checkable. Never write a rule that tells future sessions to agree with everything or stop raising problems.

# Worksheet: Task Manager Codebase Exploration

Use this worksheet to capture your thinking as you explore the codebase. The goal is to **build an accurate mental model** of the project before you start changing code.

## Setup

- Language chosen (Python / JavaScript / Java):
- Repo path to the starter code you explored:
- Date:

## Part 1 — Knowing Where to Start (Structure + Entry Points)

### Initial hypothesis (before using AI)

- What does the app do?
- What are the main user-facing commands/features?
- What technologies/frameworks/tools does it use?
- What is the entry point (where execution starts)?
- What seems confusing/unclear?

### What I found by skimming (no deep dive)

- Top-level folders and what I think they contain:
- Key files/configs and why they matter:

### AI validation (Prompt 1)

- Misconceptions corrected:
- New tech/tools I missed:
- Confirmed entry points:
- 3–5 questions to ask my team:

### Mini exploration exercise

- Experiment I ran (or will run) to verify my understanding:
- What I observed:

## Part 2 — Finding Where a Feature Lives (Task Export to CSV)

### My initial search approach

- Feature: Task Export to CSV
- Search terms used:
- Directories/files I checked first:
- Candidate files I think are relevant:

### AI guidance (Prompt 2)

- Better search terms/patterns:
- Likely files/modules involved:
- Feature “slices” (what lives where):
- Step-by-step investigation plan:

### Hypothesis: implementation plan (no code)

- Where should CSV export be implemented?
- What should be reused vs built new?
- What tests would you add/update?

## Part 3 — Domain Model (Business Concepts)

### Entities and relationships (from the code)

- Core entities/classes:
- Important fields and what they represent:
- Relationships (business meaning, not just references):

### Diagram (describe what you’d sketch)

- Boxes (entities):
- Arrows (relationships):
- Notes (key invariants / business rules):

### Glossary

| Term | Meaning in this app |
| --- | --- |
|  |  |

### AI check + questions (Prompt 3)

- Corrections/clarifications:
- Questions I can answer now:
- Questions I still can’t answer:

## Part 4 — New Business Rule Plan (No Code)

Rule:

> Tasks overdue for more than **7 days** should be automatically marked as **abandoned** unless they are **high priority**.

### Where would this rule live?

- Files/modules to change:
- Where is the “source of truth” for status rules?
- Where is “overdue” determined today?

### Plan the change

- What new status/state is required (if any)?
- When should this rule run (on list, on load, on a scheduled command, on update)?
- What edge cases need decisions (time zones, tasks without due dates, tasks already done, etc.)?

### Questions for the team

- Product/business questions:
- Technical questions (storage format, migrations, backwards compatibility):

## Reflection

- Most helpful prompt and why:
- Biggest “aha” moment:
- What I’d do differently next time:
- My next steps to deepen understanding:


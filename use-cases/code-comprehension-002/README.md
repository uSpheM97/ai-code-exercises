# Exercise: Knowing Where to Start (Codebase Comprehension)

[Instructions](https://ai.wethinkco.de/ai-software/ai-use-cases/exercises/exercise-code-comprehension-002/)

## Goal

Practice using AI to quickly build an accurate mental model of an unfamiliar codebase **without jumping straight into changes**.

You’ll practice three codebase-comprehension skills:

1. **Knowing where to start** (structure, entry points, navigation)
2. **Understanding existing code functionality** (feature flow + data flow)
3. **Deciphering complex functions and algorithms** (control flow + intent)

## Starter Code

Use the **Task Manager** starter code from `use-cases/code-algorithms`:

- **Java**: `../code-algorithms/java/TaskManager/README.md`
- **JavaScript**: `../code-algorithms/javascript/TaskManager/README.md`
- **Python**: `../code-algorithms/python/TaskManager/README.md`

## Prompt Library

Use these prompt templates as a starting point. Replace placeholders with what you’ve discovered so far and include the relevant files/snippets.

### 1) Knowing Where to Start

#### Prompt 1 — Project Structure and Technology Stack

```text
I'm a junior developer who just joined this project. I've read the README but still need help understanding the project structure and technology stack.

Here's my current understanding of the project:
- It seems to be a [your best guess at what the application does]
- It appears to use [technologies/frameworks you've identified]
- The folder structure seems to follow [pattern you've observed]

Project structure:
[Paste concise directory structure - limit to top-level folders and key subfolders]

Key configuration files:
[Paste relevant sections from package.json/pom.xml/requirements.txt/Gemfile, Docker files, etc.]

Could you:
1. Validate my understanding and correct any misconceptions
2. Identify additional key technologies, frameworks, and libraries used
3. Explain what each main folder likely contains and its purpose
4. Point out where the application entry points are located
5. Suggest 3-5 specific questions I should ask my team to deepen my understanding

I'm particularly confused about [mention specific areas of confusion, if any].

After your explanation, suggest a small exploration exercise I could do to verify my understanding of the project structure.
```

#### Prompt 2 — Finding Feature Implementation Locations

```text
I need to work on the [specific feature] in this codebase, but I'm not sure where the code for this feature lives.

My approach so far:
- I've searched for keywords like [terms you searched for]
- I looked in [directories you checked] which seemed relevant
- I think the feature might relate to [your guess about related components]

Project structure:
[Paste relevant directory structure]

Based on my search, these files might be relevant, but I'm not sure:
[Paste file names or search results that seem potentially related]

Can you help me:
1. Evaluate my search approach and suggest improvements
2. Identify which files and directories most likely contain the implementation for this feature
3. Suggest specific search terms or patterns that would be more effective
4. Explain what parts of the feature might be located in different areas of the codebase
5. Recommend a step-by-step investigation process to understand the complete feature flow

Also:
- What questions should I ask myself as I'm exploring to ensure I'm on the right track?
- What patterns should I look for to confirm I've found all the relevant parts?

After your guidance, give me a small challenge to test my understanding of how to navigate this feature's code.
```

#### Prompt 3 — Understanding Domain Models and Business Concepts

```text
Act as a senior developer who understands this codebase's domain model. I'm a junior developer trying to make sense of the business logic and domain concepts.

Here's what I've found in the codebase:
[Paste relevant model/entity classes, database schemas, or data structures]

Based on this code, my current understanding is:
- The system seems to be modeling [your interpretation of what the system represents]
- I think [Entity A] and [Entity B] are related because [your reasoning]
- The [specific field or method] appears to represent [your guess at its business purpose]
- I'm confused about why [specific aspect you don't understand]

Please:
1. Validate my current understanding, correcting any misconceptions
2. Identify the core domain concepts represented in this code
3. Explain relationships between entities in business terms (not just technical relationships)
4. Clarify domain-specific terminology or patterns I might be missing
5. Connect these models to user-facing features or business processes

Then ask me 3-5 questions to test my understanding of the business logic.

Finally, suggest a simple diagram I could sketch to visualize these relationships.
```

### 2) Understanding Existing Code Functionality

#### Prompt 1 — Understand How a Specific Feature Works

```text
I'm trying to understand how [specific feature] works in our [language/framework] codebase.
This feature seems to handle [brief description of what you think it does].

Here are the key files that appear to be involved:
1. [filepath 1] - Seems to be [your guess about purpose]
2. [filepath 2] - Might be handling [your guess]
3. [filepath 3] - Contains references to [relevant terms]

Here are code snippets from parts I'm struggling to understand:

[Snippet 1 - include imports + full function where possible]
[Snippet 2]

Could you:
1. Explain in simple terms what this component actually does
2. Walk me through the execution flow when [specific trigger/action happens]
3. Clarify how these files interact with each other
4. Identify any external dependencies or services this component relies on
5. Explain any complex code blocks
6. Provide a mental model I can use to think about this component

I'm particularly confused about [specific aspect], so extra detail there would help.

Finally: suggest 3 small, safe code-change requirements I could implement to validate my understanding (do not give the code, just the requirements).
```

#### Prompt 2 — Pair-Programming to Deepen Understanding (Guided Questions)

```text
I'd like your help deepening my understanding of a codebase by acting as my senior dev pair programmer.

First, I'll share my current understanding of the code I'm exploring. Please acknowledge what parts I've understood correctly, then guide me with thoughtful questions rather than direct explanations.

## My Current Understanding

I'm exploring [describe the specific code functionality or files you're working with]. From what I can tell, it seems to [describe what you think this code does].

The main files involved appear to be:
- [list specific files you're looking at]

I think the code works like this:
[describe what you believe happens when this code runs]

What's still unclear to me is:
- [mention specific parts that confuse you]

## What I'd like from you

1. Acknowledge what parts of my understanding seem accurate
2. Ask me 3-5 thoughtful questions that help me discover insights about:
   - What specific parts of the code actually do
   - How data moves through these functions
   - What happens in different scenarios (including error cases)
   - Why certain implementation choices were made
3. For some questions, ask me to share specific code snippets that would help answer them
4. End with a practical question about how I might use or modify this code

Please don't give direct explanations - help me discover the answers through guided questioning.
```

#### Prompt 3 — Mapping Data Flow and State Management

```text
I need help understanding how data flows through our [language/framework] application, specifically for the [feature name] functionality.

Here's what I know so far:
- The feature starts at [entry point, e.g., CLI command, API endpoint, UI action]
- It seems to involve these components/files:
  1. [Component/file 1]
  2. [Component/file 2]
  3. [Component/file 3]

Here are key code snippets that show data handling:
[Snippet showing input / initial state]
[Snippet showing transformation / processing]
[Snippet showing storage/output]

What I'm trying to understand:
1. What is the complete path data takes from input to output?
2. How and where is state managed throughout this process?
3. What transformations happen to the data at each step?
4. Where are potential points of failure in this data flow?
5. How does the application handle edge cases or errors?

I’ve noticed [specific data structure / state management approach] but I'm not sure why it was chosen over alternatives.

Help me create a clear mental model of:
1. A data flow diagram (describe in text)
2. Where and how state changes occur
3. How to debug issues in this flow
4. What to consider if I need to modify this data flow in the future

Include any relevant patterns or principles that explain the existing code decisions.
```

### 3) Deciphering Complex Functions and Algorithms

#### Prompt 1 — Step-by-Step Algorithm Walkthrough

```text
I'm trying to understand this algorithm/function in our codebase:

[Paste the full function here]

Based on my current understanding:
1. I think this function is trying to [your best guess at purpose]
2. The inputs seem to be [parameters you can identify] and it returns [what you think it returns]
3. I'm particularly confused about [specific part that's unclear]

Could you:
1. Break down the algorithm into key sections and their purposes
2. Walk through a simple example execution with concrete values
3. Explain the core technique/pattern being used
4. Highlight any non-obvious optimizations or tricks

After your explanation, ask me 2-3 targeted questions to test my understanding of:
- Underlying principles
- Edge cases
- Performance characteristics
```

#### Prompt 2 — Decipher Code with Unclear Intent / Poor Documentation

```text
I need help understanding the intent behind this poorly documented or poorly named code:

[Paste the code here, including surrounding context + call sites if possible]

Here's what I've figured out so far:
- This code appears in [where it's used in the codebase]
- It seems to be called when [when/why it's called]
- I can see it's manipulating [data structures or state it affects]
- The variable names suggest it might be [your theory]

Please help me by:
1. Suggesting better names for functions/variables that reflect their likely purpose
2. Identifying the programming patterns or techniques being used
3. Writing pseudocode that reveals the underlying intent
4. Drafting documentation comments that would make this code understandable

Then share 3-4 questions I should ask myself to validate whether this understanding is correct.

Finally: what small, safe experiments could I run to verify behavior without disrupting the system?
```

#### Prompt 3 — Untangling Complex Control Flow

```text
I'm trying to untangle the logic in this complex function with nested conditionals and loops:

[Paste the function here]

My current understanding of the control flow is:
[Describe your best attempt at tracing the logic path]

I'm particularly unsure about:
1. [Specific conditional or loop that's confusing]
2. [Another point of confusion]
3. [Any variables that change in unclear ways]

Could you:
1. Create a visual representation of the control flow (described in text)
2. Refactor into more understandable segments without changing functionality
3. Explain the key decision points and their interdependencies
4. Identify potential logic bugs or edge cases that might not be handled correctly

Then guide me through an exercise:
- Provide 2-3 specific input scenarios
- Ask me to predict what would happen in each case
- Explain what actually happens and why
```

## Common Pitfalls (and How to Avoid Them)

- **Too vague about what you already know**: Write down your best guess + reasoning, then ask the AI to validate it.
- **Starting with “how” before “why”**: First ask what problem the code solves and what the domain concepts are.
- **Asking overly broad questions**: Focus on one feature, flow, or module at a time.
- **Trusting output without verification**: Treat AI explanations as hypotheses; confirm with tracing, tests, or tiny experiments.
- **Trying to understand everything at once**: Start with the task you were assigned, then expand outward.

## Exercise: Task Manager Codebase Exploration

Create a new document to track your discoveries (use `WORKSHEET.md` in this folder as a template if you want).

### Part 1 — Understanding Project Structure

1. Skim the directory structure and config files (don’t deep-dive yet).
2. Write an initial hypothesis:
   - What the application does
   - What technologies/frameworks it uses
   - Where the entry point(s) are
3. Use **Prompt 1** (Project Structure and Technology Stack) to validate/correct your hypothesis.
4. Document what you got wrong/right and what you learned.

### Part 2 — Finding Feature Implementation

Scenario: Add a feature **“Task Export to CSV”**. Before coding, find where similar functionality would live.

1. Search for existing “export”, “file”, or serialization code.
2. Write down:
   - Search terms you used
   - Directories/files you checked
   - Candidate files you think are involved
3. Use **Prompt 2** (Finding Feature Implementation Locations).
4. Document:
   - Where you’d implement the feature
   - Which components would be affected
   - A step-by-step investigation plan

### Part 3 — Understanding the Domain Model

1. Identify core entities/classes (e.g., `Task`, `TaskStatus`, `TaskPriority`).
2. Sketch a simple diagram of relationships.
3. Use **Prompt 3** (Domain Models and Business Concepts).
4. Build a small glossary of domain terms used in the app.

### Part 4 — Practical Application (Planning Only)

Scenario: Implement a new business rule:

> Tasks overdue for more than **7 days** should be automatically marked as **abandoned** unless they are **high priority**.

1. Identify which files/modules you’d need to modify.
2. Outline the changes you would make (no code required).
3. List open questions you’d ask your team before implementing.

## Submission

Write a short document (1-2 pages) summarizing:

- Your **initial vs final** understanding of the Task Manager codebase
- The most valuable insights from each prompt
- Your approach to implementing the business rule (plan only)
- Strategies you’ll use next time you approach an unfamiliar codebase


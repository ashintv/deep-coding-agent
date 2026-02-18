---
name: react-task-completion
description: Complete React tasks in the existing workspace codebase with a clear plan, todo tracking, and repo-specific conventions
---

# React Task Completion Skill

This skill completes React tasks in the existing working codebase. It emphasizes a clear plan, todo tracking, and focused edits within the current repository structure. Do not add installation or dev commands.

## When to Use This Skill

Use this skill when you need to:

- Implement new UI or features in the React app
- Refactor or reorganize components
- Fix layout, styling, or interaction issues
- Add new screens or flows using existing patterns
- Update or extend shared utilities

## Repository Context

- App entry: `workspace/react-app/src/main.jsx`
- Primary screen: `workspace/react-app/src/App.jsx`
- Components: `workspace/react-app/src/components`
- UI primitives: `workspace/react-app/src/components/ui`
- Shared helpers: `workspace/react-app/src/lib/utils.js`
- Styles: `workspace/react-app/src/index.css`

## Task Process

### Step 1: Understand and Scope

Before editing, you MUST:

1. Restate the task in one sentence.
2. Identify the user-facing outcome and constraints.
3. List the likely files to touch based on the repository context.

### Step 2: Create a Todo List

Create a short todo list (3-5 items). Each item should:

- Map to a concrete code change
- Name the file(s) to update
- Call out any new components or shared helpers to reuse

### Step 3: Delegate Subtasks (Required for Components)

You MUST use subagents for component creation and stitching work (assembling components into pages or flows). Use subagents for other clearly separable parts when helpful. Examples of separable parts:

- New component design and JSX structure
- Stitching components into page layouts
- State and data flow changes
- Styling and layout refinements

**Subagent Prompt Template:**

```
Review the existing React codebase in workspace/react-app.
Focus on [SPECIFIC SUBTASK].
List the files to change and propose the exact edits.
Do not add installation or dev commands.
```

Run up to 3 subagents in parallel when it improves speed or clarity.

### Step 4: Make Focused Edits

1. Update page-level behavior in `workspace/react-app/src/App.jsx` or the relevant feature component.
2. Extract repeated UI into new components under `workspace/react-app/src/components`.
3. Reuse UI primitives from `workspace/react-app/src/components/ui` when possible.
4. Keep JSX and Tailwind usage consistent with existing patterns.

### Step 5: Quick Self-Check

1. Ensure imports are tidy and paths are correct.
2. Keep state and props flow clear and minimal.
3. Use Tailwind utilities or shared styles from `workspace/react-app/src/index.css`.

## Implementation Guidelines

- Prefer small components with clear props over large monoliths.
- Keep layout and styling in JSX with Tailwind classes.
- Use existing utilities in `workspace/react-app/src/lib/utils.js` before adding new helpers.
- Avoid adding new dependencies unless the task explicitly requires it.

## Output Expectations

- Provide the updated code changes.
- Summarize what changed and where.
- Suggest next steps only if needed.
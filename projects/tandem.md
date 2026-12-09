# Tandem — React task workspace

[Repository](https://github.com/Pranjhi/Kanban-Board) · [Live demo](https://tandem-pranjhi.vercel.app) · [Setup and validation](https://github.com/Pranjhi/Kanban-Board#readme)

![Actual Tandem interface](../assets/projects/kanban-board-real.jpg)

## Application and architecture

Tandem extends the original QuickSell Kanban application into a React task workspace. Users can group by status, assignee or priority; combine search and filters; create/edit tasks; and use board, timeline and workload views. dnd-kit provides pointer and keyboard drag-and-drop.

`useWorkspace.js` loads and validates the existing read-only ticket API, aborts requests on cleanup and combines refreshed records with local edits, created tasks and deletions. Browser localStorage persists those overlays, preferences and recorded activity. Failed requests offer retry; unavailable storage produces a session-only warning.

`model.js` contains pure functions for filtering, grouping, sorting, drop-property mapping and workspace metrics. The UI stays separate from these transformations, which makes the behavior directly testable.

| Source | Responsibility |
| --- | --- |
| `Workspace.jsx` | Navigation, filters, preferences and command palette |
| `useWorkspace.js` | API loading, validation, local persistence, mutations and activity |
| `model.js` | Pure task transformations and metrics |
| `Board.jsx` / `TaskDetail.jsx` | Drag-and-drop board and editable task details |
| `Views.jsx` | Task lists, timeline, workload and recorded activity views |
| `Assistant.js` | Deterministic demo suggestions behind a replaceable asynchronous adapter |

## Scope and verification boundaries

This is a browser-local workspace demonstration: edits are not written back to the API or shared between devices. Focus mode is a viewing preference, not authentication. The assistant is explicitly rule-based, with review before applying suggestions; no LLM provider is connected.

The repository includes React/application and pure-model tests, plus lint/test/build CI. Its README documents reproducible commands, deployment configuration and the retained Create React App dependency limitations. No multi-user backend, production analytics service or real LLM integration is claimed.

**Stack:** React 18 · JavaScript · dnd-kit · REST API · localStorage · CSS

[Back to profile](../README.md)

# HelpDeskPro: Prompt Templates

Replace everything in `<angle brackets>`. Paste the project context block at the start of every new chat or session.

## 0. Project context (paste once per session)

```
Project: HelpDeskPro, an IT helpdesk ticketing app (MVP).
Stack: Python 3.12, FastAPI, SQLAlchemy, Alembic, PostgreSQL (Docker Compose), Pytest, React + TypeScript (Vite), GitHub Actions, Render.
Roles: Employee, Technician, Admin.
Repo layout:
  backend/app/ (main.py, database.py, models/, schemas/, routers/, services/)
  backend/tests/
  frontend/src/
  docker-compose.yml, .env.example, docs/
Rules: small steps, no new dependencies without asking, no secrets in code, follow the existing code style.
```

## 1. Folder and file creation

```
Context: <paste project context>

Task: Create the structure for <feature or story ID, e.g. S-04 User and Ticket models>.

Requirements:
- Show the planned folder and file tree first, before any code
- Use these paths and names: <paths>
- Do not overwrite existing files; list any file that already exists and ask first
- Each new file gets only the minimum starting content (imports, empty class or function, TODO comment)

Output format:
1. File tree
2. Commands to create the folders and files (<PowerShell / bash>)
3. Content of each file in its own code block with the path as a heading

Check: after creating, give me one command to verify the structure.
```

## 2. Development (skeleton, to be refined later)

```
Context: <paste project context>

Story: <ID and title>
As a <role>, I want <goal>, so that <benefit>.

Acceptance criteria:
- <criterion 1>
- <criterion 2>

Files to change or create: <list>
Existing code to respect: <paste or name the relevant files>

Constraints:
- <e.g. use Pydantic schemas, use dependency injection for the DB session>
- Do not change: <files or behavior>

Output format:
1. Short plan (max 5 lines)
2. Code per file, with the path as a heading
3. Short explanation of the key decisions, so I can explain them myself
4. Tests that cover the acceptance criteria

<Further sections to define later: error handling, security checklist, review request, refactoring request>
```

## 3. Testing and running

Write or extend tests:

```
Context: <paste project context>

Write Pytest tests for <function, endpoint or story ID>.
Cover: success case, validation errors, missing authentication (401), wrong role (403), edge cases: <list>.
Use fixtures for the database session and test client. Use a separate test database, not the dev database.
Show only the test file(s) and any fixture changes.
```

Run and check:

```
Give me the exact commands to run <backend tests / one test file / the app / docker compose> on <Windows PowerShell>.
For each command, say what output means success and what the most common failure looks like.
```

Debug a failure:

```
This <test / command / container> fails.

Command: <command>
Full error output:
<paste the complete output>

Relevant code: <paste>
What I already tried: <list>

First explain the likely cause in 2 to 3 sentences, then give the smallest fix. Do not rewrite unrelated code.
```

## 4. Git

Branch and commit:

```
I finished <story ID and title>. Changed files: <list or paste git status>.
Give me:
1. A branch name in the format feature/<ID>-<short-name>
2. A commit message in Conventional Commits style (feat:, fix:, test:, docs:, chore:), max 72 characters in the first line
3. The git commands in order (PowerShell)
```

Pull request description:

```
Write a pull request description for <story ID and title>.
Sections: Summary (2 lines), What changed, How to test, Checklist (tests pass, no secrets, docs updated).
Changes: <paste git diff --stat or a short list>
```

Fix a git problem:

```
I am on branch <name>. I ran: <commands>.
git status shows:
<paste>
Error message:
<paste>
Explain what happened and give the safest commands to fix it. Warn me before any command that deletes or overwrites work.
```

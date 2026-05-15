# CLAUDE.md

This file provides context and conventions for AI assistants (Claude Code and similar tools) working in this repository.

## Repository Overview

**Repository:** `SP27991/Claude-Code-Shivam-`
**Purpose:** Claude Code test/demo repository for exploring and developing AI-assisted workflows.

This is a minimal repository in early stages. Currently it contains only a README. As the project grows, this file should be updated to reflect new structure and conventions.

## Current File Structure

```
/
├── README.md       # Project title and description
└── CLAUDE.md       # This file — AI assistant guidance
```

## Branch Strategy

| Branch | Purpose |
|--------|---------|
| `main` | Stable, production-ready state |
| `claude/<task-slug>` | Feature/task branches created by Claude Code sessions |

- Always develop on a feature branch — never commit directly to `main`.
- Branch names follow the pattern `claude/<short-description>-<id>` when created by Claude Code.
- Push with `git push -u origin <branch-name>`.

## Git Workflow

```bash
# Check current branch before starting work
git branch

# Stage specific files (never use git add -A blindly)
git add <file>

# Commit with a clear message explaining the why
git commit -m "message"

# Push to remote
git push -u origin <branch-name>
```

### Commit Message Conventions

- Use imperative mood: "Add feature" not "Added feature"
- Keep the subject line under 72 characters
- Focus on **why**, not what — the diff already shows what changed
- No need to reference Claude session IDs in commit messages

## Development Conventions

### General

- Prefer editing existing files over creating new ones
- Do not add comments that restate what the code already makes obvious
- Do not create documentation files unless explicitly requested
- Do not add unused code, fallbacks, or abstractions for hypothetical future needs

### When Adding Code

- Validate only at system boundaries (user input, external APIs)
- Trust framework and internal guarantees — no defensive over-coding
- Three similar lines is better than a premature abstraction

### Security

- Never commit secrets, credentials, or `.env` files
- Watch for common vulnerabilities: SQL injection, XSS, command injection (OWASP Top 10)
- If insecure code is introduced, fix it immediately

## Working With This Repository

Since this repository is in early stages:

1. Check `README.md` for the latest project description before starting tasks.
2. When adding new features, update this `CLAUDE.md` to reflect new structure, dependencies, and conventions.
3. If a tech stack is established (language, framework, package manager), document it here under a new **Tech Stack** section.

## Keeping CLAUDE.md Up to Date

Update this file whenever:
- A new language, framework, or major dependency is added
- The directory structure changes significantly
- New development scripts or workflows are introduced
- Testing or linting conventions are established

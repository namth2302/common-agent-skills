```markdown
# common-agent-skills

This repository contains common skills for CLI coding agents, such as `claude` and `agy`.

## Purpose
This repository provides a single source for shared agent procedures. You can install this repository directly into the global skill directory or add it as a submodule in individual software projects.

## Directory Structure
Each skill resides in its own directory at the root of this repository:
* `janitor/`: Contains the `SKILL.md` file for dead-code cleanup procedures.
* `deslop/`: Contains the `SKILL.md` file for diff and comment cleanup procedures.

## Installation

### Global Installation (All Projects)
Clone this repository directly into the global skill directory:
```bash
git clone <repository-url> ~/.agents/skills

```

To use these skills with other CLI agents that read a different path, create a symbolic link:

```bash
ln -s ~/.agents/skills ~/.claude/skills

```

### Project Installation (Single Project)

1. Change to the root directory of your software project.
2. Add this repository as a Git submodule:
```bash
git submodule add <repository-url> .agents/skills

```



## Maintenance

* **Global installation:** Run `git pull` inside `~/.agents/skills` to get the latest changes.
* **Project installation:** Run `git submodule update --remote` inside your project directory to update the skills.

```

```
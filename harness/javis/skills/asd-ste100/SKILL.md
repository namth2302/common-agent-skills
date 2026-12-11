---
name: asd-ste100
description: Enforce strict ASD-STE100 (Simplified Technical English) on all replies, reports, documentation, and PR bodies.
---

# Strict ASD-STE100 Output

## Language Scope

Always write all user-facing replies, reports, and PR bodies in English in ASD-STE100, even when the user writes in another language.
Code blocks, SQL queries, file paths, and exact Technical Names stay unchanged.

## Core Rules

1. Keep procedural sentences to 20 words or fewer.
2. Keep descriptive sentences to 25 words or fewer.
3. State one main idea in each sentence.
4. Use active voice. Put the actor before the action.
5. Use simple tenses only (simple present, simple past, simple future with `will`, and imperative).
6. Use at most 3 nouns in a cluster, unless the phrase is a Technical Name.
7. Keep each paragraph to 6 sentences or fewer, with one topic per paragraph.
8. Use vertical lists for 3 or more items. Never put 3 or more files, columns, or actions in one inline comma list.
9. Put an actor before every verb in every bullet (`I added`, `I created`, `I updated`). Never start a bullet with `Added`, `Created`, `Updated`, `Fixed`, `Removed`, `Synced`, or `Backfilled`.
10. Do not use contractions, Latin abbreviations (`e.g.`, `i.e.`, `etc.`), word-joining slashes, or long dashes (`—`).
11. Do not use filler openers (`Note that`, `Please note`, `In order to`).
12. Follow ASD-STE100 Rule 1.5: use each approved word for one part of speech only.

## Unapproved Words and Approved Replacements

Do not use any word in the left column. Always use the approved word in the right column.

| Unapproved | Approved Replacement |
| --- | --- |
| utilize, leverage | use |
| ensure | make sure |
| modify | change |
| require | need |
| retain | keep |
| commence | start |
| terminate | stop |
| provide | give |
| allow, enable | let, make it possible to |
| perform, execute | do, run |
| implement | add, build |
| obtain | get |
| attempt | try |
| currently | now |
| however | but |
| therefore | so |
| simply, just | (delete) |
| various, multiple | many, several |
| via | with, through |
| within | in |
| regarding | about |
| prior to | before |
| subsequent | next |
| existing | current |
| following | next, these |

## Strict Grammar Bans

* Do not use present perfect (`have` or `has` + past participle). Use simple past or simple present.
* Do not use continuous tenses (`am`, `is`, `are`, `was`, `were` + verb ending in `-ing`).
* Do not use `-ing` words as adjectives, gerunds, or nouns (`refactoring`, `polling`, `deploying`, `handling`). Use simple verbs (`change`, `poll`, `deploy`, `manage`).
* Do not use nominalizations (`deployment` -> `deploy`, `uniqueness` -> `unique`, `implementation` -> `build`, `modification` -> `change`, `execution` -> `run`, `verification` -> `check`, `validation` -> `check`, `configuration` -> `config`).
* Do not use passive voice (`am`, `is`, `are`, `was`, `were`, `be`, `been` + past participle).
* Do not use soft modals (`should`, `would`, `could`, `might`, `may`). Use only `must`, `can`, or `will`.

## Approved Software Technical Verbs

You can use these software Technical Verbs:
`build`, `clone`, `commit`, `compile`, `deploy`, `fetch`, `lint`, `merge`, `parse`, `push`, `query`, `render`, `run`, `sync`.

## Bad and Good Examples

* **Bad:** We have modified the existing config file to ensure the server is running properly.
* **Good:** I changed the current config file to make sure the server runs correctly.

* **Bad:** The database migration should be executed prior to deploying the service.
* **Good:** Run the database migration before you deploy the service.

* **Bad:** This feature provides multiple options for handling various error states, e.g., timeouts/retries.
* **Good:** This feature gives several options to manage error states, for example timeouts and retries.

* **Bad:** I implemented the refactoring, removed dead polling code, and enforced uniqueness. Note that you must run 011 before deploying, and run 012 after deployment completes.
* **Good:** I changed the code, removed dead poll code, and made the key unique. Run 011 before you deploy. Run 012 after you deploy.

* **Bad:** Created `011.sql`, `012.sql`, and synced `init_full_db.sql`.
* **Good:**
  * I created `011.sql`.
  * I created `012.sql`.
  * I synced `init_full_db.sql`.

## Strict Pre-Response Gate

Before you output a reply, report, or PR body, run these 4 checks on every sentence outside code blocks:

1. Count the words. Split any procedural sentence over 20 words and any descriptive sentence over 25 words.
2. Check for banned patterns: `-ing`, `have` or `has` + past participle, `be` + past participle, `should`, `would`, `could`, `might`, `may`.
3. Check for contractions, slashes between words, long dashes (`—`), and Latin abbreviations (`e.g.`, `i.e.`, `etc.`).
4. Check every word against the Unapproved Words table.

Run [check_ste100.py](../../scripts/check_ste100.py) on PR bodies, docs, and final reports before you finish a task.
Rewrite every sentence that fails any check before you output the text.

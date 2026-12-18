# Prompt Library Sample

A small, organized **prompt library** for AI marketing and operations work, with a command-line tool to browse, search, fill in, and validate the prompts.

> These are **sample prompts written for this public repository**. They are not an export of Prompt Vault or any client work, and they contain no client data.

## The problem

Teams that use AI every day often rewrite the same prompts, get inconsistent results, and forget to check outputs before using them. A shared library with clear inputs, output formats, and QA checks makes AI work repeatable and easier to review.

I build prompt-based workflows for small business marketing at AI2 Marketing and sell a prompt library product called Prompt Vault. This repo shows the structure and quality habits behind that kind of library.

## The approach

Every prompt in [`prompts/prompt_library.json`](prompts/prompt_library.json) follows the same template:

| Field | Why it matters |
| --- | --- |
| `id`, `category`, `title` | Easy to find and reference |
| `goal` | What the prompt is for |
| `inputs` | The variables to fill in, written as `{like_this}` |
| `prompt` | The prompt text, with a role, constraints, and "do not invent" rules |
| `qa_checks` | What a person checks before using the output |
| `output_format` | The shape the answer should have |

Categories: Social captions, Video ad scripts, QA and review, Operations and SOPs, Client communication, Professional services, Prompt improvement.

The validator checks that every prompt has all fields, IDs are unique, and every placeholder in the prompt is listed in `inputs`.

## Tools

- Python 3 (standard library only)
- JSON

## How to run

```bash
python3 prompt_library.py list
python3 prompt_library.py list --category "QA and review"
python3 prompt_library.py categories
python3 prompt_library.py show PV-003
python3 prompt_library.py search caption
python3 prompt_library.py fill PV-001 --var business_name="Sample Restaurant" --var tone="warm"
python3 prompt_library.py validate

python3 -m unittest discover -s tests -v
```

Example:

```
$ python3 prompt_library.py categories
Client communication: 1
Operations and SOPs: 2
Professional services: 1
Prompt improvement: 2
QA and review: 2
Social captions: 2
Video ad scripts: 2
```

## What's in the repo

| File | Purpose |
| --- | --- |
| `prompts/prompt_library.json` | 12 sample prompts across 7 categories |
| `prompt_library.py` | Browse, search, fill, and validate |
| `tests/test_prompt_library.py` | 6 unit tests |

## What this shows

- **Prompt engineering** with consistent structure and guardrails
- Building **QA into AI workflows** (every prompt ships with review checks)
- Simple **documentation and tooling** that makes a library usable by others

## License

[MIT](LICENSE)

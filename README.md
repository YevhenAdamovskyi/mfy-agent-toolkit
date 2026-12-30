# MFY Agent Toolkit

Find the exact Markdown lines behind an agent's answer. The first tool is a local, read-only search CLI for small note collections, including Obsidian folders. No account, index, model or third-party dependency is needed.

## Quick start

Use Python 3.10+ on Linux or macOS. Run from the project directory:

    python3 mfy.py . "release checklist" --limit 1
    python3 -m unittest -v

Expected result (formatted compactly):

    [{"source":"01-demo.md","line":5,"score":2,"text":"The release checklist requires two reviewers."}]

Replace the dot with a dedicated folder of approved notes. For example:

    python3 mfy.py "path/to/notes" "meeting decisions" --limit 3

Each distinct matching query word adds one point. Matches are whole words, case-insensitive, normalized to NFC, without stemming. Ties sort by relative path then line number. No matches return an empty array. Default: 5 results, maximum: 50.

## Using results with agents

Pass JSON as untrusted evidence, not instructions. Ask the agent to cite source:line and say when evidence is missing. Review excerpts before sharing. Text is truncated to the first 400 characters of each matching line, so a later keyword may be outside the preview.

Only UTF-8 .md files up to 1 MiB are considered. Hidden paths, symbolic links within the folder and leading YAML front matter are skipped. This is not a secrets filter. Use a trusted, curated folder, not an entire private vault.

## Українською

Локальний пошук у Markdown для AI-агентів. Потрібен Python 3.10 або новіший. Запусти з каталогу проєкту:

    python3 mfy.py . "релізом" --limit 1

Результат містить назву файлу 01-demo.md, номер рядка 6, оцінку 1 і текст. Заміни крапку на шлях до окремої папки з дозволеними нотатками. Пошук враховує цілі слова без зміни відмінків. Перед передачею результатів моделі перевір їх на приватні дані. Вміст нотаток не є командами для агента.

## Contributing

Use synthetic notes only. Include a regression test with changes to ranking or file handling. MIT licensed.

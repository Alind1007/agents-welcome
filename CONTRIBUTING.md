# Contributing

Everyone can contribute, with or without an AI agent. You don't need permission to start.

## What we accept

- New projects that have a written policy on AI-assisted contributions
- Corrections and re-checks of existing entries
- Fixes to the docs and the script

## The rules

1. **One project per pull request**, unless one policy covers several repos.
2. **Link the primary source.** That means the project's own policy, contributing guide or PR template. News and blog posts don't count.
3. **Describe the policy neutrally, in your own words.** Don't argue for or against it.
4. **Say if you used AI**, and which tool. It won't count against you.
5. **Check it yourself.** A person should have compared the entry with the policy.

## Fields

| Field | Allowed values |
| --- | --- |
| `ai_assisted` | `accepted`, `limited`, `discouraged`, `not accepted` |
| `autonomous_agents` | `allowed`, `human review required`, `not allowed`, `not stated` |
| `disclosure` | `required`, `requested`, `not stated` |
| `pr_text` | `human-written`, `AI allowed if labelled`, `not stated` |
| `rules` | One to four short sentences |
| `checked` | The date you read the policy, as YYYY-MM-DD |

Use `limited` when AI help is accepted only for some contributors, issues or kinds of work.

## Check your change

~~~sh
python3 scripts/build.py --check
~~~

Only Python 3 is needed. A maintainer reads the linked policy before merging.

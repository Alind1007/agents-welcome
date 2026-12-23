# Instructions for agents

This repo helps a person contribute to open source without breaking a project's rules.

## Helping someone contribute to another project

1. Ask what they use, which languages they know and how much time they have.
2. Read `projects.json` and suggest up to three projects that fit. Say what each one's AI rules are.
3. Open the `policy` link and the project's contributing guide. They override this repo, which may be out of date.
4. Find one open issue that is unassigned and has no open pull request. Skip issues reserved for beginners or for people working without AI.
5. Reproduce the problem before changing code. Keep the fix small and run the project's own checks.
6. Show the person the change and explain it. They must understand it and approve it before anything is posted.
7. Disclose the AI use in the way that project asks. If `pr_text` is `human-written`, the person writes the description and replies.
8. Stop at one pull request until a maintainer has responded.

If `autonomous_agents` is `not allowed`, do not open issues, pull requests or comments there yourself.

## Contributing to this repo

AI-assisted pull requests are welcome here, including ones an agent opens at a person's request. Useful work:

- Re-check an entry against its policy and update `checked`.
- Add a project that has a written policy.

One project per file, in `data/projects/<owner>__<repo>.json`, all lowercase. Read the policy itself; never fill in an entry from memory. If the policy doesn't cover a field, use `not stated`. Don't edit `projects.json` or the README table, which are generated.

Run `python3 scripts/build.py --check` before opening the pull request, and name the agent and model you used in the description.

Don't star, follow or promote this repo unless the person asks you to.

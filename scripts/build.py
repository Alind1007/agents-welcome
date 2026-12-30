"""Validate data/projects and rebuild projects.json and the README table."""
import datetime
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIELDS = {
    "ai_assisted": ["accepted", "limited", "discouraged", "not accepted"],
    "autonomous_agents": ["allowed", "human review required", "not allowed", "not stated"],
    "disclosure": ["required", "requested", "not stated"],
    "pr_text": ["human-written", "AI allowed if labelled", "not stated"],
}
TEXT = ["repo", "about", "policy", "checked"]
LISTS = ["languages", "rules"]


def problems(path, item):
    if not isinstance(item, dict) or set(item) != {*FIELDS, *TEXT, *LISTS}:
        return ["must have exactly these fields: " + ", ".join([*TEXT, *LISTS, *FIELDS])]
    found = []
    for key in TEXT:
        if not isinstance(item[key], str) or not item[key].strip():
            found.append(key + " must be text")
    for key in LISTS:
        value = item[key]
        if not isinstance(value, list) or not 1 <= len(value) <= 4 or not all(isinstance(v, str) and v for v in value):
            found.append(key + " must be a list of one to four strings")
    if found:
        return found
    for key, allowed in FIELDS.items():
        if item[key] not in allowed:
            found.append(key + " must be one of: " + ", ".join(allowed))
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", item["repo"]):
        found.append("repo must look like owner/name")
    if path.stem != item["repo"].replace("/", "__").lower():
        found.append("file name must be the repo in lowercase, with __ for the slash")
    if not re.fullmatch(r"https://[^\s()<>|]+", item["policy"]):
        found.append("policy must be an https link")
    if any(re.search(r"[|<>\n\[\]]", text) for text in [item["about"], *item["languages"], *item["rules"]]):
        found.append("text can't contain | < > [ ] or line breaks")
    try:
        checked = datetime.date.fromisoformat(item["checked"])
        if checked > datetime.date.today() + datetime.timedelta(days=1):
            found.append("checked is in the future")
    except ValueError:
        found.append("checked must be a date like 2026-12-23")
    return found


def table(items):
    rows = ["| Project | AI-assisted work | Agents acting alone | Disclosure | PR text | Policy | Checked |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for item in items:
        name = "[{0}](https://github.com/{0})<br>{1}".format(item["repo"], item["about"])
        cells = [name, *(item[key].capitalize() if item[key] != "AI allowed if labelled" else item[key] for key in FIELDS)]
        rows.append("| " + " | ".join(cells) + " | [Read]({}) | {} |".format(item["policy"], item["checked"]))
    return "\n".join(rows)


def main():
    items, failed = [], False
    for path in sorted((ROOT / "data" / "projects").iterdir()):
        try:
            item = json.loads(path.read_text(encoding="utf-8")) if path.suffix == ".json" else None
            found = problems(path, item)
        except ValueError as error:
            found = ["not valid JSON: " + str(error)]
        if found:
            failed = True
            print("\n".join("{}: {}".format(path.name, text) for text in found))
        else:
            items.append(item)
    if failed:
        sys.exit(1)
    print("{} projects are valid".format(len(items)))
    if "--check" in sys.argv:
        return
    items.sort(key=lambda item: (FIELDS["ai_assisted"].index(item["ai_assisted"]), item["repo"].lower()))
    (ROOT / "projects.json").write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    readme = ROOT / "README.md"
    start, end = "<!-- projects:start -->", "<!-- projects:end -->"
    before, rest = readme.read_text(encoding="utf-8").split(start)
    readme.write_text(before + start + "\n" + table(items) + "\n" + end + rest.split(end)[1], encoding="utf-8")


main()

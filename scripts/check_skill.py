"""Offline structural checks for the HAI repository's Markdown and YAML layout."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "human-agent-interaction"
CAPABILITIES = "deliver clarify design delegate review verify explain retro handoff".split()
LINK = re.compile(r"\]\(([^)]+)\)")


def check() -> list[str]:
    errors = []
    entry = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    front = re.match(r"\A---\n(.*?)\n---\n", entry, re.S)
    if not front:
        errors.append("SKILL.md: missing YAML frontmatter")
    else:
        # Read the repository's one-line top-level scalar format.
        fields = re.findall(r"^([a-z-]+):[ \t]*(.*)$", front[1], re.M)
        values = dict(fields)
        if len(fields) != len(values):
            errors.append("SKILL.md: duplicate frontmatter key")
        if values.get("name") != SKILL.name:
            errors.append("SKILL.md: name must match the skill folder")
        if not 1 <= len(values.get("description", "").strip()) <= 1024:
            errors.append("SKILL.md: description must contain 1–1024 characters")
        if values.get("disable-model-invocation") != "true":
            errors.append("SKILL.md: disable-model-invocation must be true")
    policy = (SKILL / "agents" / "openai.yaml").read_text(encoding="utf-8")
    if not re.search(r"^policy:\n  allow_implicit_invocation: false[ \t]*$", policy, re.M):
        errors.append("agents/openai.yaml: Codex implicit invocation must be disabled")
    rows = re.findall(r"^\| `([a-z]+)` \| \[[^\]]+\]\(([^)]+)\) \|$", entry, re.M)
    if rows != [(capability, f"references/{capability}.md") for capability in CAPABILITIES]:
        errors.append("SKILL.md: expected nine unique routes to the matching reference files")
    for document in sorted([*ROOT.glob("*.md"), *SKILL.rglob("*.md")]):
        for line, content in enumerate(document.read_text(encoding="utf-8").splitlines(), 1):
            for link in LINK.findall(content):
                target = urlsplit(link)
                if not target.scheme and not target.netloc and target.path:
                    if not (document.parent / unquote(target.path)).exists():
                        errors.append(f"{document.relative_to(ROOT)}:{line}: missing link {link}")
    return errors


def main() -> int:
    try:
        errors = check()
    except (OSError, ValueError) as exc:
        errors = [str(exc)]
    for error in errors:
        print(f"FAIL: {error}")
    if not errors:
        print("PASS: HAI frontmatter, nine capability routes, invocation flags and local links")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())

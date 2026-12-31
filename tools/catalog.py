from pathlib import Path
import re
import json
import argparse
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {
    "development": "AI development, architecture and testing",
    "gamedev": "Game design, gameplay and production",
    "gamedev/engines": "Game engines and technical stacks",
    "gamedev/engines/roblox": "Roblox technical knowledge base",
    "gamedev/physics": "Physics and simulation",
    "art": "Art direction, assets and graphics",
    "audio": "Sound, music and voice",
    "automation": "Automation",
    "resources": "Assets, tools and resource directories",
}
EXCLUDED = {
    "README.md", "AGENTS.md", "CONTRIBUTING.md", "CATALOG.md",
    "gamedev/engines/roblox/AGENTS.md",
    # Exact MIT-licensed source files lack an H1 and are indexed once by the
    # portable guide development/grill-me.md, not as duplicate guides.
    "development/grill-me/upstream/grill-me/SKILL.md",
    "development/grill-me/upstream/grilling/SKILL.md",
}
GENERATED = {"CATALOG.md", "catalog.json"}
LINK = re.compile(r'\]\((?:<([^>]+)>|([^\s)]+))(?:\s+"[^"]*")?\)')
FENCE = re.compile(r"^\s*(?:```|~~~).*?$", re.M)

def documents(root=ROOT):
    for f in sorted(root.rglob("*.md"), key=lambda x: x.as_posix().lower()):
        path = f.relative_to(root).as_posix()
        if any(part.startswith(".") for part in f.relative_to(root).parts):
            continue
        yield path, f.read_text(encoding="utf-8-sig")

def group(path):
    return next((g for g in sorted(GROUPS, key=len, reverse=True)
                 if path.startswith(g + "/")), None)

def title_of(path, body):
    m = re.search(r"^#\s+(.+)$", body, re.M)
    if not m:
        raise ValueError(f"{path}: missing H1")
    return m[1].strip()

def catalog(root=ROOT):
    entries = []
    for path, body in documents(root):
        # Exact upstream skill/reference files are indexed once by the local guide.
        if path in EXCLUDED or path.startswith("gamedev/awesome-gamedev-skills/upstream/"):
            continue
        g = group(path)
        if g is None:
            raise ValueError(f"Unclassified guide: {path}")
        headings = [m.strip() for m in re.findall(r"^#{2,3}\s+(.+)$", body, re.M)]
        entries.append({"id": path.removesuffix(".md"), "path": path,
                        "title": title_of(path, body), "category": g,
                        "topics": headings})
    return {"schema_version": 1, "categories": GROUPS, "guides": entries}

def markdown(data):
    out = ["# Каталог руководств", "",
           "Автоматически создан из заголовков файлов. Редактируй исходный документ, а не этот индекс.",
           "Для выбора под задачу: [маршрутизатор](gamedev/router.md).",
           f"Всего документов: **{len(data['guides'])}**.", ""]
    for g, label in GROUPS.items():
        out.extend([f"## {label}", ""])
        for entry in data["guides"]:
            if entry["category"] == g:
                out.append(f"- [{entry['title']}]({entry['path']})")
        out.append("")
    return "\n".join(out)

def validate_links(root=ROOT):
    errors = []
    for path, body in documents(root):
        # Ignore shell examples and other fenced snippets; do not open external URLs.
        in_fence = False
        for n, line in enumerate(body.splitlines(), 1):
            if FENCE.match(line):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for match in LINK.finditer(line):
                target = match[1] or match[2]
                if not target or target.startswith("#"):
                    continue
                parts = urlsplit(target)
                if parts.scheme or parts.netloc:
                    continue
                relative = unquote(parts.path)
                destination = (root / path).parent / relative
                if relative.startswith("/"):
                    destination = root / relative.lstrip("/")
                if not destination.resolve().is_relative_to(root.resolve()) or not destination.exists():
                    errors.append(f"{path}:{n}: broken local link {target}")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate without editing")
    args = parser.parse_args()
    data = catalog()
    expected = {"CATALOG.md": markdown(data), "catalog.json": json.dumps(data, ensure_ascii=False, indent=2) + "\n"}
    errors = []
    for name, value in expected.items():
        path = ROOT / name
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != value:
                errors.append(f"{name}: stale; run python tools/catalog.py")
        else:
            path.write_text(value, encoding="utf-8", newline="\n")
    errors.extend(validate_links())
    for error in errors:
        print(error, file=sys.stderr)
    print(f"{len(data['guides'])} guides, {len(GROUPS)} categories; {len(errors)} error(s)")
    return bool(errors)

if __name__ == "__main__":
    raise SystemExit(main())

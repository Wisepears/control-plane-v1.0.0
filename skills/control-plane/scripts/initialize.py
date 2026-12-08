"""Initialize or upgrade a project from this control-plane release."""

import argparse
import os
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path
from tempfile import NamedTemporaryFile

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

PACKAGE = Path(__file__).resolve().parents[1]
VERSION_FILE = Path(".agents/skills/control-domain-workflow/VERSION")
LEGACY_VERSION_FILE = Path("foundation/control-plane/VERSION")
SHARED_DOCUMENTS = {
    Path("foundation") / name
    for name in ("communication-core.md", "控制面大师.md", "关于内容维护.md", "关于所有的产出.md", "关于新文件.md")
}
SHARED_DIRS = (
    Path(".agents/skills/control-domain-workflow"),
    Path(".agents/skills/pain-point-synthesis"),
    Path(".agents/skills/deferred-discussion-list"),
    Path("foundation/skills/mattpocock"),
)
START = b"<!-- control-plane:start -->"
END = b"<!-- control-plane:end -->"

LEGACY_TARGETS = {
    "foundation/control-plane/workflow.md": ".agents/skills/control-domain-workflow/SKILL.md",
    "foundation/control-plane/output-template.md": ".agents/skills/control-domain-workflow/references/output-template.md",
    "foundation/control-plane/pain-point-synthesis.md": ".agents/skills/pain-point-synthesis/SKILL.md",
    "foundation/control-plane/archive-entry.md": ".agents/skills/pain-point-synthesis/references/archive-entry.md",
    "foundation/control-plane/deferred-discussion-list.md": ".agents/skills/deferred-discussion-list/SKILL.md",
    "foundation/skills/mattpocock/writing-for-agents/writing-for-agents.md": "foundation/skills/mattpocock/writing-for-agents/SKILL.md",
    "foundation/skills/mattpocock/writing-great-skills/writing-great-skills.md": "foundation/skills/mattpocock/writing-great-skills/SKILL.md",
    "domain/README.md": "domain/GLOSSARY.md",
}
LINK = re.compile(r"\]\(([^)\n]+)\)")
SKIP_PARTS = {".git", "backup", "node_modules", "output", "tmp", ".tmp"}


def saved_bytes(path):
    return path.read_bytes() if path.exists() else None


def lf(data):
    return data.replace(b"\r\n", b"\n")


def collect_files(root):
    return {file.relative_to(root): file.read_bytes() for file in root.rglob("*") if file.is_file()}


def check_path(target, relative):
    path = target
    for part in relative.parts:
        if path.exists() and not path.is_dir():
            raise ValueError(f"路径被文件占用 {path}")
        path /= part
        if path.is_symlink() or (path.exists() and path.resolve() != path):
            raise ValueError(f"目标路径有链接 {path}")
    if path.exists() and not path.is_file():
        raise ValueError(f"需要文件路径 {path}")
    return path


def is_shared(relative):
    if relative in SHARED_DOCUMENTS:
        return True
    return any(directory == relative.parent or directory in relative.parents for directory in SHARED_DIRS)


def entrypoint(existing, template):
    if existing is None:
        return template
    if lf(template).strip() in lf(existing).strip():
        return existing
    newline = b"\r\n" if b"\r\n" in existing else b"\n"
    body = lf(template).replace(b"\n", newline).rstrip(b"\r\n")
    wrapped = START + newline + body + newline + END + newline
    if START in existing or END in existing:
        start, end = existing.find(START), existing.find(END)
        if start < 0 or end <= start or existing.count(START) != 1 or existing.count(END) != 1:
            raise ValueError("AGENTS.md 的控制面标记不完整")
        prefix = existing[:start]
        tail = existing[end + len(END):].lstrip(b"\r\n")
        if tail:
            tail = newline + tail
        return prefix + wrapped + tail
    separator = newline if existing.endswith(newline) else newline + newline
    return existing + separator + wrapped


def is_link_target(raw):
    path = raw.strip()
    if path.startswith("<") and path.endswith(">"):
        path = path[1:-1].strip()
    if not path or path.startswith("#") or "://" in path or "%" in path:
        return None
    if path.startswith("/") or re.match(r"^[A-Za-z]:[/\\]", path):
        return None
    if ' "' in path or " '" in path:
        path = path.split(' "', 1)[0].split(" '", 1)[0]
    return path


def rewrite_links(target):
    changes = []
    root = target.resolve()
    for path in sorted(target.rglob("*.md")):
        relative = path.relative_to(target)
        if SKIP_PARTS.intersection(relative.parts):
            continue
        if relative.parts[:2] == ("foundation", "control-plane"):
            continue
        try:
            original = path.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError):
            continue

        def replace(match):
            raw = match.group(1)
            linked = is_link_target(raw)
            if linked is None:
                return match.group(0)
            path_part, _, anchor = linked.partition("#")
            if not path_part:
                return match.group(0)
            try:
                old = (path.parent / path_part).resolve()
                old_relative = old.relative_to(root).as_posix()
            except (OSError, ValueError):
                return match.group(0)
            new_relative = LEGACY_TARGETS.get(old_relative)
            if new_relative is None:
                return match.group(0)
            new_path = os.path.relpath(root / new_relative, path.parent).replace("\\", "/")
            if anchor:
                new_path += "#" + anchor
            if raw.strip().startswith("<"):
                new_path = "<" + new_path + ">"
            return "](" + new_path + ")"

        updated = LINK.sub(replace, original)
        if updated != original:
            changes.append((path, original.encode("utf-8"), updated.encode("utf-8")))
    return changes


def plan(target, upgrade):
    version = (PACKAGE / "VERSION").read_bytes()
    installed = saved_bytes(check_path(target, VERSION_FILE))
    legacy = saved_bytes(check_path(target, LEGACY_VERSION_FILE))
    migrating = False
    if installed is None and legacy is not None:
        if not upgrade:
            old = legacy.decode("utf-8", "replace").strip()
            new = version.decode("utf-8", "replace").strip()
            raise ValueError(f"项目使用控制面 {old}；加 --upgrade 迁移到 {new}")
        migrating = True
    elif installed is not None and lf(installed) != lf(version):
        old = installed.decode("utf-8", "replace").strip()
        new = version.decode("utf-8", "replace").strip()
        raise ValueError(f"项目已经使用控制面 {old}，当前发布是 {new}")

    templates = collect_files(PACKAGE / "assets/project")
    assert templates
    if lf(templates[VERSION_FILE]) != lf(version):
        raise ValueError("skills/control-plane/VERSION 与模板版本不一致")

    changes = []
    for relative, desired in sorted(templates.items()):
        path = check_path(target, relative)
        existing = saved_bytes(path)
        if relative == Path("AGENTS.md"):
            desired = entrypoint(existing, desired)
        elif existing is not None:
            if lf(existing) == lf(desired):
                continue
            if installed is not None or migrating:
                if not is_shared(relative):
                    continue  # Published templates become project-owned files.
            else:
                raise ValueError(f"已有内容与控制面模板冲突 {relative}")
        if existing != desired:
            changes.append((path, existing, desired))
    if migrating:
        handled = {path for path, _, _ in changes}
        changes.extend(change for change in rewrite_links(target) if change[0] not in handled)
    return changes, migrating


def replace_file(path, desired):
    with NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        temporary = Path(temp.name)
        try:
            temp.write(desired)
            temp.close()
            os.chmod(temporary, path.stat().st_mode)
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)


def apply(changes):
    created_dirs = []
    written = []
    try:
        for path, existing, desired in changes:
            missing = []
            parent = path.parent
            while not parent.exists():
                missing.append(parent)
                parent = parent.parent
            for folder in reversed(missing):
                folder.mkdir()
                created_dirs.append(folder)
            if existing is None:
                with path.open("xb") as output:
                    written.append((path, None, desired))
                    output.write(desired)
            else:
                if path.read_bytes() != existing:
                    raise ValueError(f"预检后文件发生变化 {path}")
                replace_file(path, desired)
                written.append((path, existing, desired))
    except (OSError, ValueError):
        for path, original, desired in reversed(written):
            current = saved_bytes(path)
            if original is None and current is not None and desired.startswith(current):
                path.unlink()
            elif original is not None and current == desired:
                replace_file(path, original)
        for folder in reversed(created_dirs):
            if not any(folder.iterdir()):
                folder.rmdir()
        raise


def archive_legacy(target):
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup = target / "foundation/backup" / f"{stamp}-control-plane-v1.0.1"
    suffix = 2
    while backup.exists():
        backup = target / "foundation/backup" / f"{stamp}-control-plane-v1.0.1-{suffix}"
        suffix += 1
    moved = []
    legacy_dir = target / "foundation/control-plane"
    if legacy_dir.exists():
        backup.mkdir(parents=True)
        shutil.move(str(legacy_dir), str(backup / "control-plane"))
        moved.append(backup / "control-plane")
    for relative in (
        Path("foundation/skills/mattpocock/writing-for-agents/writing-for-agents.md"),
        Path("foundation/skills/mattpocock/writing-great-skills/writing-great-skills.md"),
        Path("domain/README.md"),
    ):
        path = target / relative
        if path.exists():
            destination = backup / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(path), str(destination))
            moved.append(destination)
    return backup if moved else None


def main():
    parser = argparse.ArgumentParser(description="为项目初始化控制面和领域面")
    parser.add_argument("--target", type=Path, required=True, help="已有的项目根目录")
    parser.add_argument("--dry-run", action="store_true", help="只列出拟落地的文件")
    parser.add_argument("--upgrade", action="store_true", help="把 v1.0.1 目录迁移到当前发布")
    args = parser.parse_args()
    target = args.target.resolve()
    if not target.is_dir():
        parser.error(f"项目目录不存在 {target}")
    try:
        changes, migrating = plan(target, args.upgrade)
        if not args.dry_run:
            apply(changes)
            backup = archive_legacy(target) if migrating else None
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    for path, existing, _ in changes:
        verb = "创建" if existing is None else "更新"
        print(f"{verb} {path.relative_to(target)}")
    if migrating and not args.dry_run and backup is not None:
        print(f"归档旧版 {backup.relative_to(target)}")
    if not changes:
        print("无需改动")
    elif args.dry_run:
        print("预检完成")
    else:
        print("升级完成" if migrating else "初始化完成")


if __name__ == "__main__":
    main()
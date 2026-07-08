#!/usr/bin/env python3
"""
将项目中所有 panda 字样替换为 panda。
处理范围：文件内容 + 文件名 + 目录名。
支持三种大小写变体：panda → panda / Panda → Panda / PANDA → PANDA

用法：
  python rename_to_panda.py [目录] [--dry-run]

  --dry-run   仅预览，不实际修改文件
"""

import os
import sys
import argparse
from pathlib import Path

# ── 跳过目录 ──────────────────────────────────────────────────────────────────
SKIP_DIRS = {
    ".git", ".dart_tool", ".idea", "build",
    "__pycache__", "node_modules", "vendor",
}

# ── 跳过的二进制扩展名 ──────────────────────────────────────────────────────────
SKIP_EXTENSIONS = {
    # 图片
    ".png", ".jpg", ".jpeg", ".gif", ".ico", ".webp", ".bmp", ".svg",
    # 压缩 / 包
    ".zip", ".tar", ".gz", ".tgz", ".rar", ".7z", ".xz", ".bz2",
    # 可执行 / 库
    ".exe", ".dll", ".so", ".dylib", ".a", ".o", ".lib",
    # Android / iOS
    ".aar", ".apk", ".aab", ".xcframework", ".framework", ".ipa",
    # 数据 / 字体 / 媒体
    ".db", ".sqlite", ".ttf", ".otf", ".woff", ".woff2", ".eot",
    ".mp3", ".mp4", ".avi", ".mov", ".mkv", ".pdf",
    # 杂项二进制
    ".bin", ".dat", ".class", ".jar",
    # Go 临时
    ".syso",
}

# ── 替换规则（顺序固定：先长后短，避免重复替换）──────────────────────────────────
REPLACEMENTS = [
    ("PANDA", "PANDA"),
    ("Panda", "Panda"),
    ("panda", "panda"),
]


def is_binary(path: Path) -> bool:
    """读取文件头 8KB，检测是否含 NULL 字节（二进制文件特征）。"""
    try:
        with open(path, "rb") as f:
            return b"\x00" in f.read(8192)
    except OSError:
        return True


def apply_replacements(text: str) -> tuple[str, int]:
    """对字符串执行所有替换，返回 (新字符串, 替换总次数)。"""
    total = 0
    for old, new in REPLACEMENTS:
        count = text.count(old)
        if count:
            text = text.replace(old, new)
            total += count
    return text, total


def rename_str(name: str) -> str:
    """对文件/目录名执行替换。"""
    for old, new in REPLACEMENTS:
        name = name.replace(old, new)
    return name


def should_skip_dir(path: Path, root: Path) -> bool:
    """判断某目录是否应整体跳过。"""
    return any(part in SKIP_DIRS for part in path.relative_to(root).parts)


# ── 第一步：替换文件内容 ───────────────────────────────────────────────────────
def step_replace_contents(root: Path, dry_run: bool) -> int:
    changed = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirpath = Path(dirpath)

        # 过滤需要跳过的子目录（就地修改 dirnames 影响 os.walk 递归）
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]

        if should_skip_dir(dirpath, root):
            continue

        for fname in filenames:
            fpath = dirpath / fname

            if fpath.suffix.lower() in SKIP_EXTENSIONS:
                continue
            if is_binary(fpath):
                continue

            try:
                original = fpath.read_text(encoding="utf-8", errors="replace")
            except OSError as e:
                print(f"  [跳过] 无法读取 {fpath.relative_to(root)}: {e}")
                continue

            new_text, count = apply_replacements(original)
            if count == 0:
                continue

            rel = fpath.relative_to(root)
            print(f"  [内容] {rel}  ({count} 处替换)")
            changed += 1

            if not dry_run:
                try:
                    fpath.write_text(new_text, encoding="utf-8")
                except OSError as e:
                    print(f"  [错误] 写入失败 {rel}: {e}")

    return changed


# ── 第二步：重命名文件和目录（自底向上，避免路径失效）────────────────────────────
def step_rename_paths(root: Path, dry_run: bool) -> int:
    renames: list[tuple[Path, Path]] = []

    for dirpath, dirnames, filenames in os.walk(root, topdown=False):
        dirpath = Path(dirpath)

        if should_skip_dir(dirpath, root):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
            continue

        # 文件重命名
        for fname in filenames:
            new_fname = rename_str(fname)
            if new_fname != fname:
                renames.append((dirpath / fname, dirpath / new_fname))

        # 目录自身重命名（排除根目录）
        if dirpath != root:
            new_dname = rename_str(dirpath.name)
            if new_dname != dirpath.name:
                renames.append((dirpath, dirpath.parent / new_dname))

    for old, new in renames:
        try:
            old_rel = old.relative_to(root)
            new_rel = new.relative_to(root)
        except ValueError:
            old_rel, new_rel = old, new

        print(f"  [重命名] {old_rel}  →  {new_rel}")
        if not dry_run:
            try:
                old.rename(new)
            except OSError as e:
                print(f"  [错误] 重命名失败: {e}")

    return len(renames)


# ── 主入口 ─────────────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(
        description="将项目中所有 panda 字样替换为 panda（内容 + 文件名 + 目录名）"
    )
    parser.add_argument(
        "root",
        nargs="?",
        default=".",
        help="项目根目录（默认：当前目录）",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="仅预览变更，不实际修改任何文件",
    )
    args = parser.parse_args()

    root = Path(args.root).resolve()
    dry_run = args.dry_run

    if not root.is_dir():
        print(f"错误：目录不存在：{root}", file=sys.stderr)
        sys.exit(1)

    mode = "[预览模式] " if dry_run else ""
    print(f"{mode}目标目录：{root}")
    print(f"替换规则：panda→panda / Panda→Panda / PANDA→PANDA")
    print()

    print("=" * 60)
    print("第一步：替换文件内容")
    print("=" * 60)
    content_count = step_replace_contents(root, dry_run)
    print(f"\n共 {content_count} 个文件的内容被修改。")

    print()
    print("=" * 60)
    print("第二步：重命名文件和目录")
    print("=" * 60)
    rename_count = step_rename_paths(root, dry_run)
    print(f"\n共 {rename_count} 个路径被重命名。")

    print()
    if dry_run:
        print("预览完成。如需实际执行，去掉 --dry-run 参数重新运行。")
    else:
        print("完成！")


if __name__ == "__main__":
    main()

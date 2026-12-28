#!/usr/bin/env python3
"""Build or verify the single offline entry for a private project. Python 3.10+."""
import argparse
import csv
import hashlib
import json
import os
import re
import tempfile
from html import escape
from pathlib import Path
from urllib.parse import quote

NAME = "看这个.html"
MARK = "<!-- local-project-guide-v1 -->"
# First match wins. Files without a recognized role stay accessible via 文件入口.
SECTIONS = [
    ("修改了什么", r"修改对照表|修改汇总|建议汇总|修改了什么"),
    ("逐条对照", r"完整修改对照|逐条对照|逐条建议|逐条修改"),
    ("合规风险", r"逐集风险|合规词库|敏感词|粗口|外站复核|合规预检|官方规则|卡审"),
    ("心声与旁白", r"心声|旁白|声源"),
    ("逐集索引", r"逐集索引|全剧场次|逐场索引|场次清单"),
    ("人物与服装", r"人物|服装|造型|群演|妆造|角色"),
    ("场景资产", r"场景资产|基础场景|反打|场景光影|空间台账"),
    ("道具与状态", r"道具|消耗品|屏幕|状态变化|文件特写"),
    ("资产核对", r"逐场查漏|逐场防漏|覆盖审计|增量核对|资产交接|视觉总纲|视觉基准|伏笔|特效|音色"),
    ("剧情疑点", r"剧情疑点|剧情逻辑|待确认"),
]
EXT = {".csv", ".md", ".txt", ".json", ".xlsx", ".docx", ".pdf", ".zip", ".srt", ".vtt"}
LABELS = {"Episode":"集数", "Scene":"场次", "Heading":"场次原文", "Location":"地点",
          "Period":"时段", "IndoorOutdoor":"内外", "Characters":"出场角色"}
CHECKS = {"episodes":"逐集索引", "scene_count":"全剧场次清单", "change_count":"完整修改对照",
          "voice_candidate_count":"心声与旁白检查明细", "scene_unique_count":"场景资产提示词"}


def read_table(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = [r for r in csv.reader(handle, strict=True) if any(v.strip() for v in r)]
    if not rows or not all(rows[0]) or len(set(rows[0])) != len(rows[0]):
        raise ValueError(f"{path.name} 表头为空或重复")
    if any(len(row) != len(rows[0]) for row in rows):
        raise ValueError(f"{path.name} 列数不一致")
    return [LABELS.get(k, k) for k in rows[0]], rows[1:]


def collect(root):
    manifest = root / "project-manifest.json"
    if manifest.is_symlink():
        raise ValueError("清单须在项目交付目录内")
    meta = json.loads(manifest.read_text(encoding="utf-8-sig")) if manifest.is_file() else {}
    title = meta.get("project") or root.name
    tabs = {name: [] for name, _ in SECTIONS}
    links, counts, warnings, seen = [], {}, [], set()
    # Only direct delivery files, never crawl work folders or open paths from a script.
    def add(path, label=None):
        if path.is_symlink() or not path.is_file() or path.suffix.lower() not in EXT:
            return
        key = os.path.relpath(path, root).replace(os.sep, "/")
        if key in seen:
            return
        seen.add(key)
        links.append([label or path.name, quote(key), path.suffix[1:].upper()])

    for path in sorted(root.iterdir()):
        if path.name.startswith((".", "~")) or path.is_symlink() or not path.is_file():
            continue
        add(path)
        if path.suffix.lower() not in {".md", ".csv", ".txt"}:
            continue
        stem = path.stem
        tab = meta.get("sections", {}).get(path.name)
        if not tab:
            tab = next((name for name, pattern in SECTIONS if re.search(pattern, stem)), None)
        if not tab:
            continue
        if tab in ("总览", "文件入口"):
            raise ValueError("保留栏目名称冲突")
        item = {"title": stem, "href": quote(path.name)}
        if path.suffix.lower() == ".csv":
            cols, rows = read_table(path)
            item.update(cols=cols, rows=rows)
            counts[stem] = len(rows)
            if "逐集索引" in stem and "集数" in cols:
                ids = [r[cols.index("集数")] for r in rows]
                if len(set(ids)) != len(ids) or not all(ids):
                    warnings.append("逐集索引有重复或缺失集号")
        else:
            item["text"] = path.read_text(encoding="utf-8-sig")
        tabs.setdefault(tab, []).append(item)
    # Match only named Word documents in the delivery folder or its immediate parent.
    for field, label in (("modified", "优化稿"), ("source", "原稿")):
        filename = str(meta.get(field) or "").replace("\\", "/").split("/")[-1]
        if not filename.lower().endswith(".docx") or ":" in filename:
            continue
        candidates = [filename]
        if field == "source":
            candidates.append(filename[:-5] + "_源稿副本.docx")
        path = next((f / n for f in (root, root.parent) for n in candidates
                     if (f / n).is_file() and not (f / n).is_symlink()), None)
        expected = meta.get(field + "_sha256")
        if path is None and expected:
            path = next((p for p in root.glob("*.docx") if p.is_file() and not p.is_symlink()
                         and not p.name.startswith("~") and
                         hashlib.sha256(p.read_bytes()).hexdigest() == expected.lower()), None)
        if path:
            if expected and hashlib.sha256(path.read_bytes()).hexdigest() != expected.lower():
                warnings.append(label + "与本次清单校验值不一致")
            add(path, label + " · " + filename)
        else:
            warnings.append(label + "未随包提供")
    for filename in meta.get("required_files", []):
        if filename not in seen:
            warnings.append("缺少交付文件 " + filename)
    def count(fragment):
        return next((n for k, n in counts.items() if fragment in k), None)
    for k, frag in CHECKS.items():
        actual = count(frag)
        if k in meta and actual is not None and str(actual) != str(meta[k]):
            warnings.append(f"{frag} 实际 {actual} 条，清单标注 {meta[k]} 条")
    for key, target in meta.get("expected_rows", {}).items():
        if counts.get(key) != target:
            warnings.append(f"{key} 实际 {counts.get(key, '缺失')}，预计 {target}")
    metrics = []
    for frag, label in (("逐集索引", "集数"), ("全剧场次清单", "场次"), ("场景资产提示词", "空间记录"),
                        ("完整修改对照", "逐条对照"), ("逐条建议", "修改建议"), ("人物资产台账", "人物记录"),
                        ("场景资产台账", "场景记录"), ("道具资产", "道具记录"), ("逐集风险", "风险记录")):
        value = count(frag)
        if value is not None:
            metrics.append([label, value])
    if meta.get("lexicon"):
        metrics = metrics[:4] + [["合规词库", meta["lexicon"]]]
    for tab, entries in tabs.items():
        entries.sort(key=lambda x: (-int("逐集索引" in x["title"] or "逐集风险" in x["title"]), "rows" not in x))
    useful = {name: entries for name, entries in tabs.items() if entries}
    if not useful:
        warnings.append("尚无可展示的整合明细")
    if meta.get("mode") == "review":
        useful = {("修改建议" if k == "修改了什么" else k): v for k, v in useful.items()}
    return dict(title=title, subtitle=meta.get("subtitle") or "剧本解析 · 合规预检 · 资产交接",
                status=meta.get("status") or "已汇集现有材料，检查范围见各分区。",
                notes=meta.get("highlights", []), limits=meta.get("limitations", []),
                revision=meta.get("remote_workflow_commit", ""), source_hash=meta.get("source_sha256", ""),
                metrics=metrics[:5], links=links, tabs=useful, warnings=warnings, counts=counts)


def build(root, check=False):
    root = Path(root).resolve(strict=True)
    page = root / NAME
    data = collect(root)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    template = Path(__file__).with_name("project_guide.html").read_text(encoding="utf-8")
    html = MARK + "\n" + template.replace("@DATA@", payload, 1).replace("@TITLE@", escape(str(data["title"])), 1)
    encoded = html.encode("utf-8")
    if page.is_symlink():
        raise ValueError("不能写入符号链接")
    if check:
        if not page.exists() or page.read_bytes() != encoded:
            raise ValueError("导览缺失或已过期，请根据本批文件重建")
        if data["warnings"]:
            raise ValueError(" / ".join(data["warnings"]))
    elif not page.exists() or page.read_bytes() != encoded:
        if page.exists() and not page.read_bytes().startswith(MARK.encode()):
            raise ValueError("已有其他版本的导览，请在新交付目录生成")
        with tempfile.NamedTemporaryFile(dir=root, delete=False) as tmp:
            tmp.write(encoded)
        os.replace(tmp.name, page)
    return dict(file=NAME, tables=data["counts"], tabs=list(data["tabs"]), warnings=data["warnings"],
                sha256=hashlib.sha256(encoded).hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    print(json.dumps(build(args.directory, args.check), ensure_ascii=False))

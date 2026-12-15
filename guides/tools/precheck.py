#!/usr/bin/env python3
"""v3 阶段 1 预审：替用户先过一遍职业卡、calibration.md 和机制卡。

便宜模型只负责填答案；"可靠"由本脚本判定：
- 引文必须逐字出现在本地出处里（Wowhead 技能说明、MDT 快照、diag 输出）；
- 「证实」条目里的数字必须出现在引文里；
- 取舍类（tier、功能牌入选）一律交用户；
- 漏答、引文对不上、没分类，一律交用户。

  prepare <src> [--class-json F] [--calibration F] [--mechanics F] [--out DIR]
      生成 DIR/checklist.json、DIR/tooltips.json、DIR/sources.json（默认 DIR = <src>/precheck）
  find    <DIR> 关键词... [--limit N] [--diag boss2 trash]
      查本地出处，每个关键词每个文件最多 N 行（便宜模型用它代替 grep）
  verify  <DIR> [--answers F] [--md F]
      核对 DIR/answers.json，写 DIR/precheck.md（给用户看的问题清单）
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from check_claims import CLASS_JSON  # noqa: E402

STATUSES = ("证实", "冲突", "交用户")
KINDS = ("事实", "取舍")


def rel(p):
    return os.path.relpath(os.path.abspath(p), ROOT)


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def dump_json(obj, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")


# ---------------------------------------------------------------- prepare

def guess_paths(src):
    parts = os.path.normpath(src).split(os.sep)
    spec = parts[-1]
    dungeon = parts[-3] if len(parts) >= 3 else ""
    slug = CLASS_JSON.get(spec, spec)
    return {
        "class_json": os.path.join(ROOT, "guides/tools/classes", f"{slug}.json"),
        "calibration": os.path.join(src, "calibration.md"),
        "mechanics": next((p for p in (
            os.path.join(ROOT, "guides/tools/mechanics", f"{dungeon}.draft.md"),
            os.path.join(ROOT, "guides/tools/mechanics", f"{dungeon}.md")) if os.path.exists(p)), None),
        "mdt": os.path.join(ROOT, "guides/tools/mechanics", f"{dungeon}.mdt.lua"),
        "wowhead": os.path.join(ROOT, "guides/v3", dungeon, "evidence/wowhead.json"),
        "diag": os.path.join(src, "diag"),
    }


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def card_items(card):
    items = []
    for i, d in enumerate(card.get("defensives", []), 1):
        name, cast = d.get("name"), d.get("cast")
        base, ids = f"「{name}」", [cast] + as_list(d.get("buff"))
        buffs = [b for b in as_list(d.get("buff")) if b != cast]
        if buffs:
            items.append(dict(id=f"D{i}.buff", kind="事实", spells=ids, numbers=[cast] + buffs,
                              claim=f"{base}施法 ID {cast}，生效的 Buff ID 是 {'、'.join(map(str, buffs))}"))
        if d.get("cd"):
            items.append(dict(id=f"D{i}.cd", kind="事实", spells=ids, numbers=[d["cd"]],
                              claim=f"{base}实际冷却 {d['cd']} 秒"))
        if d.get("dur"):
            items.append(dict(id=f"D{i}.dur", kind="事实", spells=ids, numbers=[d["dur"]],
                              claim=f"{base}持续 {d['dur']} 秒"))
        if "cleanse_immune" in d:
            yes = "能" if d["cleanse_immune"] else "不能"
            items.append(dict(id=f"D{i}.cleanse", kind="事实", spells=ids, numbers=[],
                              claim=f"{base}{yes}清除或免疫身上的负面效果"))
        if d.get("blocked_by_debuff"):
            items.append(dict(id=f"D{i}.blocked", kind="事实", spells=ids, numbers=[],
                              claim=f"{base}会被 Debuff {d['blocked_by_debuff']} 锁住不能用"))
        items.append(dict(id=f"D{i}.tier", kind="取舍", spells=ids, numbers=[],
                          claim=f"{base}归为 tier={d.get('tier')}（normal=常规减伤，进就绪分母；major=大牌；cover=只算承伤覆盖）"))
    for i, u in enumerate(card.get("utilities", []), 1):
        name, cast = u.get("name"), u.get("cast")
        base, ids = f"「{name}」", [cast] + as_list(u.get("buff"))
        if u.get("cd"):
            items.append(dict(id=f"U{i}.cd", kind="事实", spells=ids, numbers=[u["cd"]],
                              claim=f"{base}冷却 {u['cd']} 秒"))
        if u.get("cleanse_immune"):
            items.append(dict(id=f"U{i}.cleanse", kind="事实", spells=ids, numbers=[],
                              claim=f"{base}能清除或免疫负面效果（解控/解减速/驱散等）"))
        items.append(dict(id=f"U{i}.pick", kind="取舍", spells=ids, numbers=[],
                          claim=f"{base}列为攻略关注的功能牌"))
    return items


BULLET = re.compile(r"^\s*(?:[-*]|\d+\.)\s+(.+)$")
SKIP_SECTIONS = ("确认记录", "变更记录")


def prose_items(path, prefix):
    items, section, n = [], "", 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("#"):
                section = line.lstrip("#").strip()
                continue
            if any(s in section for s in SKIP_SECTIONS) or line.startswith(">"):
                continue
            m = BULLET.match(line)
            row = line.startswith("|") and not re.match(r"^\|[\s\-|:]+\|$", line) and "---" not in line
            if row and line.split("|")[1].strip() in ("技能", ""):
                row = False
            if not (m or row):
                continue
            text = (m.group(1) if m else line).strip()
            if len(visible(text)) < 6:
                continue
            n += 1
            items.append(dict(id=f"{prefix}{n}", kind="待分类", section=section, claim=text,
                              spells=[int(x) for x in re.findall(r"`(\d{3,7})`", text)],
                              numbers=prose_numbers(text)))
    return items


def visible(text):
    return re.sub(r"[*`\s]", "", text)


def prose_numbers(text):
    text = re.sub(r"`[^`]*`", " ", text)
    text = re.sub(r"\(https?://[^)]*\)", " ", text)
    text = re.sub(r"r\d+@[\d:.]+", " ", text)
    out = []
    for tok in re.findall(r"(?<![A-Za-z\d.])\d+(?:\.\d+)?", text):
        if float(tok) >= 10000:
            continue
        tok = norm_num(tok)
        if tok not in out:
            out.append(tok)
    return out


def norm_num(tok):
    f = float(tok)
    return str(int(f)) if f == int(f) else str(f)


def cmd_prepare(args):
    src = os.path.abspath(args.src)
    paths = guess_paths(src)
    for k in ("class_json", "calibration", "mechanics"):
        if getattr(args, k):
            paths[k] = os.path.abspath(getattr(args, k))
    if args.no_mechanics:
        paths["mechanics"] = None
    out = os.path.abspath(args.out or os.path.join(src, "precheck"))
    os.makedirs(out, exist_ok=True)

    card = load_json(paths["class_json"])
    items = card_items(card)
    if os.path.exists(paths["calibration"]):
        items += prose_items(paths["calibration"], "K")
    if paths["mechanics"]:
        items += prose_items(paths["mechanics"], "M")

    ids = set()
    for it in items:
        ids.update(int(s) for s in it.get("spells", []) if s)
    from wclr import wowhead
    have = load_json(paths["wowhead"]) if os.path.exists(paths["wowhead"]) else {}
    tips = {str(k): v for k, v in wowhead.spells(i for i in ids if str(i) not in have).items()}
    keep = ("name", "description", "aura", "dispel", "cooldown_ms", "duration_ms", "charges")
    tips = {k: {f: v.get(f) for f in keep} for k, v in tips.items()}
    dump_json(tips, os.path.join(out, "tooltips.json"))

    sources = {k: rel(v) for k, v in paths.items() if v and k in ("mdt", "wowhead", "diag")}
    sources["tooltips"] = rel(os.path.join(out, "tooltips.json"))
    sources["inputs"] = {k: rel(paths[k]) for k in ("class_json", "calibration", "mechanics") if paths[k]}
    dump_json(sources, os.path.join(out, "sources.json"))
    dump_json({"items": items}, os.path.join(out, "checklist.json"))
    kinds = {k: sum(1 for i in items if i["kind"] == k) for k in ("事实", "取舍", "待分类")}
    print(f"PASS 清单 {len(items)} 条（事实 {kinds['事实']}、取舍 {kinds['取舍']}、待分类 {kinds['待分类']}），"
          f"技能说明 {len(tips)} 条新抓 + {len(have)} 条副本既有 → {rel(out)}/")


# ---------------------------------------------------------------- verify

def norm(text):
    text = unicodedata.normalize("NFKC", text or "")
    return re.sub(r"[\s*`|「」『』\"“”']", "", text)


class Sources:
    def __init__(self, d):
        man = load_json(os.path.join(d, "sources.json"))
        self.tips = {}
        for key in ("wowhead", "tooltips"):
            p = os.path.join(ROOT, man.get(key, ""))
            if man.get(key) and os.path.exists(p):
                self.tips.update({str(k): v for k, v in load_json(p).items()})
        self.mdt = []
        if man.get("mdt") and os.path.exists(os.path.join(ROOT, man["mdt"])):
            with open(os.path.join(ROOT, man["mdt"]), encoding="utf-8") as f:
                self.mdt = f.read().splitlines()
        self.diag = os.path.join(ROOT, man.get("diag", ""))
        self._cache = {}

    def mdt_block(self, n):
        """MDT 第 n 行起的一个块（到配对的 } 为止，最多 12 行），前面再带 2 行上下文。"""
        out, depth = list(self.mdt[max(0, n - 3):n - 1]), 0
        for line in self.mdt[n - 1:n + 11]:
            out.append(line)
            depth += line.count("{") - line.count("}")
            if depth <= 0:
                break
        return out

    def text(self, source):
        """出处 → 文本；不认识的出处返回 None。"""
        source = (source or "").strip()
        if source in self._cache:
            return self._cache[source]
        kind, _, arg = source.partition(":")
        txt = None
        if kind == "tooltip" and arg.strip() in self.tips:
            t = self.tips[arg.strip()]
            txt = " ".join(str(t.get(k) or "") for k in ("name", "description", "desc", "aura", "dispel"))
        elif kind == "mdt" and self.mdt:
            if arg.strip().isdigit():
                txt = "\n".join(self.mdt_block(int(arg)))
            elif not arg.strip():
                txt = "\n".join(self.mdt)
        elif kind == "diag" and arg and "/" not in arg and ".." not in arg:
            arg = re.sub(r":\d+$", "", arg.strip())  # find 输出带行号，核对时按整份文件
            p = os.path.join(self.diag, arg)
            if os.path.isfile(p):
                with open(p, encoding="utf-8") as f:
                    txt = f.read()
        self._cache[source] = txt
        return txt


def check_evidence(srcs, evidence):
    good, bad = [], []
    for e in evidence or []:
        if not isinstance(e, dict):
            bad.append(("?", "格式不对"))
            continue
        s, q = e.get("source", ""), e.get("quote", "")
        txt = srcs.text(s)
        if txt is None:
            bad.append((s, "出处不认识（只认 tooltip:<ID>、mdt[:行号]、diag:<文件名>）"))
        elif len(norm(q)) < 4:
            bad.append((s, "引文太短"))
        elif norm(q) not in norm(txt):
            bad.append((s, f"引文不在出处里：{q[:60]}"))
        else:
            good.append((s, q))
    return good, bad


def numbers_in(quotes):
    out = set()
    for q in quotes:
        q = unicodedata.normalize("NFKC", q)
        out.update(norm_num(t) for t in re.findall(r"\d+(?:\.\d+)?", q))
    return out


def judge(item, ans, srcs):
    """返回 (最终状态, 原因, 有效引文)。"""
    if ans is None:
        return "交用户", "预审漏答", []
    kind = item["kind"]
    if kind == "待分类":
        kind = ans.get("kind")
        if kind not in KINDS:
            return "交用户", f"没有分成事实或取舍（答的是 {kind!r}）", []
    status, note = ans.get("status"), (ans.get("note") or "").strip()
    good, bad = check_evidence(srcs, ans.get("evidence"))
    if kind == "取舍":
        return "交用户", "取舍：" + (note or "由你决定"), good
    if status == "交用户":
        return "交用户", note or "预审没写原因", good
    if status == "冲突":
        if not good:
            return "交用户", "标了冲突但引文对不上：" + "；".join(b[1] for b in bad) + (f"（{note}）" if note else ""), good
        return "冲突", note, good
    if status == "证实":
        if bad:
            return "交用户", "引文对不上：" + "；".join(f"{s} {r}" for s, r in bad), good
        if not good:
            return "交用户", "标了证实但没给引文", good
        want = [norm_num(str(n)) for n in item.get("numbers", [])]
        missing = [n for n in want if n not in numbers_in(q for _, q in good)]
        if missing:
            return "交用户", f"数字没在引文里出现：{'、'.join(missing)}" + (f"（{note}）" if note else ""), good
        return "证实", note, good
    return "交用户", f"状态不认识：{status!r}", good


def cmd_verify(args):
    d = os.path.abspath(args.dir)
    items = load_json(os.path.join(d, "checklist.json"))["items"]
    ans_path = os.path.abspath(args.answers or os.path.join(d, "answers.json"))
    try:
        raw = load_json(ans_path)
    except (OSError, ValueError) as e:
        print(f"FAIL 读不了答案 {rel(ans_path)}：{e}")
        return 2
    answers = {a.get("id"): a for a in (raw.get("items") if isinstance(raw, dict) else raw) or [] if isinstance(a, dict)}
    srcs = Sources(d)
    rows = []
    for it in items:
        st, why, good = judge(it, answers.get(it["id"]), srcs)
        rows.append((it, st, why, good))
    extra = sorted(set(answers) - {i["id"] for i in items})

    cnt = {s: sum(1 for r in rows if r[1] == s) for s in STATUSES}
    picks = sum(1 for r in rows if r[1] == "交用户" and r[2].startswith("取舍"))
    lines = [f"# 预审结果（{len(rows)} 条）", "",
             f"自动通过 {cnt['证实']} · **冲突 {cnt['冲突']}** · **交给你 {cnt['交用户']}**（其中取舍 {picks}）", "",
             f"> 答案：`{rel(ans_path)}`。「通过」= 引文逐字出现在本地出处、数字也在引文里，由 `precheck.py verify` 判定。", ""]

    def fmt(it, why, good):
        ev = "；".join(f"`{s}`「{q[:80]}」" for s, q in good[:2])
        sec = f"［{it['section']}］" if it.get("section") else ""
        s = f"- **{it['id']}** {sec}{it['claim'][:220]}"
        if why:
            s += f"\n  - 原因：{why}"
        if ev:
            s += f"\n  - 证据：{ev}"
        return s

    lines += [f"## 冲突（{cnt['冲突']}）", ""] + [fmt(it, w, g) for it, s, w, g in rows if s == "冲突"] + [""]
    lines += [f"## 交给你：取舍（{picks}）", ""]
    lines += [fmt(it, w, g) for it, s, w, g in rows if s == "交用户" and w.startswith("取舍")] + [""]
    lines += [f"## 交给你：查不到出处或核对失败（{cnt['交用户'] - picks}）", ""]
    lines += [fmt(it, w, g) for it, s, w, g in rows if s == "交用户" and not w.startswith("取舍")] + [""]
    lines += [f"## 已自动通过（{cnt['证实']}，不用看）", ""]
    lines += [f"- {it['id']} {it['claim'][:100]}" for it, s, w, g in rows if s == "证实"]
    if extra:
        lines += ["", f"> 答案里有清单外的编号，已忽略：{'、'.join(map(str, extra))}"]
    md = os.path.abspath(args.md or os.path.join(d, "precheck.md"))
    with open(md, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"PASS 通过 {cnt['证实']} / 冲突 {cnt['冲突']} / 交用户 {cnt['交用户']}（取舍 {picks}）→ {rel(md)}")
    downgraded = [r for r in rows if answers.get(r[0]["id"], {}).get("status") == "证实" and r[1] != "证实"]
    for it, st, why, _ in downgraded:
        print(f"WARN {it['id']} 答证实，被改判{st}：{why[:120]}")
    return 0


def cmd_find(args):
    """按关键词查本地出处，每个关键词每类出处最多回 N 行，行首就是可直接填进 evidence 的 source。"""
    srcs = Sources(os.path.abspath(args.dir))
    diag_files = sorted(f for f in os.listdir(srcs.diag) if f.endswith(".txt")) if os.path.isdir(srcs.diag) else []
    for term in args.terms:
        print(f"## {term}")
        hits = [k for k, v in srcs.tips.items() if term == k or term in str(v.get("name") or "")]
        for k in hits[:args.limit]:
            print(f"tooltip:{k} | {' '.join(srcs.text('tooltip:' + k).split())[:args.width]}")
        n = 0
        for i, line in enumerate(srcs.mdt, 1):
            if term in line and n < args.limit:
                block = " ".join(x.strip() for x in srcs.mdt_block(i)[2:] if x.strip())
                print(f"mdt:{i} | {block[:args.width]}")
                n += 1
        for f in diag_files:
            if args.diag and not any(f.startswith(x) for x in args.diag):
                continue
            if not args.diag and f.startswith("inspect-") and not args.inspect:
                continue
            n = 0
            for i, line in enumerate(srcs.text("diag:" + f).splitlines(), 1):
                if term in line:
                    if n < args.limit:
                        print(f"diag:{f}:{i} | {line.strip()[:args.width]}")
                    n += 1
            if n > args.limit:
                print(f"diag:{f} | ……另有 {n - args.limit} 行，加 --limit 或换更具体的关键词")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare", help="生成清单和本地出处")
    p.add_argument("src", help="guides/v3/<dungeon>/drafts/<spec>")
    p.add_argument("--class-json")
    p.add_argument("--calibration")
    p.add_argument("--mechanics", help="默认 mechanics/<dungeon>.draft.md，没有就用 <dungeon>.md")
    p.add_argument("--no-mechanics", action="store_true", help="机制卡已确认、本次不预审")
    p.add_argument("--out")
    p.set_defaults(fn=cmd_prepare)
    p = sub.add_parser("verify", help="核对答案、写 precheck.md")
    p.add_argument("dir")
    p.add_argument("--answers")
    p.add_argument("--md")
    p.set_defaults(fn=cmd_verify)
    p = sub.add_parser("find", help="按关键词查本地出处（输出截短，source 可直接填进 evidence）")
    p.add_argument("dir")
    p.add_argument("terms", nargs="+", help="技能名、技能 ID 或其他关键词，可一次给多个")
    p.add_argument("--limit", type=int, default=4, help="每个关键词每个文件最多几行（默认 4）")
    p.add_argument("--width", type=int, default=220, help="每行最多几个字符（默认 220）")
    p.add_argument("--diag", nargs="*", help="只查这些 diag 文件前缀，如 boss2 trash inspect-trash-1308148")
    p.add_argument("--inspect", action="store_true", help="也查 inspect-* 明细（默认只查 boss/trash/spells 汇总）")
    p.set_defaults(fn=cmd_find)
    args = ap.parse_args(argv)
    return args.fn(args) or 0


if __name__ == "__main__":
    sys.exit(main())

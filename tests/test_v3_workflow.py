"""v3 流程优化与硬校验的离线测试：不访问网络，覆盖 --only、截断拒绝、inspect 摘要、build 校验、wowhead 兼容与天赋投影/摘要。"""
import contextlib
import copy
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import support  # noqa: F401
import check_claims as cc

ROOT = Path(__file__).resolve().parents[1]
SETH = ROOT / "guides" / "v3" / "sethraliss"


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


URL = "https://www.warcraftlogs.com/reports/AbCdEf1234567890#fight=1&view=events&start=1000&end=7000"
LINK = f"[r01@0:01.0]({URL})"
HEAD = "| 样本@时间 | 玩家 | 技能键 | 状态 | 队中/deb | 伤害 | 起手→剩血 | 减伤/其他覆盖 | 就绪牌(*大牌) | ±2s叠伤 | 窗内抬血 |"


class CheckClaimsV3Tests(unittest.TestCase):
    def test_check_only_single_section(self):
        with tempfile.TemporaryDirectory() as td:
            src = Path(td)
            (src / "runs.json").write_text(json.dumps({
                "dungeon": "测试副本", "class": "测试专精",
                "runs": [{"tag": "r01", "code": "AbCdEf1234567890", "fid": 1, "level": 20}],
            }), encoding="utf-8")
            diag = src / "diag"
            diag.mkdir()
            rows = "\n".join([
                f"| {LINK} | 玩家 | 技能 | hit | 5/5 | 100K | 100%→78% | 纯裸吃 | 盾墙 | 无 | — |",
                f"| {LINK} | 玩家 | 技能 | hit | 5/5 | 100K | 100%→85% | 纯裸吃 | 盾墙 | 无 | — |",
            ])
            (diag / "inspect-boss1.txt").write_text(
                f"$ python3 guides/tools/diag.py inspect --boss 1 --ability 111 --only-hit\n"
                f"# 双向反查明细（Boss 1）：111（共 2 条，按最低剩血升序）\n{HEAD}\n|---|\n{rows}\n",
                encoding="utf-8",
            )
            tags = ["不交", "必交", "交互", "避坑"]
            rules = [f"{i}. **【{t}】条件**：纯裸吃 2 次中 1 次跌破 80%，最低 78%（{LINK}）。" for i, t in enumerate(tags, 1)]
            ev = [f"- *实测背书 {i}*：样本 {LINK}。" for i in (1, 2)]
            (src / "boss1.md").write_text(
                "\n\n".join(["## boss1", "> **一句话流程**：开怪→收尾。", "\n".join(rules), "\n".join(ev)]) + "\n",
                encoding="utf-8",
            )
            claims = {"boss1": [
                {"rule": 1, "type": "不交", "source": "inspect-boss1.txt", "ability": ["111"],
                 "where": {"cover": "纯裸吃", "status": "hit"}, "m": 2, "min_hp": 78},
                {"rule": 2, "type": "必交", "source": "inspect-boss1.txt", "ability": ["111"],
                 "where": {"cover": "纯裸吃", "status": "hit", "remaining_lt": 80}, "n": 1, "m": 2, "min_hp": 78},
                {"rule": 3, "type": "交互", "source": "inspect-boss1.txt", "ability": ["111"]},
                {"rule": 4, "type": "避坑", "source": "inspect-boss1.txt", "ability": ["111"]},
            ]}
            (src / "claims.json").write_text(json.dumps(claims, ensure_ascii=False), encoding="utf-8")

            # 单节模式：只查 boss1，不报 boss2-4/trash 缺失
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = cc.main(["check", str(src), "--only", "boss1", "--quiet"])
            self.assertEqual(code, 0, buf.getvalue())

            # 全量模式：缺 boss2-4/trash 必须 FAIL
            buf2 = io.StringIO()
            with contextlib.redirect_stdout(buf2):
                code2 = cc.main(["check", str(src), "--quiet"])
            self.assertEqual(code2, 1)
            self.assertIn("boss2.md: 缺失", buf2.getvalue())

    def test_truncated_inspect_rejects_quantitative_claim(self):
        with tempfile.TemporaryDirectory() as td:
            src = Path(td)
            (src / "runs.json").write_text(json.dumps({
                "dungeon": "测试副本", "class": "测试专精",
                "runs": [{"tag": "r01", "code": "AbCdEf1234567890", "fid": 1, "level": 20}],
            }), encoding="utf-8")
            diag = src / "diag"
            diag.mkdir()
            # 表头声明共 10 条，但明细只显示 2 条（模拟 --limit 截断）
            rows = "\n".join([
                f"| {LINK} | 玩家 | 技能 | hit | 5/5 | 100K | 100%→78% | 纯裸吃 | 盾墙 | 无 | — |",
                f"| {LINK} | 玩家 | 技能 | hit | 5/5 | 100K | 100%→85% | 纯裸吃 | 盾墙 | 无 | — |",
            ])
            (diag / "inspect-boss1.txt").write_text(
                f"$ python3 guides/tools/diag.py inspect --boss 1 --ability 111 --only-hit --limit 2\n"
                f"# 双向反查明细（Boss 1）：111（共 10 条，按最低剩血升序）\n{HEAD}\n|---|\n{rows}\n",
                encoding="utf-8",
            )
            tags = ["不交", "必交", "交互", "避坑"]
            rules = [f"{i}. **【{t}】条件**：纯裸吃 10 次，最低 78%（{LINK}）。" for i, t in enumerate(tags, 1)]
            ev = [f"- *实测背书 {i}*：样本 {LINK}。" for i in (1, 2)]
            (src / "boss1.md").write_text(
                "\n\n".join(["## boss1", "> **一句话流程**：开怪→收尾。", "\n".join(rules), "\n".join(ev)]) + "\n",
                encoding="utf-8",
            )
            claims = {"boss1": [
                {"rule": 1, "type": "不交", "source": "inspect-boss1.txt", "ability": ["111"],
                 "where": {"cover": "纯裸吃", "status": "hit"}, "m": 10, "min_hp": 78},
                {"rule": 2, "type": "必交", "source": "inspect-boss1.txt", "ability": ["111"],
                 "where": {"cover": "纯裸吃", "status": "hit"}, "m": 10, "min_hp": 78},
                {"rule": 3, "type": "交互", "source": "inspect-boss1.txt", "ability": ["111"]},
                {"rule": 4, "type": "避坑", "source": "inspect-boss1.txt", "ability": ["111"]},
            ]}
            (src / "claims.json").write_text(json.dumps(claims, ensure_ascii=False), encoding="utf-8")

            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = cc.main(["check", str(src), "--only", "boss1", "--quiet"])
            self.assertEqual(code, 1)
            self.assertIn("明细表被 --limit 截断", buf.getvalue())

    def test_summarize_inspect_strips_detail_table(self):
        detail_rows = "\n".join(f"| {LINK} | p | s | hit | 5/5 | 100K | 100%→50% | 纯裸吃 | 全CD | 无 | — |" for _ in range(100))
        sample = (
            "$ python3 guides/tools/diag.py inspect --boss 1 --ability 111\n"
            "# 双向反查明细（Boss 1）：111（共 100 条，按最低剩血升序）\n"
            "- **全量统计**：命中 100 / 免疫 0 / 未中 0\n"
            "\n## 逐条明细\n"
            f"{HEAD}\n|---|\n{detail_rows}\n"
        )
        summary = cc.summarize_inspect(sample)
        self.assertIn("全量统计", summary)
        self.assertIn("已省略 100 行明细表", summary)
        self.assertLess(len(summary), len(sample) * 0.15)


class BuildV3Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.build = _load_module("v3_build", ROOT / "guides" / "v3" / "build.py")

    def test_sethraliss_baseline_passes(self):
        d = json.loads((SETH / "dungeon.json").read_text(encoding="utf-8"))
        specs = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((SETH / "specs").glob("*.json"))]
        wh = json.loads((SETH / "evidence" / "wowhead.json").read_text(encoding="utf-8"))
        ck = self.build.Checker(SETH, wowhead=wh)
        self.build.check(d, specs, ck)
        self.assertEqual(ck.errors, [], "\n".join(ck.errors))

    def test_build_rejects_invalid_spec_kind_limits_and_urls(self):
        d = json.loads((SETH / "dungeon.json").read_text(encoding="utf-8"))
        ret = json.loads((SETH / "specs" / "ret.json").read_text(encoding="utf-8"))
        wh = json.loads((SETH / "evidence" / "wowhead.json").read_text(encoding="utf-8"))

        bad = copy.deepcopy(ret)
        bad["spec"] = "unknown_spec"
        bad["kit"] = bad["kit"] + [bad["kit"][0]]  # 6 > 5
        b1 = bad["bosses"]["b1"]
        b1["plan"] = b1["plan"] + [b1["plan"][0]] * (4 - len(b1["plan"]))  # 4 > 3
        first_aid = next(iter(b1["do"]))
        b1["do"][first_aid][0]["kind"] = "bogus"
        b1["donts"] = b1["donts"] + [b1["donts"][0]] * (3 - len(b1["donts"]))  # 3 > 2
        b1["evidence"].append({"text": "假链接", "label": "r99@0:01.0", "url": "https://example.com/fake"})

        ck = self.build.Checker(SETH, wowhead=wh)
        self.build.check(d, [bad], ck)
        joined = "\n".join(ck.errors)
        self.assertIn("未知专精 id", joined)
        self.assertIn("kit 超出上限", joined)
        self.assertIn("plan 超出上限", joined)
        self.assertIn("非法 kind", joined)
        self.assertIn("donts 超出上限", joined)
        self.assertIn("非法 WCL 链接", joined)

        # 未出现在 frozen guide.md 中的篡改 WCL 链接也必须被拦下
        tampered = copy.deepcopy(ret)
        tampered["bosses"]["b1"]["evidence"][0]["url"] = "https://www.warcraftlogs.com/reports/Tampered123#fight=1&start=0&end=1"
        ck2 = self.build.Checker(SETH, wowhead=wh)
        self.build.check(d, [tampered], ck2)
        self.assertTrue(any("未逐字出现在 evidence/ret-guide.md" in e for e in ck2.errors), ck2.errors)

        # 省略 do.kind（默认 "do"）应保持兼容通过
        omitted = copy.deepcopy(ret)
        omitted["bosses"]["b1"]["do"][first_aid][0].pop("kind", None)
        ck3 = self.build.Checker(SETH, wowhead=wh)
        self.build.check(d, [omitted], ck3)
        self.assertEqual(ck3.errors, [], ck3.errors)

    def test_wowhead_description_compat(self):
        old_wh = dict(self.build.WOWHEAD)
        try:
            self.build.WOWHEAD.clear()
            self.build.WOWHEAD["999999"] = {
                "name": "测试技能",
                "description": "造成 500 点自然伤害，并施加流血效果。",
                "aura": "",
                "dispel": "魔法",
            }
            self.assertEqual(self.build.schools(999999), ["自然"])
            self.assertEqual(self.build.debuffs(999999), ["流血", "魔法"])
        finally:
            self.build.WOWHEAD.clear()
            self.build.WOWHEAD.update(old_wh)


class TalentsProjectionTests(unittest.TestCase):
    def test_compact_projection_preserves_encoded_string_and_builds_summary(self):
        tal_mod = _load_module("v3_talents", ROOT / "guides" / "v3" / "tools" / "talents.py")
        expected = {
            "bm": ("all_unique", 1, 15),
            "ret": ("plurality", 4, 14),
            "rogue": ("majority", 9, 15),
        }
        for spec, (exp_cons, exp_cnt, exp_avail) in expected.items():
            raw_path = SETH / "evidence" / f"talents-{spec}.json"
            orig_tstr = json.loads((SETH / "evidence" / f"tstring-{spec}.json").read_text(encoding="utf-8"))
            raw = json.loads(raw_path.read_text(encoding="utf-8"))
            slim = {k: tal_mod.compact_player(v) for k, v in raw.items()}
            slim_bytes = len(json.dumps(slim, ensure_ascii=False).encode("utf-8"))
            raw_bytes = raw_path.stat().st_size
            self.assertLess(slim_bytes, raw_bytes * 0.4, f"{spec}: {slim_bytes} vs {raw_bytes}")

            with tempfile.TemporaryDirectory() as td:
                in_p = Path(td) / f"talents-{spec}.json"
                out_p = Path(td) / f"tstring-{spec}.json"
                in_p.write_text(json.dumps(slim, ensure_ascii=False), encoding="utf-8")
                proc = subprocess.run(
                    [sys.executable, str(ROOT / "guides/tools/enc.py"), "--in", str(in_p), "--out", str(out_p), "--no-zh"],
                    capture_output=True, text=True, check=True,
                )
                got = json.loads(out_p.read_text(encoding="utf-8"))
                self.assertEqual(got["string"], orig_tstr["string"], f"{spec} string mismatch: {proc.stdout}")
                s = got["summary"]
                self.assertEqual(s["consensus"], exp_cons)
                self.assertEqual(s["top_build_count"], exp_cnt)
                self.assertEqual(s["available_runs"], exp_avail)


if __name__ == "__main__":
    unittest.main()

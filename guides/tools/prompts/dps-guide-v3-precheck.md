# v3 预审提示词（阶段 1 第 7 步，便宜模型，全新上下文）

参数：`<DIR>`，默认 `guides/v3/<dungeon>/drafts/<spec>/precheck`（协调者已经跑过 `python3 guides/tools/precheck.py prepare`）。

你的任务：对 `<DIR>/checklist.json` 里的**每一条**给出结论，写进 `<DIR>/answers.json`，再跑脚本核对。你不做最终决定。结论是否可靠由脚本判定，拿不准的条目交给用户。

## 出处只认这三种

| 写法 | 内容 | 在哪 |
|---|---|---|
| `tooltip:<技能ID>` | Wowhead 当前版本的技能说明 | `<DIR>/tooltips.json`，以及 `<DIR>/sources.json` 里 `wowhead` 指向的文件 |
| `mdt` 或 `mdt:<行号>` | MDT 快照（能否打断、驱散、吃控） | `sources.json` 的 `mdt` |
| `diag:<文件名>` | 日志诊断输出（实测次数、冷却、伤害、链接） | `sources.json` 的 `diag` 目录，如 `diag:boss2.txt` |

**不能当出处**：联网查到的任何内容、Wowhead 攻略和评论、你自己的游戏知识、其他专精的稿子。被审的文件本身（职业卡、calibration.md、机制卡）也不能拿来证明自己。

## 每一条怎么判

- **kind**：已经给了「事实」或「取舍」的，不要改。「待分类」的由你来定：
  - 能拿出处原文逐字核对的 → `事实`；
  - "该不该写、算哪一类、优先级、建议怎么打、算不算威胁" → `取舍`；
  - 拿不准 → `取舍`。
- **status**：
  - `证实`：条目里**每一个说法**都在出处里找到了原文。`quote` 从出处**逐字复制**一段连续文字，不改字、不拼接。条目里的**每个数字**（ID 除外）都要出现在某条引文里。一条不够就给多条 evidence。
  - `冲突`：出处原文和条目的说法相反，或者数字不一样。evidence 给出处那一方的原文，`note` 写清"条目说 X，出处说 Y"。
  - `交用户`：找不到出处、只能核对一部分、或者需要游戏知识才能判断。`note` 用一句话写原因。
- 冷却和持续时间以 `diag` 里的实测值为准。Wowhead 写的是基础值，天赋可能改写。两者不一致时，以实测对得上为证实；实测和条目对不上就是冲突。
- **宁可交用户，也不要硬凑证实。**脚本会逐字核对引文和数字，凑出来的会被改判；而凑出来却碰巧通过的错误，会直接进攻略。

## 格式

```json
{"items": [
  {"id": "D1.cd", "status": "冲突", "evidence": [{"source": "diag:boss1.txt", "quote": "逐字原文"}], "note": "条目说 60 秒，实测最小 90.0s"},
  {"id": "K7", "kind": "事实", "status": "证实", "evidence": [{"source": "tooltip:370", "quote": "逐字原文"}]},
  {"id": "M12", "kind": "取舍", "status": "交用户", "note": "走位建议，出处里没有"}
]}
```

## 做法（省 token）

1. 一次读完 `checklist.json`、`sources.json`、`tooltips.json`（都不大）。`diag/` 和 `mdt` **不要整份读，也不要直接 grep**（输出太长会被截断）。用脚本查，一次可以给多个关键词：
   `python3 guides/tools/precheck.py find <DIR> 星界转移 土元素 1308148`
   - 每行开头就是能直接填进 evidence 的 `source`（如 `diag:boss1.txt`、`mdt:512`、`tooltip:108271`），`|` 后面是可以逐字复制的原文。
   - 默认只查 boss/trash/spells 汇总和 MDT。要看 inspect 明细，加 `--inspect` 或 `--diag inspect-trash-1308148`。结果太多就换更具体的关键词，或者用 `--diag boss2` 限定文件。
   - 把要查的关键词攒起来，分几批查完，不要一条一个关键词地查。
2. 答案一次写完，写进 `answers.json`。
3. 跑 `python3 guides/tools/precheck.py verify <DIR>`。如果因为复制引文时抄错（漏字、改了标点）被改判，只修这些引文，最多修一轮。**不要为了通过去改 status 或 kind。**
4. 最终回复只写两样：verify 输出的统计行，以及你最没把握的条目（不超过 5 条，每条一行）。不要贴 answers.json。

不要修改 `<DIR>` 以外的任何文件。

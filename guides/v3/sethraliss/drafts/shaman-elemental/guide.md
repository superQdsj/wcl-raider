# 塞塔里斯神庙（元素萨 · +24 限时 15 场实战口诀）

> 基于 15 场 +24 限时顶分元素萨（萨满祭司-元素）WCL 日志（`runs.json`）逐事件诊断与交叉证伪整理，按条件触发而非固定轮次给牌；全本共含 **老 1 ~ 老 4 + 全本小怪** 五块实战口诀。样本仅含限时成功局，「不交也稳」的结论不代表失败局。

---

## 老 1：阿斯匹克斯 & 阿德里斯（塞塔里斯神庙 · 元素萨）

> **一句话流程**：15 场 +24 中位 4:05，15/15 场合波拉入周边小怪开打，随「风暴祝福」转火先杀阿德里斯、留约 40s 给狂乱阿斯匹克斯收尾；**15 场 0 死 13 次残血，真危点全是「阵风」或合波小怪压血后叠吃「电闪雷鸣」分摊或「锯齿冲锋」流血**。

1. **【必交】挂着「阵风」或小怪压血时吃「电闪雷鸣」分摊 → 交「星界转移」（CD 时交「土元素」）**：`电闪雷鸣(1288092)` 纯裸吃 35 次有 6 次残血（<20%），最危直接掉到 0%（[r15@2:42.3](https://www.warcraftlogs.com/reports/7N92JyPbGhRMrKCQ#fight=1&view=events&start=14935502&end=14941502)，蜿蜒打击+阵风+箭雨叠分摊，星界转移与土元素双就绪未交）；其余 5 次残血（10%–18%）全部是「阵风 + 电闪雷鸣」连招（如 [r09@1:51.2](https://www.warcraftlogs.com/reports/rYp2DhjnJdKQmfq8#fight=17&view=events&start=3036062&end=3042062) 74%→10%）。交「星界转移」11 次最低剩 45%（中位 66%），交「土元素」8 次最低剩 29%（中位 62%）。
2. **【必交】合波期吃倒刺三叶虫「锯齿冲锋」叠加伤害 → 交「星界转移」（矮人可用种族技「石像形态」自驱流血）**：`锯齿冲锋(1291399)` 为 6s 物理流血，纯裸吃 9 次有 2 次残血（最低 10%，[r10@3:26.5](https://www.warcraftlogs.com/reports/4PZxpvB9dMcD8Jgw#fight=1&view=events&start=11079198&end=11085198) 狂风之力后叠吃；另有 [r11@2:02.6](https://www.warcraftlogs.com/reports/V6KjQCWmBZp9tq3a#fight=3&view=events&start=911543&end=917543) 88%→19%）。交「星界转移」5 次最低剩 28%（中位 42%）；若为矮人种族，也可直接交种族技「石像形态」自驱物理流血（非职业技能）。
3. **【不交】满血（≥80%）单吃「狂风之力」或「暴风」**：`狂风之力(1289062)` 纯裸吃 85 次仅 1 次残血（最低 16%，为 62% 血叠吃锯齿冲锋所致，[r05@3:44.1](https://www.warcraftlogs.com/reports/catLdGMDyhBCJ3RQ#fight=9&view=events&start=3638407&end=3644407)），起手 ≥80% 的 80 次 0 残血、最低 35%（中位 65%），靠走位防击退进风圈即可；`暴风(1288864)` 纯裸吃 28 次（全部起手 ≥80%）0 残血、最低 25%（中位 43%，[r11@4:00.2](https://www.warcraftlogs.com/reports/V6KjQCWmBZp9tq3a#fight=3&view=events&start=1029166&end=1035166)），省下星界转移给分摊叠伤。
4. **【避坑】「阵风」单吃不致命但严禁带 DoT 裸吃叠伤，「惊雷」必出 20 码**：`阵风(1288457)` 纯裸吃 135 次中位剩 58%，仅有的 2 次残血（均 16%）全是叠加了箭雨或暴风（[r06@0:05.4](https://www.warcraftlogs.com/reports/tBKM3YnmzZFhaLbc#fight=7&view=events&start=2960230&end=2966230)、[r06@4:30.3](https://www.warcraftlogs.com/reports/tBKM3YnmzZFhaLbc#fight=7&view=events&start=3225167&end=3231167)）；合波期也要小心「隐秘之牙」蜿蜒打击补刀（[r12@1:55.2](https://www.warcraftlogs.com/reports/GmjDn46rYhbKHzfw#fight=49&view=events&start=38857043&end=38863043) 阵风+箭雨后 37%→2%）。「电闪雷鸣」二段「惊雷」全队命中中位 2.12M（176% HP），15 场元素萨 68 波全躲（0 命中），分摊完立刻出 20 码。

- *实测背书 ①（15 场 0 死 13 残）*：星界转移场均 1.13 次（14/15 场）、土元素场均 0.80 次（9/15 场）；13 次残血中 12 次发生在纯裸吃叠伤，唯 1 次交牌仍残血为 [r01@2:15.2](https://www.warcraftlogs.com/reports/HG7dTNB6MDVf8hzq#fight=1&view=events&start=7994989&end=8000989)（星界转移+石像形态下仍吃暴风+箭雨+阵风三连压至 11%）。
- *实测背书 ②（合波与打断）*：15/15 场均合波带入小怪，元素萨 `风剪` 场均 7.33 次（15/15 场）辅助打断风暴能手闪电箭（漏断纯裸吃如 [r04@0:24.4](https://www.warcraftlogs.com/reports/nJWT6jHVAXvCwYym#fight=24&view=events&start=13389580&end=13395580) 100%→39%）；15 场内未检测到幽魂之狼/狂风图腾解除诱捕记录。

---

## 老 2：米利克萨（塞塔里斯神庙 · 元素萨）

> **一句话流程**：15 场 +24 中位 3:56，纯 Boss 战，约 100s 一轮循环（P1 缠绕的蛇群 → 雷霆喷吐 → 约 12s 后毒蛇风暴 → 钻地；P2 钻地之震清剧毒蝰蛇与风暴飞蛇）；**15 场 0 死 2 次残血，整体压力可控，主要盯防「雷霆喷吐」高频连跳与 P2 出怪抢仇恨**。

1. **【必交】被点「雷霆喷吐」→ 交「星界转移」（CD 时可交「土元素」）**：`雷霆喷吐(1289602)` 为 4s 5 跳高频自然伤（边移动躲脚下雷击），纯裸吃 18 次中位剩 36%、有 1 次残血掉到 14%（[r03@3:47.6](https://www.warcraftlogs.com/reports/aMW4JxrfkRq3921b#fight=23&view=events&start=20108906&end=20114906)，100%→14%，星界转移与土元素双就绪未交）。交「星界转移」3 次最低剩 46%（中位 53%），12s 持续时间足以完整覆盖 4s 喷吐无尾跳风险。
2. **【不交】满血吃「毒蛇风暴」与「钻地之震」纯裸吃均可稳住（星界就绪且没被点喷吐时可顺手盖毒蛇风暴）**：`毒蛇风暴(1293048)` 为首跳击退 + 8s 不可驱散自然 DoT，纯裸吃 22 次（全部起手 ≥80%）0 残血、最低 24%（中位 44%，[r09@0:40.0](https://www.warcraftlogs.com/reports/rYp2DhjnJdKQmfq8#fight=17&view=events&start=3612644&end=3618644)）；星界转移持续 12s 可盖住 8s 全程（13 次交牌最低 29%、中位 57%）。P2 `钻地之震(1300227)` 纯裸吃 28 次 0 残血、最低 33%（中位 62%，[r09@2:31.0](https://www.warcraftlogs.com/reports/rYp2DhjnJdKQmfq8#fight=17&view=events&start=3723655&end=3729655)），不用交牌。
3. **【不交】「缠绕的蛇群」无需交减伤**：`缠绕的蛇群(263958)` 纯裸吃 21 次 0 残血、最低 75%（中位 88%，[r12@3:40.7](https://www.warcraftlogs.com/reports/GmjDn46rYhbKHzfw#fight=49&view=events&start=39586403&end=39592403)），等队友顺劈或群控解救即可。
4. **【避坑】躲「钻地」路径，P2 孵化出怪别先手抢仇恨，「风剪」留给剧毒蝰蛇**：`钻地(264206)` 全队命中中位 1.80M（173% HP）且晕 4s，15 场元素萨 31 波全躲（0 命中）；P2 钻地之震期间若先手抢仇恨吃「剧毒蝰蛇」平砍会被瞬间压残（[r15@0:58.9](https://www.warcraftlogs.com/reports/7N92JyPbGhRMrKCQ#fight=1&view=events&start=15440272&end=15446272) 钻地之震后吃 562K 近战掉至 20%）。打断全部留给「剧毒蝰蛇」毒素喷吐（漏断中毒可驱散），风暴飞蛇躲开落点与雷池即可。

- *实测背书 ①（15 场 0 死 2 残）*：星界转移场均 1.07 次（11/15 场，主要交在毒蛇风暴×13 与雷霆喷吐×3），土元素仅 1/15 场交过（场均 0.07 次，留牌给老 2 后小怪）；仅有的 2 次残血为 [r03@3:50.6](https://www.warcraftlogs.com/reports/aMW4JxrfkRq3921b#fight=23&view=events&start=20111904&end=20117904)（雷霆喷吐 14%）与 [r15@0:58.9](https://www.warcraftlogs.com/reports/7N92JyPbGhRMrKCQ#fight=1&view=events&start=15440272&end=15446272)（P2 吃近战 20%）。
- *实测背书 ②（打断与功能牌）*：`风剪` 场均 5.73 次（15/15 场）稳断剧毒蝰蛇，本 Boss 15 场 0 次施放清毒图腾，亦未检测到幽魂之狼/狂风图腾解除诱捕记录（如 [r03@3:47.6](https://www.warcraftlogs.com/reports/aMW4JxrfkRq3921b#fight=23&view=events&start=20108906&end=20114906) 全程未触发诱捕清除）。

---

## 老 3：加瓦兹特（塞塔里斯神庙 · 元素萨）

> **一句话流程**：15 场 +24 中位 3:53，纯单体，约 23s 一轮循环（8s 闪电尖塔挡线「镀流」→ 约 6s 抬血真空 → 「诱导」全队 AOE 并刷「诱导力场」）；**15 场 2 死 44 次残血，2 次死亡全栽在无星界转移硬扛长挡镀流，另有 41/129（31.8%）纯裸吃诱导被压至 ≤20%（最低 9%）**。

1. **【必交】轮到自己长挡闪电尖塔「镀流」（≥2.5s / 5 跳以上）→ 交「星界转移」**：`镀流(266923)` 纯裸吃 35 次出现 **1 次真实死亡**（最低 0%，同一轮长挡前后两段窗口均触发死亡记录：[r12@2:08.6](https://www.warcraftlogs.com/reports/GmjDn46rYhbKHzfw#fight=49&view=events&start=39936143&end=39942143)→[r12@2:12.2](https://www.warcraftlogs.com/reports/GmjDn46rYhbKHzfw#fight=49&view=events&start=39939655&end=39945655)）、4 次明确低于 20%（含 1 次 20% 临界共 5 次，如 [r13@0:16.9](https://www.warcraftlogs.com/reports/fap9JHybDMvNTcgZ#fight=19&view=events&start=14152338&end=14158338) 24%→8%）；另 1 次死亡发生在仅挂外减「牺牲祝福」、未交星界转移时（[r07@0:38.5](https://www.warcraftlogs.com/reports/vwJN42fQXTk9Am83#fight=4&view=events&start=2420324&end=2426324)，星界转移与土元素双就绪未交）。交「星界转移」挡镀流 67 次 **0 死 0 残血**，最低剩 21%（中位 60%），12s 持续时间完整覆盖 8s 柱子无尾跳风险。无星界时切忌一个人硬扛整根柱子（单开「土元素」+集结呐喊长挡仍压到 11%，[r01@3:17.8](https://www.warcraftlogs.com/reports/HG7dTNB6MDVf8hzq#fight=1&view=events&start=9091036&end=9097036)），应与队友轮换短挡。
2. **【不交/省牌】仅限 100% 满血吃「诱导」省星界给长挡，血线不满或无挡线任务必交牌**：`诱导(1290531)` 每 23s 一轮，纯裸吃 129 次（全部起手 ≥80%）中位仅剩 24%，其中 38 次明确低于 20%（含 3 次 20% 临界共 41 次、占 31.8%，最低 9%，[r14@1:32.8](https://www.warcraftlogs.com/reports/LBhk9f2RCYDa6MTZ#fight=12&view=events&start=14822364&end=14828364)），但 **129 次 0 死**。因星界 90s CD 不可能每轮覆盖，15 场高分元素萨优先把星界留给长挡（67 次 vs 诱导 2 次）；若非满血或本轮不负责挡线，可交「土元素」（8 次最低 38%、中位 48%）或「星界转移」（2 次最低 47%）稳血。
3. **【避坑】「诱导」落地 0.85s 内立刻移出「诱导力场」，严禁残血吃电圈**：「诱导」裸吃后血线常只剩 9%–24%（如 [r13@0:23.5](https://www.warcraftlogs.com/reports/fap9JHybDMvNTcgZ#fight=19&view=events&start=14158880&end=14164880) 100%→10%），落地慢出 1s 吃一跳「诱导力场」就会直接减员；15 场元素萨 26 波诱导力场全部 0 承伤。

- *实测背书 ①（15 场 2 死 44 残）*：2 次死亡均为镀流长挡未交星界转移（[r07@0:38.5](https://www.warcraftlogs.com/reports/vwJN42fQXTk9Am83#fight=4&view=events&start=2420324&end=2426324) 与 [r12@2:12.2](https://www.warcraftlogs.com/reports/GmjDn46rYhbKHzfw#fight=49&view=events&start=39939663&end=39945663)）；星界转移场均 1.73 次（13/15 场），土元素场均 0.47 次（7/15 场）。
- *实测背书 ②（漏挡与功能牌）*：15 场仅出现 1 次漏挡触发「放电」（元素萨交星界转移吃下剩 47%），绝大多数残血来自纯裸吃诱导（如 [r14@3:05.1](https://www.warcraftlogs.com/reports/LBhk9f2RCYDa6MTZ#fight=12&view=events&start=14914623&end=14920623) 压至 11%）；本 Boss 15 场 0 次施放治疗之涌，亦未检测到幽魂之狼/狂风图腾解除诱捕记录。

---

## 老 4：塞塔里斯的化身（塞塔里斯神庙 · 元素萨）

> **一句话流程**：15 场 +24 中位 3:44，常规打两轮循环：先清堕落的守护者（死爆出 20 码、3 人各领 1 层 15s 腐化）→ 转火精华污染者解污染之秽 → 断扭曲的妖术师烈焰震击、控杀无信折磨者并奶满化身收尾；**15 场 7 死 10 残，是全本减员最集中的 Boss，7 次死亡全部与「腐化」直接相关**。

1. **【必交】领「腐化」前/起手立刻交「星界转移」，有条件同步交「土元素」兜住后 3s 尾跳**：`腐化(1312214)` 为 15s 高压暗影 DoT，纯裸吃 15 次出现 **5 死 9 残**（最低 0%、中位 17%，其中 4 次死亡发生在星界与土元素双就绪未交，如 [r08@0:43.2](https://www.warcraftlogs.com/reports/wWbxmNyg2drLtkKX#fight=10&view=events&start=5500080&end=5506080)、[r09@0:45.0](https://www.warcraftlogs.com/reports/rYp2DhjnJdKQmfq8#fight=17&view=events&start=4543830&end=4549830)、[r12@0:44.0](https://www.warcraftlogs.com/reports/GmjDn46rYhbKHzfw#fight=49&view=events&start=40307947&end=40313947)）。交「星界转移」67 次中位剩 65%，但星界仅持续 12s、盖不住腐化最后 3s 尾跳，且若叠到 2–3 层即使开着星界（[r10@2:26.0](https://www.warcraftlogs.com/reports/4PZxpvB9dMcD8Jgw#fight=1&view=events&start=12544186&end=12550186)）或吃外减集结呐喊（[r13@2:35.9](https://www.warcraftlogs.com/reports/fap9JHybDMvNTcgZ#fight=19&view=events&start=14793115&end=14799115)）仍会秒毙；交「土元素」（含星界+土元素，30s 覆盖全程）30 次 **0 死 0 残**（最低 27%、中位 54%）。
2. **【必交】被点「邪恶冲锋」且治疗跟不上 → 优先交「土元素」（省星界给随后的腐化）**：`邪恶冲锋(1302618)` 为单点 + 8s 暗影 DoT，纯裸吃 19 次出现 4 次残血（最低 8%，[r03@0:23.1](https://www.warcraftlogs.com/reports/aMW4JxrfkRq3921b#fight=23&view=events&start=20813650&end=20819650) 100%→8%，[r09@2:19.0](https://www.warcraftlogs.com/reports/rYp2DhjnJdKQmfq8#fight=17&view=events&start=4637845&end=4643845) 100%→9%），另有 1 次 DoT 尾跳叠上腐化暴毙（[r12@0:34.2](https://www.warcraftlogs.com/reports/GmjDn46rYhbKHzfw#fight=49&view=events&start=40298174&end=40304174)→[r12@0:44.0](https://www.warcraftlogs.com/reports/GmjDn46rYhbKHzfw#fight=49&view=events&start=40307947&end=40313947)）。因为邪恶冲锋后 11–40s 就会进下一轮腐化，星界 90s CD 务必优先留给腐化；用 30s「土元素」接邪恶冲锋（3 次最低 29%、中位 31%）还能顺带延续到腐化期。血线吃紧时可用「治疗之涌」自救提醒关注血线（非减伤）。
3. **【避坑】严禁叠 2 层「腐化」，躲「不稳定腐化」与「妖术淤泥」，断「烈焰震击」**：堕落的守护者死爆「不稳定腐化」出 20 码，之后严格 3 人各领 1 层腐化，叠层单跳可达 792K–811K 几秒暴毙（如 [r07@2:35.7](https://www.warcraftlogs.com/reports/vwJN42fQXTk9Am83#fight=4&view=events&start=3042426&end=3048426) 潜藏妖术叠腐化 811K 暴毙）；扭曲的妖术师读条用 `风剪` 断「烈焰震击」（场均 3.13 次，14/15 场），躲开治疗脚下「妖术淤泥」（[r03@0:42.4](https://www.warcraftlogs.com/reports/aMW4JxrfkRq3921b#fight=23&view=events&start=20832979&end=20838979) 71%→16%）。
4. **【交互】解除「污染之秽」后用「治疗之涌」帮奶化身加速收尾**：本 Boss 机制需要奶满塞塔里斯的化身，转火击杀精华污染者解除「污染之秽」后，元素萨可用 `治疗之涌`（8/15 场施放，场均 2.40 次）辅助奶化身或在腐化尾跳时自保（注：治疗之涌只作血线/机制支援，不作为减伤）。

- *数据不足（不交）*：本 Boss 两个核心承伤技（腐化、邪恶冲锋）纯裸吃均有死亡/残血样本，无适合写「不交」的主动承伤技。

- *实测背书 ①（15 场 7 死 10 残）*：7 次死亡全部死于腐化（[r07@2:35.7](https://www.warcraftlogs.com/reports/vwJN42fQXTk9Am83#fight=4&view=events&start=3042426&end=3048426)、[r08@0:44.2](https://www.warcraftlogs.com/reports/wWbxmNyg2drLtkKX#fight=10&view=events&start=5501093&end=5507093)、[r09@0:46.1](https://www.warcraftlogs.com/reports/rYp2DhjnJdKQmfq8#fight=17&view=events&start=4544870&end=4550870)、[r10@2:26.0](https://www.warcraftlogs.com/reports/4PZxpvB9dMcD8Jgw#fight=1&view=events&start=12544186&end=12550186)、[r11@2:48.5](https://www.warcraftlogs.com/reports/V6KjQCWmBZp9tq3a#fight=3&view=events&start=2532037&end=2538037)、[r12@0:44.0](https://www.warcraftlogs.com/reports/GmjDn46rYhbKHzfw#fight=49&view=events&start=40307947&end=40313947)、[r13@2:35.9](https://www.warcraftlogs.com/reports/fap9JHybDMvNTcgZ#fight=19&view=events&start=14793115&end=14799115)）；星界转移场均 1.67 次（15/15 场），土元素场均 0.47 次（7/15 场）。
- *实测背书 ②（功能牌与尾跳）*：星界转移 12s 与腐化 15s 存在 3s 尾跳差，[r13@0:53.1](https://www.warcraftlogs.com/reports/fap9JHybDMvNTcgZ#fight=19&view=events&start=14690324&end=14696324) 纯裸吃腐化被压至 13%；本 Boss 15 场未检测到幽魂之狼/狂风图腾解除诱捕记录。

---

## 小怪（塞塔里斯神庙 · 元素萨）

> **一句话流程**：15 场 +24 小怪中位总时长 14:13（中位 5 大波推进），高压段集中在老 1 前震地+箭雨、老 1–2 间流血+细胞毒素、老 2 后暴怒云气+火花步、老 3 后宝珠守望者蚀骨践踏；**15 场 2 死 36 残，2 次死亡分别为老 1 前箭雨+蜿蜒打击连招与老 2 后火花步+释放电荷就绪未交星界转移**。

1. **【必交】老 2 后「暴怒云气 · 释放电荷」叠「火花步」→ 提前「净化术」驱散，高压波必交「星界转移」（CD 时交「土元素」）**：`释放电荷(1293475)` 纯裸吃 47 次出现 **1 死 10 残**（最低 0%、中位 35%），死亡即为 [r13@17:53.3](https://www.warcraftlogs.com/reports/fap9JHybDMvNTcgZ#fight=19&view=events&start=14056848&end=14062848)（火花步后吃释放电荷 47%→0%，星界转移就绪未交），另有多起残血至 3%–7%（如 [r06@17:41.1](https://www.warcraftlogs.com/reports/tBKM3YnmzZFhaLbc#fight=7&view=events&start=3939653&end=3945653) 74%→3%）。交「星界转移」31 次最低剩 35%（中位 59%），交「土元素」12 次最低剩 25%（中位 45%）。
2. **【清除/驱散】老 2 后全程用「净化术」进攻驱散「暴怒云气 · 积攒电荷」**：15/15 场元素萨均承担该驱散任务（普通净化术 14/15 场 178 次实锤驱散，另有 1 场点抉择天赋强效净化术 6 次，合计 184 次实锤驱散 `积攒电荷(1310739)`，样本 [r01@16:46.4](https://www.warcraftlogs.com/reports/HG7dTNB6MDVf8hzq#fight=1&view=events&start=8755652&end=8761652)、[r02@16:45.9](https://www.warcraftlogs.com/reports/F1vmzABpngjq4rw2#fight=1&view=events&start=6487717&end=6493717)），显著削弱释放电荷爆发。
3. **【必交】老 1 前「震地」与老 3 后「宝珠守望者 · 蚀骨践踏」→ 交「星界转移」（CD 时交「土元素」补血上限）**：`震地(265966)` 纯裸吃 10 次有 4 次残血（最低 7%，[r03@1:16.7](https://www.warcraftlogs.com/reports/aMW4JxrfkRq3921b#fight=23&view=events&start=19264933&end=19270933) 100%→7%），交星界转移 23 次最低 22%（中位 59%）；交「土元素」7 次中位剩 39%，但土元素并非硬减伤，叠吃小怪技能仍会压残（如 [r02@1:15.5](https://www.warcraftlogs.com/reports/F1vmzABpngjq4rw2#fight=1&view=events&start=5557296&end=5563296) 土元素+集结呐喊下吃蜿蜒打击+震地仍压至 9%）。`蚀骨践踏(1303486)` 为 10s 10 跳不可驱散高伤 DoT（无中毒标签，清毒图腾无效），纯裸吃 50 次有 4 次残血（最低 8%，[r13@26:19.2](https://www.warcraftlogs.com/reports/fap9JHybDMvNTcgZ#fight=19&view=events&start=14562766&end=14568766) 100%→8%，[r14@26:41.8](https://www.warcraftlogs.com/reports/LBhk9f2RCYDa6MTZ#fight=12&view=events&start=15152732&end=15158732) 100%→18%）；星界转移 12s 完整覆盖 10s 全程无尾跳风险（18 次交牌最低 34%、中位 54%）。
4. **【必交】老 1–2 间「锯齿冲锋」物理流血叠「细胞毒素」→ 交「星界转移」+「清毒图腾」（矮人可用「石像形态」自驱双 Debuff）**：`锯齿冲锋(1291399)` 纯裸吃 88 次有 4 次残血（最低 8%，[r15@7:23.1](https://www.warcraftlogs.com/reports/7N92JyPbGhRMrKCQ#fight=1&view=events&start=15105936&end=15111936) 100%→8%），与「细胞毒素」双 DoT 叠伤极易压残（如 [r04@10:59.4](https://www.warcraftlogs.com/reports/nJWT6jHVAXvCwYym#fight=24&view=events&start=13902890&end=13908890) 细胞毒素+锯齿冲锋压至 8%）。「细胞毒素」可驱毒，15/15 场元素萨均用 `清毒图腾`（场均 1.20 次，共 18 次）辅助全队清毒；矮人玩家可直接用种族技「石像形态」自驱物理流血与中毒（非职业技能）。
5. **【不交】满血单吃「细胞毒素」不硬交星界转移**：`细胞毒素(1308148)` 纯裸吃 66 次仅 1 次压到 18%（[r07@9:17.4](https://www.warcraftlogs.com/reports/vwJN42fQXTk9Am83#fight=4&view=events&start=1842263&end=1848263)），中位剩血 64%，优先靠「清毒图腾」或治疗驱散处理，把星界留给震地、释放电荷与蚀骨践踏。
6. **【控断/避坑】老 1 前停「箭雨」防连招暴毙；全程打断链不可断；老 3 后走廊远离「不羁的火花」**：老 1 前另 1 次死亡为 [r04@1:53.4](https://www.warcraftlogs.com/reports/nJWT6jHVAXvCwYym#fight=24&view=events&start=13356962&end=13362962)（箭雨+蜿蜒打击+箭雨 0% 暴毙），流沙猎手「箭雨」需靠控制打断引导。全程 `风剪` 场均 35.00 次（打断实锤 470 次，场均 31.3 次），主断育巢者「毒箭」（184 次）与风暴能手/唤雷者「闪电箭」（285 次）。老 3 后走廊清掉 2 波宝珠守望者即开门，地面「极化力场」减速 35%，务必远离秒杀技「不羁的火花」，三叶虫主母勿抢仇恨。

- *实测背书 ①（15 场 2 死 36 残）*：2 次死亡为 [r04@1:53.4](https://www.warcraftlogs.com/reports/nJWT6jHVAXvCwYym#fight=24&view=events&start=13356962&end=13362962)（老 1 前箭雨+蜿蜒打击）与 [r13@17:53.3](https://www.warcraftlogs.com/reports/fap9JHybDMvNTcgZ#fight=19&view=events&start=14056865&end=14062865)（老 2 后火花步+释放电荷，星界就绪未交）；星界转移小怪场均 5.87 次（15/15 场），土元素场均 1.53 次（13/15 场）。
- *实测背书 ②（驱散与解控核对）*：`净化术` 驱散 `积攒电荷` ×178 次（[r01@16:46.4](https://www.warcraftlogs.com/reports/HG7dTNB6MDVf8hzq#fight=1&view=events&start=8755652&end=8761652)）+ 强效净化术 ×6 次（[r02@16:45.9](https://www.warcraftlogs.com/reports/F1vmzABpngjq4rw2#fight=1&view=events&start=6487717&end=6493717)）；15 场内未检测到幽魂之狼/狂风图腾解除诱捕实锤（`蚀骨践踏` 旁消失均为自然到期）。

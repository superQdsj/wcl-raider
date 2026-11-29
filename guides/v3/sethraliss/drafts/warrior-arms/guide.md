# 塞塔里斯神庙（武器战 · +24 限时 15 场实战口诀）

> 基于 15 场 +24 限时顶分武器战（战士-武器）WCL 日志（`runs.json`）逐事件诊断与交叉证伪整理，按条件触发而非固定轮次给牌；全本共含 **老 1 ~ 老 4 + 全本小怪** 五块实战口诀。样本仅含限时成功局，「不交也稳」的结论不代表失败局。

---

## 老 1：阿斯匹克斯 & 阿德里斯（塞塔里斯神庙 · 武器战）

> **一句话流程**：15 场中位 4:10，常规拉入周边小怪合波开打，随「风暴祝福」先压死阿德里斯，最后留给狂乱阿斯匹克斯收尾；**15 场死 1 次、残血 9 次，真危点是「阵风」DoT 叠上合波小怪的「蜿蜒打击」「箭雨」或「电闪雷鸣」分摊**。

1. **【不交】「狂风之力」全队 AOE 单独来时不交牌**：纯裸吃 85 次，0 次低于 20%，最低剩 37%（[r03@0:09.4](https://www.warcraftlogs.com/reports/JR9FpGthrn3CmcAk#fight=1&view=events&start=480148&end=486148)，起手 92%），裸吃中位约 56 万。剑在人在留给后面的叠伤窗口；靠走位别被击退进风圈。
2. **【必交】身上挂着「阵风」又要吃小怪技能或分摊 → 先开「法术反射」、切「防御姿态」**：阵风纯裸吃 55 次，3 次低于 20%、最低 0%（死亡 [r13@2:19.0](https://www.warcraftlogs.com/reports/MVHjbrKhkRTBxvgz#fight=8&view=events&start=4651778&end=4657778)，阵风 61.5 万 + 蜿蜒打击 53.4 万）。另两次是 [r03@0:11.7](https://www.warcraftlogs.com/reports/JR9FpGthrn3CmcAk#fight=1&view=events&start=482435&end=488435)（叠电闪雷鸣，剩 16%）和 [r14@0:46.8](https://www.warcraftlogs.com/reports/Xra2gck8z4dD1VvF#fight=1&view=events&start=9974065&end=9980065)（叠箭雨，剩 17%）。只有法术反射、防御姿态等覆盖的 32 次 0 次低于 20%、最低 23%；开剑在人在的 12 次中位 50%，和裸吃的 48% 差不多，[r05@2:49.3](https://www.warcraftlogs.com/reports/nJWT6jHVAXvCwYym#fight=24&view=events&start=13534412&end=13540412) 开着剑在人在仍从 72% 掉到 17%，所以阵风别指望剑在人在。
3. **【贪输出】「电闪雷鸣」5 人分摊站进去，不用交牌**：纯裸吃 14 次，0 次低于 20%，最低剩 26%（[r04@1:51.6](https://www.warcraftlogs.com/reports/aMW4JxrfkRq3921b#fight=23&view=events&start=19409750&end=19415750)），单次约 74 万。前提是身上没有阵风；有阵风就按第 2 条交剑在人在。
4. **【避坑】「电闪雷鸣」二段「惊雷」跑出 20 码**：这是 20 码秒杀技。15 场 69 次，武器战命中 0 次，全队命中中位约 214 万（约 2 倍血量），没有减伤能吃。

- *实测背书 ①（15 场死 1 / 残 9）*：唯一死亡 [r13@2:20.1](https://www.warcraftlogs.com/reports/MVHjbrKhkRTBxvgz#fight=8&view=events&start=4652812&end=4658812) 是阵风 44 万 → 蜿蜒打击 53.4 万 → 阵风 17.4 万，无牌就绪；残血 [r14@2:35.5](https://www.warcraftlogs.com/reports/Xra2gck8z4dD1VvF#fight=1&view=events&start=10082827&end=10088827) 是狂风之力 43 万 + 蜿蜒打击 54 万，剑在人在和集结呐喊都在手里没交。
- *实测背书 ②（暴风）*：「暴风」纯裸吃 17 次，最低 14%（[r02@0:38.3](https://www.warcraftlogs.com/reports/F1vmzABpngjq4rw2#fight=1&view=events&start=5623210&end=5629210)，暴风 67.4 万叠阵风），同样是叠伤才危险，单吃最低也只剩 36% 左右。

---

## 老 2：米利克萨（塞塔里斯神庙 · 武器战）

> **一句话流程**：15 场中位 3:57，纯 Boss 战，约 100s 一轮，P1 地面期（蛇群 → 雷霆喷吐 → 毒蛇风暴 → 钻地）和 P2 钻地清怪期交替；**15 场死 1 次、残血 1 次，唯一死亡是「钻地之震」跳伤中被「钻地」路径撞到**。

1. **【不交】P2「钻地之震」全程跳伤不交牌**：纯裸吃 31 次，0 次低于 20%，最低剩 23%（[r07@2:31.1](https://www.warcraftlogs.com/reports/tBKM3YnmzZFhaLbc#fight=7&view=events&start=3761751&end=3767751)），中位剩 61%。9 跳合计中位约 106 万，靠治疗跟得上，剑在人在留给下一条。
2. **【待定】【必交】钻地之震跳伤中躲不开「钻地」路径 → 交「剑在人在」兜底**：只有 1 个样本，不是规律。钻地 15 场武器战只被撞到 1 次，这 1 次就是死亡（[r09@2:43.6](https://www.warcraftlogs.com/reports/wWbxmNyg2drLtkKX#fight=10&view=events&start=4702578&end=4708578)，72% 吃 72.3 万直接 0%），当时剑在人在和集结呐喊都在手里；没有交剑在人在扛住钻地的正例。主要还是按第 4 条躲路径。
3. **【交互】「毒蛇风暴」开着法术反射吃**：毒蛇风暴首跳击退加 8s 不可驱散的自然 DoT。纯裸吃 12 次最低 28%、中位 45%；只有法术反射等被动或外减覆盖的 20 次最低 38%、中位 56%。剑在人在覆盖的 4 次最低也是 38%，反射已经够用，不必为它交剑在人在。
4. **【避坑】「钻地」路径一定要躲**：路径撞击伤害高并晕 4s。15 场 31 次武器战躲开 30 次，唯一 1 次命中就是上面的死亡。

- *实测背书 ①（15 场死 1 / 残 1）*：死亡 [r09@2:43.6](https://www.warcraftlogs.com/reports/wWbxmNyg2drLtkKX#fight=10&view=events&start=4702607&end=4708607) 是钻地之震 5 跳把血压到 59%–90% 之间，然后钻地 72.3 万一下打空；残血 [r05@0:20.4](https://www.warcraftlogs.com/reports/nJWT6jHVAXvCwYym#fight=24&view=events&start=13984604&end=13990604) 是同一时刻 4 下近战平砍，从 81% 掉到 8%。
- *实测背书 ②（雷霆喷吐）*：「雷霆喷吐」被点纯裸吃 6 次，最低 27%（[r15@3:51.9](https://www.warcraftlogs.com/reports/nmjZHJXQPgzMYr2w#fight=12&view=events&start=7685213&end=7691213)，5 跳吃了约 198 万），被点时边移动边躲开脚下雷击，没有残血。

---

## 老 3：加瓦兹特（塞塔里斯神庙 · 武器战）

> **一句话流程**：15 场中位 3:53，纯单体全程自然伤，约 23s 一轮：8s「闪电尖塔」挡线（「镀流」）→ 约 6s 抬血真空 → 「诱导」全队 AOE 加「诱导力场」电圈；**15 场死 1 次、残血 54 次，其中「诱导」39 次，是武器战全本血线压力最大的一场**。

1. **【不交】满血时短挡「镀流」不交牌，血没回来别去挡**：镀流纯裸吃 78 次，4 次低于 20%、最低 9%。其中起手 80% 以上的 54 次只有 1 次低于 20%，是一个人长挡吃了 142 万（[r01@2:24.7](https://www.warcraftlogs.com/reports/HG7dTNB6MDVf8hzq#fight=1&view=events&start=9037943&end=9043943)）；另外 3 次起手只有 26%–50%（[r15@2:35.6](https://www.warcraftlogs.com/reports/nmjZHJXQPgzMYr2w#fight=12&view=events&start=8069149&end=8075149) 26%→9%）。短挡指 2.5s 以下、5 跳以下。长挡开牌也不安全：[r03@0:08.5](https://www.warcraftlogs.com/reports/JR9FpGthrn3CmcAk#fight=1&view=events&start=1509544&end=1515544) 开着剑在人在和法术反射挡了 110 万，满血打到 6%。
2. **【必交】「诱导」落地前 → 交「集结呐喊」**：诱导裸吃中位约 84 万（72% 血量），重的一下约 93 万。纯裸吃 117 次，起手全在 80% 以上，40 次掉到 20% 以下、最低 6%（[r05@0:46.5](https://www.warcraftlogs.com/reports/nJWT6jHVAXvCwYym#fight=24&view=events&start=14462704&end=14468704)，两张牌都在手里）。交了常规牌的 8 次全是集结呐喊，最低 25%、中位 37%；剑在人在对诱导没有样本。诱导约 23s 一次，一场约 10 次，两张常规牌最多盖住 3–4 次，其余轮次按第 3 条开法术反射。
3. **【交互】交不上牌的那轮开法术反射**：诱导只有法术反射等被动或外减覆盖的 18 次，最低 29%、中位 37%，和交常规牌的效果一样；纯裸吃中位只剩 24%。法术反射 22s 一转，正好补两张常规牌的空档。
4. **【避坑】诱导落地后马上走出「诱导力场」**：电圈每 1s 跳一次，诱导落地后 0.85s 内移出就不吃伤害。15 场 30 次武器战 22 次没被跳到。

- *实测背书 ①（15 场死 1 / 残 54）*：唯一死亡 [r08@3:44.8](https://www.warcraftlogs.com/reports/rwyxM3Th9DFbqB8v#fight=17&view=events&start=6224714&end=6230714) 是 51% 起手接着挡镀流，6 跳每跳约 13–17 万一路打空，身上只有集结呐喊；镀流残血 [r09@2:31.9](https://www.warcraftlogs.com/reports/wWbxmNyg2drLtkKX#fight=10&view=events&start=5151773&end=5157773) 同样是 52% 起手挡满 6 跳到 3%。
- *实测背书 ②（诱导）*：同一个人 [r13@2:42.2](https://www.warcraftlogs.com/reports/MVHjbrKhkRTBxvgz#fight=8&view=events&start=5724284&end=5730284)、[r13@3:05.3](https://www.warcraftlogs.com/reports/MVHjbrKhkRTBxvgz#fight=8&view=events&start=5747371&end=5753371) 连续两轮诱导裸吃 93.7 万，满血打到 6%，集结呐喊一直在手里没交。

---

## 老 4：塞塔里斯的化身（塞塔里斯神庙 · 武器战）

> **一句话流程**：15 场中位 3:45，常规打两轮：先清堕落的守护者（死爆「不稳定腐化」出 20 码，之后 3 人各领 1 层「腐化」），再转精华污染者、断扭曲的妖术师、控杀无信折磨者；**15 场死 3 次、残血 1 次，全部来自「腐化」和「邪恶冲锋」两个暗影伤**。

1. **【待定】【不交】本场找不到可以安全不交的技能，「腐化」默认交牌**：腐化纯裸吃只有 6 次，起手 80% 以上的只有 1 次，撑不起「血线够就不交」。非纯裸吃里也有死亡：[r13@0:52.9](https://www.warcraftlogs.com/reports/MVHjbrKhkRTBxvgz#fight=8&view=events&start=6099916&end=6105916) 起手 60% 只有反魔法领域，打到 18% 后死亡；纯裸吃里唯一一次死亡 [r13@0:56.9](https://www.warcraftlogs.com/reports/MVHjbrKhkRTBxvgz#fight=8&view=events&start=6103910&end=6109910) 是同一段腐化的后半截，最低 0%。交了常规牌的 79 次 0 次低于 20%。
2. **【必交】被「邪恶冲锋」冲到 → 交「剑在人在」**：9 跳合计纯裸吃中位约 262 万（约 2 倍血量）。纯裸吃 4 次，2 次低于 20%、最低 0%（死亡 [r10@0:23.1](https://www.warcraftlogs.com/reports/q6mAK3DwvBV2FtGT#fight=22&view=events&start=7587028&end=7593028)，满血起手、全 CD 在手）；另一次 [r03@2:04.0](https://www.warcraftlogs.com/reports/JR9FpGthrn3CmcAk#fight=1&view=events&start=2102142&end=2108142) 吃了 256 万剩 8%。交剑在人在的 2 次最低 36%。
3. **【交互】剑在人在在 CD 时，邪恶冲锋靠防御姿态或法术反射接**：只有被动或外减覆盖的 18 次（主要是防御姿态和法术反射）0 次低于 20%，最低 22%、中位 30%。冲锋后约 11–40s 就会进下一次腐化，剑在人在要算好留给哪一个。
4. **【避坑】腐化只领 1 层**：叠到 2–3 层单跳伤害翻倍、几秒内暴毙。两次腐化死亡都是单跳从约 18–20 万涨到约 29–30 万后打空（[r04@3:07.7](https://www.warcraftlogs.com/reports/aMW4JxrfkRq3921b#fight=23&view=events&start=20978266&end=20984266)、[r13@0:57.0](https://www.warcraftlogs.com/reports/MVHjbrKhkRTBxvgz#fight=8&view=events&start=6103926&end=6109926)）。

- *实测背书 ①（15 场死 3 / 残 1）*：[r04@3:07.7](https://www.warcraftlogs.com/reports/aMW4JxrfkRq3921b#fight=23&view=events&start=20978266&end=20984266) 腐化 5 跳 17.8 万 → 29.9 万，72% 打到 0%，无牌就绪；[r10@0:27.2](https://www.warcraftlogs.com/reports/q6mAK3DwvBV2FtGT#fight=22&view=events&start=7591078&end=7597078) 邪恶冲锋每跳约 30 万，53% 到 0%。
- *实测背书 ②（交牌对照）*：腐化交了常规牌的 79 次 0 次低于 20%、最低 24%（[r14@0:47.3](https://www.warcraftlogs.com/reports/Xra2gck8z4dD1VvF#fight=1&view=events&start=11534915&end=11540915)，剑在人在加集结呐喊吃了 93.9 万）；纯裸吃中位只剩 35%，交牌后中位 63%。

---

## 全本小怪（塞塔里斯神庙 · 武器战）

> **一句话流程**：小怪中位总时长 14:01，常合成约 5 大波推进；**15 场小怪战死 3 次、残血 52 次，最多的是「暴怒云气·释放电荷」18 次，其次「蚀骨践踏」「锯齿冲锋」「震地」**。

1. **【必交】「暴怒云气·释放电荷」→ 交「剑在人在」**：单次约 90 万。纯裸吃 11 次，7 次低于 20%、最低 6%（[r15@16:39.2](https://www.warcraftlogs.com/reports/nmjZHJXQPgzMYr2w#fight=12&view=events&start=7715965&end=7721965)，满血起手、两张牌都在手里），中位只剩 19%。集结呐喊单独扛不住：[r14@17:17.9](https://www.warcraftlogs.com/reports/Xra2gck8z4dD1VvF#fight=1&view=events&start=10862011&end=10868011) 开着集结呐喊仍吃 107 万打到 8%。队里有进攻驱散时先驱掉「积攒电荷」削弱它。
2. **【必交】「沙怒石拳战士·震地」（物理）→ 交「剑在人在」**：单次约 80–87 万。纯裸吃命中 5 次，3 次低于 20%、最低 13%（[r04@1:16.7](https://www.warcraftlogs.com/reports/aMW4JxrfkRq3921b#fight=23&view=events&start=19264933&end=19270933)），5 次起手都是满血。集结呐喊加法术反射也扛不住：[r03@1:19.6](https://www.warcraftlogs.com/reports/JR9FpGthrn3CmcAk#fight=1&view=events&start=443742&end=449742) 吃 101 万打到 13%。
3. **【免疫】「不羁的火花」开法术反射能吃成 0**：15 场武器战被火花打到 4 次，3 次 0 伤，3 次身上都开着法术反射（[r06@15:53.5](https://www.warcraftlogs.com/reports/catLdGMDyhBCJ3RQ#fight=9&view=events&start=4257849&end=4263849)、[r08@15:58.3](https://www.warcraftlogs.com/reports/rwyxM3Th9DFbqB8v#fight=17&view=events&start=5824800&end=5830800)、[r10@23:43.4](https://www.warcraftlogs.com/reports/q6mAK3DwvBV2FtGT#fight=22&view=events&start=7340724&end=7346724)）；唯一没开反射的那次只有防御姿态，55% 吃 100 万直接死亡（[r09@23:36.4](https://www.warcraftlogs.com/reports/wWbxmNyg2drLtkKX#fight=10&view=events&start=5247293&end=5253293)）。武器战没有免疫大牌，也清不掉身上的 DoT。
4. **【不交】「塞塔里斯之眼·能量虹吸」不交牌**：纯裸吃 66 次，其中 48 次是 0 伤空跳，有血线的 18 次 0 次低于 20%，最低剩 28%（[r09@23:50.9](https://www.warcraftlogs.com/reports/wWbxmNyg2drLtkKX#fight=10&view=events&start=5261758&end=5267758)，吃了 85.7 万）。单次最重约 111 万，满血还剩 45%（[r03@23:26.1](https://www.warcraftlogs.com/reports/JR9FpGthrn3CmcAk#fight=1&view=events&start=1770269&end=1776269)）。
5. **【控断】「拳击」锁死四条必断读条**：15 场小怪打断实锤 307 次、场均 20.5 次：唤雷者 / 风暴能手「闪电箭」、育巢者「毒箭」、无信征服者「扰乱心智」（5s 迷惑）、扭曲的妖术师「烈焰震击」。钢条和引导（唤雷者、神庙干扰者、流沙猎手「箭雨」）交风暴之锤或震荡波停。
6. **【功能】「锯齿冲锋」叠上「细胞毒素」时第一时间叫队友驱毒**：细胞毒素可以驱毒，武器战自己驱不掉。三叶虫的锯齿冲锋光开减伤不够：[r06@6:48.7](https://www.warcraftlogs.com/reports/catLdGMDyhBCJ3RQ#fight=9&view=events&start=3713040&end=3719040) 剑在人在、集结呐喊、防御姿态全开，叠上细胞毒素仍从满血掉到 10%。锯齿冲锋（群聚三叶虫和倒刺三叶虫合计）纯裸吃 32 次最低 14%（[r01@10:17.3](https://www.warcraftlogs.com/reports/HG7dTNB6MDVf8hzq#fight=1&view=events&start=8366510&end=8372510)），开了主动减伤的 34 次最低 10%、中位 44%，不比裸吃好。
7. **【避坑】老 3 后走廊远离「不羁的火花」**：清掉 2 波宝珠守望者后开门，没有搬运机制；走廊地面「极化力场」移速 −35%，火花会被秒杀。「三叶虫主母」近战平砍很高，不要抢仇恨。

- *实测背书 ①（15 场死 3 / 残 52）*：[r02@1:09.4](https://www.warcraftlogs.com/reports/F1vmzABpngjq4rw2#fight=1&view=events&start=5551252&end=5557252) 蜿蜒打击 40.6 万 + 震地 79.9 万同一秒打空，身上只有集结呐喊和法术反射；[r12@7:59.3](https://www.warcraftlogs.com/reports/7N92JyPbGhRMrKCQ#fight=1&view=events&start=15142124&end=15148124) 细胞毒素两跳后被近战 41.5 万带走。
- *实测背书 ②（蚀骨践踏）*：10s 10 跳不可驱散，纯裸吃中位约 244 万（约 2 倍血量）。纯裸吃 5 次最低 24%（[r12@26:11.4](https://www.warcraftlogs.com/reports/7N92JyPbGhRMrKCQ#fight=1&view=events&start=16234313&end=16240313)）；55 次只开法术反射等被动或外减覆盖，最低 13%。

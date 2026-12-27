#!/usr/bin/env python3
"""Generate the Chinese static quality report from the current workflows."""
from collections import Counter
from itertools import combinations
import math
import re
from statistics import mean, pstdev

if __package__:
    from .skill_data import CATEGORIES, ROOT, cards
    from .skill_search import tokenize
else:
    from skill_data import CATEGORIES, ROOT, cards
    from skill_search import tokenize

LABELS = ("触发场景", "输入清单", "编号步骤", "验证检查", "交付形态", "红线")
THRESHOLD = 0.60
# Editorial notes for ambiguous sections. Only emitted when the signal is missing.
NOTES = {
    "personal_finance_planning": {
        0: "区分首次梳理家庭现金流与已有预算的月末对账，后者可直接转到 monthly_money_review。",
        1: "把税后收入、近 30 天支出、资产余额、债务利率和最低还款额放进同一张采集表，标明币种和日期。",
        2: "将现金流、净资产、债务、应急金、投资教育编为五步，标出已完成项目如何跳过。",
        3: "核对结余是否等于收入减支出，复算净资产并排除账户间转账造成的重复入账。",
        4: "给出月度收支表和目标表样例，每项列当前值、目标值、缺口和下次复盘日。",
    },
    "photography_composition": {
        0: "用同一街景举出拍前选机位、拍后点评和组照选片三种入口，区分各自任务。",
        1: "拍前收集拍摄主体、现场光线和可用镜头，拍后索取原图及预期裁切比例。",
        2: "将减去杂物、观察光向、选择焦段、等待动作和筛片串成能在现场照做的编号流程。",
        3: "缩小预览确认第一眼落在主体，再放大检查边缘干扰和过度锐化的光晕。",
        4: "提供一张点评卡，逐处标出画面位置、视觉干扰、重拍机位和保留此片时的裁切办法。",
    },
    "douyin_video_teardown": {
        0: "说明何时需要单条抖音视频的十一项模板，何时应改做跨账号的趋势分析。",
        1: "在观看前确认原视频链接或文件、目标赛道和拟借鉴的受众，说明缺失互动数字如何标注。",
        2: "为通看视频、标台词时间、填写十一项卡片、提取模板和改写五个选题连续编号。",
        3: "抽查开头与转折处的时间码，逐项点清十一栏，确认五个变体保留句式且替换了主题。",
    },
    "human_first_writing": {
        0: "分别举出根据资料起草长文、保留作者语气改旧稿两种请求，并说明只核查断言时的转交方式。",
        1: "要求交代目标读者、待证明的主张、原始材料、作者样稿和不能声称的结论。",
        2: "按主编定题、调研建表、作者起草、编辑修改、核查员查证、归档员存证编号，写出每次交接物。",
        4: "把定稿、事实与来源对照表、仍未核实的句子分开交付，附一处删掉空话的前后对照。",
    },
    "viral_video_deconstruction": {
        0: "写明适用于解释某条视频为什么留住观众并重写开场，另列只需抖音选题模板时的入口。",
        1: "要求提供可播放片源、想保留的核心事实和改写面向的平台，片段不全时记录可见时长。",
        2: "按记录前三秒、五轴打分、选最弱项、重建分镜、改写三个版本和导出字幕编号。",
        3: "让每个分数对应一处时间码，逐版复核三个开场确实不同且数字、人物和因果关系一致。",
    },
    "chinese_subtitle_workflow": {
        0: "明确有口播定稿且要配中文字幕时使用，只有原始音频时先取得用户确认的转写稿。",
        1: "列出最终旁白稿、对时音轨、专名与数字校对表，以及是否需要 SRT 文件。",
        2: "将按语义断句、标起止时间、排查重叠、朗读对稿、导出逐项编号，把每行十二字限制放在断句步骤。",
    },
    "cover_poster_design": {
        0: "分别举出只需单张海报与需要封面加成套图文的请求，前者在封面确认后结束。",
        2: "给一句话简报、逐页大纲、封面确认、批量内页、整套校对编号，标明封面文字有错时回到哪一步。",
        4: "给出封面和内容页的文件命名示例，附页序、对应文案、字体与配色的交接清单。",
    },
    "fact_check_bs": {
        0: "用网传数字和带引号的发言说明可核查范围，另举一条预测或玩笑解释为何不计分。",
        1: "列出原始链接或全文、发言日期、视频时间码及用户最关心的断言，缺原文时索取准确引语。",
        2: "按拆分主张、追溯一手证据、逐条判定、计算整体分、提供可替换表述编号。",
    },
    "find_skills": {
        1: "把领域、具体任务、目标 Agent、已装技能及能否使用外部工具集中成检索前清单。",
        2: "依次编号本地盘点、候选检索、阅读源码、对比选项、确认安装和路径回读，保留用户选择节点。",
        4: "把分散的候选信息合为对比表，列来源、安装量、权限与已审阅文件，另附选中项的安装位置和限制。",
    },
    "grok_x_search": {
        0: "说明仅在需要 X 原帖或特定时段反应时启动，普通跨平台调研可用 last30days_research。",
        1: "收集关键词、日期范围、目标账号和语言，只询问本机登录状态，不收集口令或令牌。",
        2: "给检查 Grok 客户端、设备授权、限时段只读检索、打开原帖和标注证据编号，把空结果扩词放在检索步骤。",
    },
}


def workflow(body):
    """Drop the shared connector boilerplate, site lists and trailing reading tips."""
    text = re.split(r"^## (?:Available connectors|Websites|Alternatives for better results)\b",
                    body, maxsplit=1, flags=re.M | re.I)[0]
    return re.sub(r"^Adapted from .*?$|https?://\S+", "", text, flags=re.M)


def signals(body):
    text = workflow(body)
    flat = " ".join(text.lower().split())
    headings = " | ".join(re.findall(r"^#{2,4}\s+(.+)", text, re.M)).lower()
    numbers = set(re.findall(r"^\s*(\d+)[.)、]\s+", text, re.M))
    return (
        bool(re.search(r"when (?:to use|this correction applies)|route the request|"
                       r"use (?:this|the) (?:skill|method) when|use \w+ mode when|use [^.!?]{2,45} loop when|用户(?:要|想)|适用场景|何时使用|什么时候用", flat)),
        bool(re.search(r"inputs?|clarify|brief first|collect first|capture the intent|输入|收集材料", headings)
             or re.search(r"(ask (?:the user )?(?:for|which|what|how|to list)|start with the company name|"
                          r"take .*? as the brief|先问|询问)[^.!?。]{5,180}(?:,| and |、|和|，)", flat)),
        {"1", "2"} <= numbers or bool(re.search(r"第一阶段.*第二阶段", flat)),
        bool(re.search(r"\b(?:check(?:list|s)?|verify|verification|cross-check|proofread|confirm|"
                       r"validate|acceptance|audit|test|compare|two independent sources|three independent sources|"
                       r"cannot be verified|confirmed)\b|核对|验证|复核|检查", flat)),
        bool(re.search(r"deliver(?:able|y| the )|hand (?:back|over)|report (?:for|format|into a usable)|write the edition|build the storyboard|"
                       r"output\b|send a short digest|synthesize the brief|assemble one plan|"
                       r"present the result|package the video|build capability cards|交付|产出|输出", headings)
             or re.search(r"\b(?:deliver|return|write|present|save|export) (?:(?:the|a|one|each) )?"
                          r"(?:(?:weekly|monthly|short|final|plain|one.page|daily) )?(?:results?|findings|"
                          r"subtitles|deck|report|answer|brief|plan|table|list|script|file|snapshot|guide|"
                          r"playbook|outline|slides|prompts?|chart|card|translation|storyboard)\b|"
                          r"hand the user a (?:written|review)|produce the translated file|record the review as|"
                          r"collect each hit with|shotbook file|save every .* as a markdown file|show the user the top three|整理成|生成一份", flat)),
        bool(re.search(r"\b(?:never|must not|do not|limits|boundaries|cannot do|ground rules|"
                       r"forbidden|pitfalls|refuse|stop if)\b|禁止|拒绝|不允许|红线|边界|做不到|不得", flat)),
    )


def vectors(texts):
    frequencies = {}
    df = Counter()
    for name, text in texts.items():
        terms = Counter(word for word in tokenize(workflow(text)) if len(word) > 1 and not word.isdigit())
        frequencies[name] = terms
        df.update(terms.keys())
    total = len(texts)
    result = {}
    for name, counts in frequencies.items():
        vector = {word: (1 + math.log(n)) * (1 + math.log((total + 1) / (df[word] + 1)))
                  for word, n in counts.items() if df[word] / total < 0.8}
        norm = math.sqrt(math.fsum(x*x for x in vector.values())) or 1
        result[name] = {word: x / norm for word, x in vector.items()}
    return result


def similar_pairs(texts):
    vec = vectors(texts)
    pairs = []
    for a, b in combinations(sorted(vec), 2):
        left, right = vec[a], vec[b]
        shorter, longer = (left, right) if len(left) <= len(right) else (right, left)
        score = math.fsum(value * longer.get(term, 0) for term, value in shorter.items())
        pairs.append((score, a, b))
    return sorted(pairs, key=lambda pair: (-pair[0], pair[1], pair[2]))


def link(name):
    return f"[{name}](../skills/{name}/SKILL.md)"


def advice(skill, body, index):
    if index in NOTES.get(skill["name"], {}):
        return NOTES[skill["name"]][index]
    titles = re.findall(r"^##\s+(.+)", workflow(body), re.M)
    start = " → ".join(titles[:3]) or skill["title_zh"]
    first, second = skill["keywords_zh"][:2]
    return (
        f"用“{first}”和“{second}”各写一句真实请求，再说明何时应转到 {skill['related'][0]}。",
        f"为“{titles[0] if titles else first}”列出必填材料、可选项和缺失时先问的一个问题。",
        f"以 {start} 为主线连续编号，注明上一步传给下一步的结果。",
        f"从“{titles[-1] if titles else second}”选一项易错结果，给出复核依据和不通过时的处理。",
        f"给“{skill['title_zh']}”附一个带字段名的交付样例，标出原始输入与结论的对应关系。",
        f"针对“{first}”写清材料或授权不足时暂停的步骤，以及能安全交付的部分。",
    )[index]


def report(root=ROOT):
    skills = cards(root)
    texts = {s["name"]: (root / s["path"] / "SKILL.md").read_text(encoding="utf-8") for s in skills}
    checks = {name: signals(body) for name, body in texts.items()}
    lengths = {name: len(re.sub(r"\s", "", body)) for name, body in texts.items()}
    priority = sorted(skills, key=lambda s: (sum(checks[s["name"]]), s["name"]))
    ranking = list(reversed(priority))
    n = len(skills)
    points = [sum(v) for v in checks.values()]
    counts = Counter(s["category"] for s in skills)
    sizes = [counts[c] for c in CATEGORIES]
    incoming = {target for s in skills for target in s["related"] + s["requires"]}
    orphans = sorted(set(texts) - incoming)
    pairs = similar_pairs(texts)
    high = [pair for pair in pairs if pair[0] >= THRESHOLD]
    lines = [
        "# 技能质量报告", "",
        f"共 {n} 个技能，平均覆盖 {mean(points):.2f} / 6 项，六项齐全 {points.count(6)} 个。"
        f"平均篇幅 {mean(lengths.values()):.0f} 个非空白字符。"
        f"高相似技能对 {len(high)} 组，无入站引用的技能 {len(orphans)} 个。", "",
        "## 完整度判定", "",
        "只分析 SKILL.md。剔除来源导语、工具与参考附录，按中英文小节标题和正文中的动作词识别信号，每项 1 分。"
        "篇幅包含标题和 Markdown 标记，不计空白。✓ 表示命中，— 表示未识别，需人工复核。"
        "分数反映结构覆盖，不衡量专业结论是否正确。", "",
        "| 项目 | 判定依据 | 命中数 |", "|---|---|---:|",
    ]
    explanations = ("适用情境、路由条件或触发句", "输入、简报、澄清小节或明确的多项提问",
                    "至少出现第 1、2 步或中文第一、第二阶段", "核对、比对、验收或复测动作",
                    "明确的输出段落或交付文件、表格、简报等动作", "禁止操作、限制、风险或停止条件")
    for i, label in enumerate(LABELS):
        lines.append(f"| {label} | {explanations[i]} | {sum(v[i] for v in checks.values())}/{n} |")
    lines += ["", "## 分类均衡度", "",
              f"各类平均 {mean(sizes):.1f} 个，最少 {min(sizes)} 个，最多 {max(sizes)} 个。"
              f"变异系数为 {pstdev(sizes)/mean(sizes):.3f}（总体标准差除以均值，越接近 0 越均衡）。", "",
              "| 分类 | 技能数 | 占比 |", "|---|---:|---:|"]
    lines.extend(f"| {c} | {counts[c]} | {counts[c]/n:.1%} |" for c in CATEGORIES)
    lines += ["", "## 孤儿技能", "",
              "没有其他技能通过 related 或 requires 指向下列技能。" if orphans
              else "每个技能都至少被另一个技能的 related 或 requires 引用一次。"]
    if orphans:
        lines.extend(["", *["- " + link(name) for name in orphans]])
    lines += ["", "## 正文相似度", "",
              f"对 {len(pairs):,} 对正文计算 TF-IDF 余弦相似度。去除来源导语、URL、通用连接器及尾部参考段，"
              "沿用检索分词，忽略单字符、纯数字和覆盖率 ≥ 80% 的词。"
              "词频用 1 + ln(tf)，逆文档频率用 1 + ln((N + 1)/(df + 1))，向量按 L2 归一化。", "",
              f"相似度 ≥ {THRESHOLD:.0%} 的 {len(high)} 对列为高相似项。"
              + ("请人工比较触发条件和实际产出。" if high else "下面列出最接近的五对，仅供对照。"), "",
              "| 技能 A | 技能 B | 余弦相似度 |", "|---|---|---:|"]
    for score, a, b in high or pairs[:5]:
        lines.append(f"| {link(a)} | {link(b)} | {score:.2%} |")
    lines += ["", "## 优先改进的十个技能", "",
              "按完整度从低到高选取，同分按英文名升序。建议补齐以下未识别的结构，已有零散内容可直接归并。"]
    for skill in priority[:10]:
        name = skill["name"]
        lines += ["", f"### {skill['title_zh']} · {link(name)} · {sum(checks[name])}/6", ""]
        for i, present in enumerate(checks[name]):
            if not present:
                lines.append(f"- **{LABELS[i]}**　{advice(skill, texts[name], i)}")
    lines += ["", f"## 完整度排名（{n} 个技能）", "",
              "按得分降序，同分按英文名倒序，末十项即上方改进清单。", "",
              "| 序号 | 技能 | 英文名 | 分数 | 字符 | " + " | ".join(LABELS) + " |",
              "|---:|---|---|---:|---:|" + ":---:|" * len(LABELS)]
    for rank, skill in enumerate(ranking, 1):
        name = skill["name"]
        marks = " | ".join("✓" if ok else "—" for ok in checks[name])
        lines.append(f"| {rank} | {skill['title_zh']} | {link(name)} | {sum(checks[name])}/6 | "
                     f"{lengths[name]} | {marks} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    path = ROOT / "docs/quality-report.md"
    path.write_bytes(report().encode("utf-8"))
    print("wrote: docs/quality-report.md")

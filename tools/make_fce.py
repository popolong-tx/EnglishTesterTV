# -*- coding: utf-8 -*-
"""生成 FCE (B2 First) 托底词库: 300 个 Oxford-3000 B2 核心词 + 中文释义"""
import json, os

OUT = r"D:\workbuddy_space\TOOL\wordlock\data\fce.json"

# word|中文释义 —— 精选 Oxford 3000 B2 级别高频词（FCE/B2 First 对应水平）
RAW = """
abandon|放弃 absolute|绝对的 academic|学术的 acceptable|可接受的 accompany|陪伴 accurate|准确的 accuse|指控 acknowledge|承认 acquire|获得 actual|实际的 adapt|适应 additional|额外的 address|处理；地址 administration|管理 adopt|采纳；收养 advance|进步 affair|事务 afterwards|之后 agency|机构 agenda|议程 aggressive|侵略性的 aid|援助 aircraft|飞机 alarm|警报 alter|改变 amount|数量 anger|愤怒 angle|角度 anniversary|周年 annual|年度的 anxious|焦虑的 apparent|明显的 apparently|显然 appeal|呼吁；吸引力 approach|方法；接近 appropriate|适当的 approval|批准 approve|赞成 arise|出现 artificial|人造的 artistic|艺术的 ashamed|羞愧的 aspect|方面 assess|评估 assessment|评估 associate|联系 association|协会 assume|假设 attempt|尝试 bacteria|细菌 barrier|障碍 basically|基本上 battle|战斗 bear|忍受；熊 beg|乞求 beyond|超越 bitter|苦的 blame|责备 blind|失明的 bond|纽带 border|边界 brief|简短的 broad|宽的 broadcast|广播 budget|预算 bullet|子弹 bunch|束 cable|电缆 calculate|计算 cancel|取消 cancer|癌症 capable|有能力的 capacity|容量 capture|捕获 cast|投掷 cell|细胞 chain|链 chairman|主席 challenge|挑战 characteristic|特征 chart|图表 chief|主要的 circumstance|环境 cite|引用 citizen|公民 civil|公民的 classic|经典的 closely|紧密地 collapse|倒塌 combination|结合 comfort|舒适 command|命令 commission|委员会 commitment|承诺 committee|委员会 commonly|通常 complex|复杂的 complicated|复杂的 component|组成部分 concentration|专注 concept|概念 concern|关心 concerned|关心的 conduct|进行 confidence|信心 conflict|冲突 confusing|令人困惑的 conscious|有意识的 conservative|保守的 consideration|考虑 consistent|一致的 constant|不断的 constantly|不断地 construct|建造 construction|建设 contemporary|当代的 contest|比赛 contract|合同 contribute|贡献 contribution|贡献 convert|转换 convinced|确信的 core|核心 corporate|公司的 council|委员会 county|郡 courage|勇气 crash|撞车 creation|创造 creature|生物 credit|信用 crew|全体船员 crisis|危机 criterion|标准 critic|评论家 critical|批判的 criticism|批评 criticize|批评 crop|农作物 crucial|关键的 cure|治愈 curve|曲线 debate|辩论 debt|债务 decent|体面的 declare|宣布 decline|下降 decrease|减少 defeat|击败 defence|防御 defend|保卫 delay|延迟 deliberate|故意的 delight|高兴 delighted|高兴的 demand|要求 demonstrate|演示 deny|否认 depressed|沮丧的 depth|深度 deserve|应得 desire|渴望 desperate|绝望的 detail|细节 detect|探测 discipline|纪律 dismiss|解雇 display|展示 distribute|分发 distribution|分配 district|地区 division|划分 domestic|国内的 dominate|支配 draft|草稿 dramatic|戏剧性的 efficient|高效的 elderly|年长的 elect|选举 emerge|出现 emotional|情感的 emphasis|强调 emphasize|强调 enable|使能够 encounter|遭遇 engage|参与 enhance|增强 ensure|确保 enthusiasm|热情 enthusiastic|热情的 entire|整个的 entirely|完全地 establish|建立 estimate|估计 ethical|道德的 evaluate|评估 evil|邪恶的 examination|考试 executive|行政的 existence|存在 expectation|期望 expense|费用 expose|暴露 extend|延伸 extent|程度 external|外部的 extraordinary|非凡的 facility|设施 failure|失败 faith|信念 fault|过错 feedback|反馈 fellow|同伴 finance|财务 finding|发现 firm|公司；坚定的 flame|火焰 flexible|灵活的 float|漂浮 forgive|原谅 former|以前的 fortune|财富 found|建立 freedom|自由 frequency|频率 fundamental|基本的 funding|资金 furthermore|此外 gain|获得 generate|产生 genre|体裁 govern|治理 gradual|逐渐的 gradually|逐渐地 grant|授予 guarantee|保证 handle|处理 harm|伤害 harmful|有害的 hearing|听力 hesitate|犹豫 hollow|空的 honour|荣誉 household|家庭 housing|住房 humorous|幽默的 humour|幽默 ideal|理想的 illustrate|说明 imagination|想象力 impatient|不耐烦的 imply|暗示 impress|使印象深刻 incident|事件 income|收入 increasingly|越来越 industrial|工业的 infection|感染 inform|通知 initial|最初的 initially|最初 initiative|主动性 inner|内部的 insight|洞察力 insist|坚持 inspire|激励 install|安装 instance|例子 institute|机构 insurance|保险 intense|强烈的 internal|内部的 interpret|解释 interrupt|打断 investigation|调查 investment|投资 joy|快乐 judgement|判断 junior|初级的 justice|正义 justify|证明正当 landscape|风景 largely|主要地 launch|发起 leadership|领导力 league|联盟 lean|倚靠 licence|执照 limited|有限的 lively|活泼的 loan|贷款 logical|合逻辑的 loose|松的 luxury|奢侈 maintain|维持 majority|多数 massive|巨大的 master|掌握 maximum|最大的 means|手段
"""

words = []
seen = set()
for chunk in RAW.strip().split():
    if "|" not in chunk:
        continue
    w, m = chunk.split("|", 1)
    w = w.strip()
    if not w or w in seen:
        continue
    seen.add(w)
    words.append({"word": w, "meaning": m})

out = {
    "name": "FCE 托底词库",
    "version": 1,
    "source": "Oxford 3000 CEFR B2 级别（对应 FCE / B2 First），精选 300 核心词",
    "words": words,
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print("fce words:", len(words), "->", OUT)

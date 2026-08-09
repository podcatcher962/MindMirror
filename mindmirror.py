#!/usr/bin/env python3
"""MindMirror — 人格镜像问答 / Soul Mirror Personality Quiz"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import random, os, json, datetime

# ============================================================
# 六大维度 & 三级评价 (excellent/good/weak)
# ============================================================
DIMS = [
    {"id":"curiosity","zh":"好奇心","en":"Curiosity",
     "high":("你对未知的渴望超过大多数人。新事物对你来说是邀请，不是威胁。这种好奇心是驱动你不断成长的引擎——请永远不要熄灭它。",
             "You are driven by wonder. The unknown beckons and you answer — never let this fire die."),
     "mid":("你有中等程度的好奇心——对新事物保持开放但不主动追逐。试试每周读一本陌生领域的书，或学一项完全没用但有趣的技能。好奇心是可以训练的肌肉。",
            "You're open to new things but don't actively seek them. Try reading one unfamiliar book a week — curiosity is a trainable muscle."),
     "low":("你的好奇心偏低。你倾向于待在自己熟悉的领域，对新鲜事物缺乏主动探索的欲望。这不是缺点——专注也是力量。但如果你发现生活变得重复和乏味，试试问自己：'我上一次因为学到新东西而兴奋是什么时候？'如果答案是'想不起来'，是时候打破舒适区了。",
            "Your curiosity runs low. Comfort zones feel safe — but they shrink over time. Ask yourself: when did you last feel excited by learning something new? If you can't remember, it's time to break out.")},
    {"id":"knowledge","zh":"知识广度","en":"Knowledge",
     "high":("你的知识面宽广，能从多个领域交叉思考。这种跨领域的连接能力是创造力的源泉——你看到的不是孤岛，而是群岛。继续保持输入的习惯，你的判断力会越来越精准。",
             "Your knowledge spans many fields. Cross-domain thinking is your superpower — you see archipelagos, not islands."),
     "mid":("你的知识广度中等。在熟悉的领域你有深入认知，但跨出舒适区后知识储备不足。建议每周读一篇完全不同领域的深度文章——科技人读历史，文科生看财经。知识不是装饰品，是你做决策时的弹药库。",
            "Decent breadth in familiar areas but thin outside them. Read one deep article weekly from a completely different field — knowledge is your decision-making ammunition."),
     "low":("你的知识面偏窄。你倾向于在一个或两个熟悉的领域深耕，对不相关的知识缺乏兴趣。这本身没问题——专才也很珍贵。但如果你发现自己在面对复杂问题时缺乏多角度视野，就该拓展阅读了。世界上最好的决策者，往往不是最聪明的人，而是知道最多的人。",
            "Your knowledge is concentrated in few areas. Specialization is valuable — but the best decision-makers aren't necessarily the smartest, they're the most broadly informed.")},
    {"id":"critical","zh":"批判思维","en":"Critical",
     "high":("你有独立的判断体系，不轻易被主流声音裹挟。你追问'为什么'的习惯让你在信息洪流中保持清醒。但注意：过度怀疑也可能让你变成'什么都看不上'的愤世嫉俗者。批判的目的是靠近真相，不是证明别人都错了。",
             "You think independently — the crowd doesn't decide your opinions. But beware: excessive skepticism can breed cynicism. The goal of critical thinking is truth, not proving others wrong."),
     "mid":("你有一定程度的独立思考能力，但有时会被主流观点或他人意见左右。你已经开始质疑，但还没有形成自己稳定的判断体系。接下来的一步：每当你听到一个'大家都这么认为'的观点时，主动去找相反的证据。批判思维不是天赋——是刻意练习的结果。",
            "You question things sometimes but still lean on popular opinion. Next step: whenever you hear 'everyone thinks X,' actively seek evidence for the opposite. Critical thinking is a skill, not a gift."),
     "low":("你的批判思维较弱。你倾向于接受现成的答案和主流观点，很少主动质疑。这让你在社交中随和、不惹麻烦——但代价是容易被人牵着走，在重要决定上缺乏自己的判断。下次听到一个'当然如此'的结论时，停下来问自己三个字：'真的吗？'这一问，可能是你独立思考的开始。",
            "You tend to accept answers at face value. This makes you agreeable — but easily led. Next time you hear a 'of course' conclusion, stop and ask three words: 'Is it really?' That question alone could start your journey toward independent thought.")},
    {"id":"empathy","zh":"同理心","en":"Empathy",
     "high":("你有罕见的共情能力，能深切感受他人的情绪和处境。这是你最珍贵的天赋——也是你最沉重的负担。善良需要边界，共情需要保护。你可以理解所有人，但不必承担所有人的痛苦。你的柔软是力量，不是弱点。",
             "You feel others deeply. This is your greatest gift — and your heaviest burden. Empathy needs boundaries. You can understand everyone without carrying everyone's pain."),
     "mid":("你有正常的共情能力——能理解他人的感受，但不会过度卷入。这种平衡其实很健康。如果有什么要提升的：试着在别人倾诉时多问一句'你当时是什么感觉'而不是急着给建议。有时候，被理解比被帮助更重要。",
            "You have healthy empathy — you care but don't drown. Tip: next time someone vents, ask 'how did that feel?' instead of jumping to solutions. Being understood matters more than being helped."),
     "low":("你的共情能力偏低。你倾向于用逻辑和理性处理人际关系，对情感层面的需求不太敏感。这让你在复杂情感场景中显得冷漠或疏离——你可能不是故意的，但别人会这么感受。试试这个：下一次有人跟你分享烦恼时，先不要说'你应该怎么做'，就说'这确实很难'。一个简单的回应可能改变一段关系。",
            "Your empathy runs low. You process relationships through logic — effective but sometimes cold. Try this: next time someone shares a struggle, don't say 'you should...' Just say 'that sounds really hard.' One simple response can change a relationship.")},
    {"id":"courage","zh":"勇气","en":"Courage",
     "high":("你是敢闯敢拼的类型——面对困难你迎难而上，面对不公你敢于发声。这种勇气在人群中是稀缺品。但提醒你：勇气不等于鲁莽。最勇敢的人不是不怕，而是害怕之后依然行动的同时，也懂得保护自己和身边的人。",
             "You charge toward challenges. Courage like yours is rare. But courage ≠ recklessness — the bravest know when to protect, not just attack."),
     "mid":("你的勇气处于中等水平——在关键时刻能站出来，但日常中倾向于观望。你不是没勇气，你是'有条件勇敢'。这其实很务实。但有些机会只敲一次门，犹豫的代价可能比你想象的更大。下次心动的瞬间，数到三就行动——不要给恐惧反应的时间。",
            "Conditionally brave — you step up when it counts but hesitate in daily life. Practical, but hesitation has a cost. Next time your heart says 'go,' count to three and act before fear catches up."),
     "low":("你的勇气偏低。你倾向于规避风险和冲突，在需要站出来时选择沉默或退让。我能理解——安全感和稳妥对你很重要。但生活不会因为你的退让而对你温柔，它只会把最好的东西留给那些敢于伸手的人。你不需要一夜之间变成勇士。从一件小事开始：下次在会议上你有不同意见时，把它说出来。",
            "You avoid risk and conflict. Safety matters — but life doesn't reward retreat. Start small: next meeting, if you disagree, say it. One small act of courage rewires your brain.")},
    {"id":"vision","zh":"远见","en":"Vision",
     "high":("你善于从宏观角度思考问题，不为眼前得失所困。这种大局观让你在混乱中保持方向感。但提醒你：远见需要落地。最好的战略家不是想得最远的人，而是能把远见拆解成今日行动的人。",
             "You think macro, unbothered by short-term noise. But vision needs execution — the best strategists don't just see far, they break that vision into today's tasks."),
     "mid":("你有一定的长远规划能力，但容易被当下的事情打乱节奏。你不是没有远见——你是'有远见但执行力跟不上'。建议：把三年后的目标写在纸上，然后倒推出这个月该做什么。远见不是天赋，是把模糊的未来变成具体的今天。",
            "You plan ahead but get derailed by the present. Write your 3-year goal on paper, then work backward to this month's task. Vision isn't a gift — it's turning a fuzzy future into concrete today."),
     "low":("你的远见偏弱。你更多活在当下，对长远规划缺乏兴趣或能力。活在当下是一种天赋——但完全不顾未来是一种风险。不信你回忆一下：有多少次你因为'到时候再说'而错过了更好的选择？不需要想十年后的事，先从'三个月后我想达成什么'开始练。",
            "You live in the now — a gift, but a risk if taken too far. Recall: how often has 'I'll deal with it later' cost you better choices? Start small: ask yourself what you want to achieve in 3 months.")},
]

# ============================================================
# 人格代号 (按最高维度命名, 副代号=次高维度)
# ============================================================
PZ = {
 "curiosity": ("探界者","Explorer","好奇心像猫——别人的秘密和宇宙的尽头，你都想知道。","Curiosity like a cat: you want everyone's secrets and the edge of the universe."),
 "knowledge":  ("活字典","Encyclopedia","别人是行走的U盘，你是行走的图书馆，还带索引。","Others are USB sticks; you are a walking library, indexed."),
 "critical":   ("清醒者","Skeptic","全场的滤镜都碎了，只有你还举着放大镜在看像素。","Everyone's filters broke; you're still zooming in on pixels."),
 "empathy":    ("共情者","Empath","你能感受到别人的情绪，甚至能感受到别人感受到你感受到了。","You feel others' emotions — even theirs about yours."),
 "courage":    ("行动派","Doer","别人还在列利弊清单，你已经办完事回来喝咖啡了。","Others draft pros and cons; you're back with coffee."),
 "vision":     ("谋略家","Visionary","别人看三步，你看三十步——就是偶尔忘了脚下有个台阶。","Others see 3 steps; you see 30 — occasionally missing the step underfoot."),
}
PKEY = ["curiosity","knowledge","critical","empathy","courage","vision"]

def persona_info(scores, lang):
    order = sorted(range(6), key=lambda i: -scores[i])
    top, sec = order[0], order[1]
    p1, p2 = PZ[PKEY[top]], PZ[PKEY[sec]]
    name = (p1[0] if lang == "zh" else p1[1]) + ("" if top == sec else " · " + (p2[0] if lang == "zh" else p2[1]))
    desc = p1[2] if lang == "zh" else p1[3]
    egg = None
    total = sum(scores)
    if total >= 110:
        egg = ("✦ 觉醒者","✦ Awakened",
               "你几乎在每个维度都站在人群之上。恭喜——这不是天赋，是长期自我雕刻的结果。但别太得意，镜子今天心情好。",
               "You stand above the crowd in nearly every dimension. That's self-carving, not luck — but don't get cocky, the mirror is in a good mood today.")
    elif total <= 40:
        egg = ("🛋 松弛大师","🛋 Chill Master",
               "你成功避开了所有\"上进\"选项。松弛感是奢侈品，但如果这是常态，明天从一件小事开始认真。",
               "You dodged every ambitious option. Chill is a luxury — but if it's your norm, start one small serious thing tomorrow.")
    for i in range(6):
        if egg: break
        if scores[i] >= 24:
            egg = ("✦ 极致 · " + DIMS[i]["zh"], "✦ Extreme · " + DIMS[i]["en"],
                   "【" + DIMS[i]["zh"] + "】维度你拿到了满分。是真实的你，还是有一题选得太用力？无论如何，这份极致值得被看见。",
                   "You scored full marks in " + DIMS[i]["en"] + ". Genuine, or one answer too aggressive? Either way, this extremity deserves to be seen.")
    return {"name": name, "desc": desc, "egg": egg, "top": top, "sec": sec, "total": total}

def hist_path():
    d = os.path.join(os.environ.get("APPDATA", os.path.expanduser("~")), "MindMirror")
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, "history.json")

def load_hist():
    try:
        with open(hist_path(), encoding="utf-8") as f: return json.load(f)
    except Exception: return []

def save_hist(entry):
    h = load_hist()
    h.insert(0, entry)
    h = h[:10]
    try:
        with open(hist_path(), "w", encoding="utf-8") as f: json.dump(h, f, ensure_ascii=False)
    except Exception: pass

# ============================================================
# 题库: 42题 × 8选项, 每一题都设计为过滤"社交期望回答"
# ============================================================
Q = [
{"q":"深夜11点，一封陌生邮件邀请你参加秘密AI内测项目，明天中午12点截止报名。你？",
 "o":["马上回复，兴奋得睡不着","立刻调查这家公司的背景","放着，明天睡醒再说","先联系对方要更多信息","分享给朋友商量","觉得是诈骗直接删除","想去但担心风险","评估AI项目是不是真有价值"],
 "s":[[3,1,0,0,3,1],[2,2,2,0,1,2],[0,0,0,0,0,0],[2,3,3,0,1,2],[1,1,1,2,0,1],[0,0,1,0,0,0],[1,0,1,0,0,1],[2,3,3,0,1,3]]},
{"q":"街上有两个人激烈争吵，一个人突然推了对方。现场没有人上前。你？",
 "o":["立刻上前拉开","喊别打了","打110","录像保留证据","上前问怎么回事","紧张不知道怎么办","绕开走","观察再决定介入时机"],
 "s":[[0,0,0,3,3,1],[1,0,0,2,2,1],[1,1,1,2,1,2],[1,1,2,0,1,1],[1,1,1,3,2,1],[0,0,0,2,0,0],[0,0,0,0,0,0],[1,1,2,1,1,2]]},
{"q":"一台时光机，只能用一次。你去哪里？",
 "o":["2050年看未来","唐朝长安盛世","二战历史转折","回去跟童年自己说话","地球诞生的瞬间","问10年后的自己一个问题","不去，活在当下","给历史关键人物带消息"],
 "s":[[3,1,1,0,2,3],[2,3,0,0,1,2],[1,2,1,0,2,2],[1,0,0,3,2,1],[3,2,0,0,2,3],[1,1,1,2,1,3],[0,0,0,1,0,1],[2,2,2,1,3,3]]},
{"q":"老板说了明显错误的话，全场沉默。你？",
 "o":["举手礼貌指出","会后单独沟通","跟旁边同事吐槽","邮件委婉说明","沉默但记在心里","匿名群里说","先核实再决定","引导式提问让老板自己发现"],
 "s":[[0,0,3,0,3,1],[0,0,2,1,2,2],[0,0,1,0,1,0],[1,0,2,1,1,1],[0,0,1,0,0,0],[0,0,2,0,2,0],[2,2,3,0,1,2],[1,1,3,2,1,2]]},
{"q":"AI能写代码画画了，十年内可能替代你。你怎么看？",
 "o":["焦虑中已在学新技能","兴奋，人类解放的机会","我的工作不可替代","拥抱AI做工具","关注但暂不行动","觉得离我还远","担忧无措","相信社会会解决"],
 "s":[[1,1,1,0,1,2],[3,2,2,0,2,3],[0,0,0,0,0,1],[2,3,2,0,2,3],[1,1,1,0,1,2],[0,0,0,0,0,0],[1,0,0,1,0,1],[0,0,0,1,0,1]]},
{"q":"突发战争，城市进入紧急状态。你第一反应？",
 "o":["立刻查权威新闻","跟家人商量方案","冲去超市囤货","社交媒体表态","保持冷静正常生活","想参军当志愿者","联系朋友","不信真会打"],
 "s":[[2,2,3,0,1,2],[1,1,2,2,2,3],[0,0,0,1,1,1],[1,0,1,0,2,1],[1,1,3,0,2,3],[1,1,0,3,3,1],[1,0,0,3,1,1],[0,0,0,0,0,0]]},
{"q":"外星人降临，联合国投票是否欢迎。你投？",
 "o":["欢迎！最伟大的时刻","有条件欢迎先了解","反对太危险","弃权让专家决定","研究所有信息再说","欢迎但要求透明","觉得是骗局","无所谓"],
 "s":[[3,1,0,0,2,1],[1,2,2,0,1,3],[0,0,2,0,2,1],[0,0,0,0,0,0],[2,3,3,0,1,3],[2,1,2,0,1,2],[0,1,3,0,1,0],[0,0,0,0,0,0]]},
{"q":"三十岁未婚，过年亲戚催婚。你？",
 "o":["笑说快了快了","严肃说请尊重我的选择","转移话题","心里不爽不表现","直接说不结婚是我的决定","找借口离场","反问你觉得结婚就幸福吗","分析现代婚姻各种可能"],
 "s":[[0,0,0,1,1,0],[0,0,3,0,3,1],[0,0,1,1,0,0],[0,0,0,1,0,0],[0,0,3,0,3,2],[0,0,0,0,0,0],[1,1,3,0,2,1],[1,2,3,1,1,2]]},
{"q":"比特币从6万跌到2万，你有10万闲钱。",
 "o":["分批抄底越跌越买","观望等趋势","认为泡沫不碰","研究数据再定","买一点当交学费","死扛等下一轮","佩服但不参与","更关注技术"],
 "s":[[1,1,1,0,3,1],[1,1,2,0,1,2],[0,1,2,0,0,1],[2,3,3,0,1,3],[2,1,0,0,2,0],[1,0,0,0,1,0],[0,0,0,0,0,0],[2,2,2,0,1,3]]},
{"q":"最好的朋友为救母挪用了公款，求你保密。",
 "o":["劝TA自首陪TA去","保持沉默","匿名举报","帮TA想办法补钱","从此疏远","纠结痛苦不知道怎么办","先了解细节再说","找其他朋友商量"],
 "s":[[0,0,2,3,2,2],[0,0,0,3,1,0],[0,0,3,0,3,1],[1,1,1,3,2,1],[0,0,0,0,0,0],[0,0,0,3,0,0],[1,2,3,2,1,2],[0,0,1,2,1,1]]},
{"q":"气温创新高，科学家说时间不多了。你为此做了什么？",
 "o":["已大幅减碳足迹","关注但没实质改变","觉得个人没用需要国家行动","参与志愿活动","已换新能源车","不关心夸大其词","想改变但不知从何","这是下一代的事"],
 "s":[[2,2,2,3,2,3],[1,1,0,2,0,1],[0,1,2,1,0,2],[2,1,1,3,3,2],[2,2,1,2,2,3],[0,0,0,0,0,0],[1,1,0,1,0,1],[0,0,0,0,0,0]]},
{"q":"陌生人在地铁给你让座（你不是老弱病孕）。",
 "o":["开心接受道谢","疑惑认错人了","拒绝说快到了","坐下但不自在","心里暖暖的","尴尬装作没看到","接受主动聊天","分析为什么让座"],
 "s":[[3,0,0,2,1,0],[0,0,2,0,0,0],[0,0,0,0,0,0],[0,0,0,1,0,0],[1,0,0,3,0,1],[0,0,0,0,0,0],[2,0,0,3,2,1],[2,2,3,1,0,1]]},
{"q":"美国对华芯片新限制，中国怎么应对？",
 "o":["不计成本自研","边研边谈外交","找第三国替代","制裁对等回击","专注做好自己能做的","觉得影响被夸大","联合被遏制的国家","希望民间技术交流不受影响"],
 "s":[[2,1,1,0,2,2],[1,2,3,0,1,3],[1,2,2,0,1,2],[0,0,0,0,2,0],[0,0,1,0,0,1],[0,0,0,0,0,0],[2,2,2,1,2,3],[1,1,1,3,1,2]]},
{"q":"三年没成长的工作 vs 有挑战但同薪的新offer。",
 "o":["果断跳槽","犹豫找老板谈","拒绝求稳","要求加薪","跟家人朋友商量","先了解新公司文化","列利弊清单","为自己争取成长"],
 "s":[[2,0,1,0,3,2],[0,0,1,0,1,1],[0,0,0,0,0,0],[0,0,1,0,1,1],[1,0,0,2,0,1],[2,2,2,0,1,2],[1,2,3,0,1,2],[1,1,2,0,2,2]]},
{"q":"发现同事同工多30%薪酬。你的情绪？",
 "o":["愤怒不公平","冷静分析能力差异","自我怀疑不够好","想找老板谈","不爽但不比较","为TA高兴为自己难过","先了解行业标准","觉得是公司管理问题"],
 "s":[[0,0,0,0,2,0],[2,2,3,0,1,2],[0,1,0,0,0,1],[0,1,1,0,2,1],[0,0,1,0,0,1],[0,0,0,3,0,1],[2,3,3,0,1,3],[1,2,2,2,0,2]]},
{"q":"孔子苏格拉底佛陀在酒馆相遇。聊什么？",
 "o":["人生意义和幸福","辩论哲学体系","沉默对坐","当代社会科技冲击","喝酒讲段子","聊现在年轻人","发现殊途同归","聊教育让世界变好"],
 "s":[[2,1,1,0,1,1],[1,2,3,0,2,0],[1,3,0,0,0,2],[3,2,2,0,1,3],[3,1,0,1,1,0],[0,0,0,1,0,0],[2,3,3,2,1,3],[1,1,1,3,1,3]]},
{"q":"火星第一批移民应该是？",
 "o":["科学家工程师","艺术家哲学家","罪犯劳工","志愿者","各国代表","先保护好地球","商业公司","机器人先建好"],
 "s":[[1,1,2,0,1,3],[2,2,2,1,1,3],[0,0,0,0,1,0],[2,0,0,0,3,1],[1,0,1,2,0,2],[0,1,2,3,0,3],[0,1,1,0,1,1],[1,2,3,0,0,3]]},
{"q":"三代传家旧物被打碎。",
 "o":["心痛是记忆","没关系物死人活","尝试修复","拍照处理碎片","做成新东西","难过但释怀","因为是家人的更难过","意识到平时不珍惜"],
 "s":[[0,0,0,3,0,0],[1,0,1,0,1,1],[1,1,0,1,1,1],[0,0,0,0,0,0],[3,1,0,1,2,2],[1,0,0,0,1,0],[0,0,0,3,0,1],[1,1,1,3,0,2]]},
{"q":"高考取消改综合素质录取。你怎么看？",
 "o":["支持高考太残酷","反对滋生腐败","谨慎乐观方向对","无所谓考过了","支持但需细节","反对穷人更没机会","折中大幅降权重","研究各国经验再定"],
 "s":[[1,0,0,3,1,2],[1,1,3,1,1,3],[1,1,3,1,1,3],[0,0,0,0,0,0],[1,1,2,1,1,2],[1,1,1,3,1,2],[1,2,2,2,1,3],[2,3,3,1,1,3]]},
{"q":"出国旅游不会当地语言，饿了想吃饭。",
 "o":["比划加微笑","掏出翻译APP","找华人帮忙","提前下载离线包","指菜单点","慌张但是冒险乐趣","找麦当劳","学两句当地话再出门"],
 "s":[[2,0,0,0,2,0],[2,1,0,0,1,0],[1,1,0,0,1,0],[2,2,1,0,1,2],[2,0,0,0,2,0],[3,0,0,0,2,1],[0,0,0,0,0,0],[2,2,0,0,1,1]]},
{"q":"8岁孩子问人为什么会死。你回答？",
 "o":["诚实解释生命循环","编温暖故事","反问为什么问","转移话题","说长大就懂","思考后给适龄解释","慌了不知道","正因为会死所以活着珍贵"],
 "s":[[1,2,0,2,2,1],[3,0,0,3,0,1],[2,1,2,2,1,1],[0,0,0,0,0,0],[0,0,0,0,0,0],[1,2,2,3,1,2],[0,0,0,1,0,0],[2,2,0,2,1,3]]},
{"q":"AI预测你明年分手，应不应该告诉你？",
 "o":["告诉或能改变","不告诉免自我实现","给伴侣参考","只主动问时答","AI不该做这种预测","委婉提醒","预测无意义人复杂","好奇研究算法"],
 "s":[[1,0,1,0,2,1],[1,1,2,1,0,2],[0,0,1,2,1,1],[1,0,1,0,0,0],[1,1,3,0,0,2],[0,0,1,2,0,1],[1,1,2,1,0,0],[3,3,2,0,1,2]]},
{"q":"好友放弃稳定工作去创业，问你意见。",
 "o":["全力支持","理性分析风险收益","劝再准备半年","觉得疯了不好直说","建议先兼职试","找有经验人咨询","羡慕TA勇气","'支持但别找我借钱'"],
 "s":[[0,0,0,3,2,0],[1,2,3,1,1,2],[0,1,2,1,0,2],[0,0,0,1,0,0],[1,1,2,1,1,2],[2,2,2,2,1,3],[0,0,0,1,1,1],[0,0,1,2,2,0]]},
{"q":"日本排核污水入海，周边抗议。你觉得？",
 "o":["联合施压要求停止","符合标准就可以","抵制日本产品","先看双方科学数据","关注不表态","要求独立机构检测","是政治问题","普通人无能"],
 "s":[[1,1,1,2,2,2],[1,2,3,0,1,2],[0,0,0,0,1,0],[2,3,3,0,1,3],[1,1,0,0,0,1],[1,2,2,1,1,3],[1,1,2,0,1,1],[0,0,0,0,0,0]]},
{"q":"半夜无意识刷手机到凌晨两点。你决定？",
 "o":["设屏幕限制","手机放另一房间","睡前纸质书","现代人通病不在意","下载戒手机APP","反思逃避什么","告诉自己明天改","删最上瘾APP"],
 "s":[[1,0,1,0,2,2],[1,0,0,0,2,1],[1,1,0,0,1,1],[0,0,0,0,0,0],[1,1,0,0,1,1],[2,1,3,0,1,3],[0,0,0,0,0,0],[1,0,1,0,2,1]]},
{"q":"特斯拉人形机器人2万美元做家务。买吗？",
 "o":["立刻下单未来","等成熟再买","不喜欢家里有机器","等国产平替","担心安全隐私","先看评测","自己也能做家务","研究原理不买"],
 "s":[[3,1,0,0,2,2],[1,2,2,0,1,3],[0,0,1,0,0,0],[1,1,0,0,1,1],[1,1,2,0,1,2],[1,1,1,0,1,1],[0,0,0,0,0,0],[3,3,2,0,1,3]]},
{"q":"城市空气质量越来越差。你最有效做法？",
 "o":["少开车多骑行公交","给政府写信倡议","换城市","社交媒体发声","买净化器护自己","研究污染方案","个人改变影响小产业转型","支持新能源"],
 "s":[[1,0,0,2,1,2],[0,0,1,3,2,2],[0,0,0,0,1,1],[0,0,0,2,1,1],[0,0,0,0,0,0],[2,2,3,1,1,3],[0,1,2,1,0,2],[1,1,1,2,1,3]]},
{"q":"陌生人在微博被网暴了，你正好看到。",
 "o":["留言支持哪怕一个赞","举报恶意评论","不说话但觉得过分","先分析双方看反转","不关我事划过","私信安慰TA","朋友圈讨论网暴","觉得可能活该"],
 "s":[[0,0,0,3,2,0],[0,0,1,2,1,0],[0,0,0,2,0,0],[1,2,3,0,0,1],[0,0,0,0,0,0],[0,0,0,3,1,0],[1,0,1,2,1,1],[0,0,0,0,0,0]]},
{"q":"回到雍正年间做小县官。最想做什么？",
 "o":["施行仁政减负担","兴办教育","写书记录时代","带现代科技","趁机发财","体验一段就回去","改革税制发展经济","观察古人的生活"],
 "s":[[0,0,0,3,1,2],[1,1,0,3,1,3],[2,3,1,0,1,2],[3,2,0,0,2,1],[0,0,0,0,0,0],[3,0,0,0,1,0],[1,2,2,2,2,3],[2,3,1,0,1,2]]},
{"q":"GPT-5通过图灵测试，申请做你私助。",
 "o":["欣然接受效率至上","接受但设边界","不接受","好奇先用着","担心自我意识","进步必然保持警惕","要求AI权利法案","兴奋深入对话了解"],
 "s":[[3,1,0,0,2,1],[1,1,2,0,1,2],[0,0,1,0,0,1],[3,2,1,0,1,2],[1,1,2,0,1,2],[1,1,2,0,0,3],[1,1,2,2,1,3],[3,2,2,0,2,3]]},
{"q":"同事第三次抢你功。你怎么办？",
 "o":["当面对质","会后私聊","下次抢先说","跟老板反映","算了大家有目共睹","设边界记录","合作名义公开说","留证据"],
 "s":[[0,0,2,0,3,0],[0,0,1,2,1,1],[0,0,1,0,2,0],[0,0,0,0,1,0],[0,0,0,0,0,0],[1,0,2,0,1,2],[1,0,1,1,2,1],[0,0,2,0,1,1]]},
{"q":"孩子想玩一暑假游戏不做作业。",
 "o":["同意童年该快乐","折中每天学2小时","坚决不同意","带出去玩路上教","自己决定承担后果","报有趣夏令营","让TA教我一起玩","反思为什么不想学"],
 "s":[[1,0,0,3,1,1],[1,1,2,2,1,2],[0,0,0,0,0,0],[3,1,0,3,2,2],[1,0,1,0,2,3],[2,1,0,2,1,2],[3,1,0,3,2,1],[2,1,3,2,0,2]]},
{"q":"断网24小时，你恰好有提前下载的资料。",
 "o":["读完一直想读的书","整理所有资料","约朋友喝咖啡","写日记或创作","睡觉难得机会","学不依赖网络技能","户外徒步露营","焦虑失联"],
 "s":[[2,1,0,0,1,1],[1,0,0,0,0,1],[1,0,0,3,1,1],[3,1,1,0,2,2],[0,0,0,0,0,0],[2,1,0,0,2,2],[2,0,0,0,2,1],[0,0,0,0,0,0]]},
{"q":"100万闲钱不买房，优先？",
 "o":["分散投资股基存","学新技能或学位","创业小项目","旅行一年看世界","定存保本","捐部分做慈善","成立工作室","咨询理财顾问"],
 "s":[[1,1,1,0,1,1],[2,2,0,0,2,3],[2,1,1,0,3,2],[3,1,0,0,2,2],[0,0,0,0,0,0],[0,0,0,3,1,1],[2,1,0,0,2,2],[1,2,2,0,1,3]]},
{"q":"空间站建成国际开放，你最期待太空什么？",
 "o":["科学实验微重力","太空旅游看地球","月球基地","太空种菜","拍太空电影","大众化太空","太空垃圾治理","太空医院"],
 "s":[[3,2,0,0,1,2],[3,1,0,0,1,1],[2,1,1,0,2,3],[2,1,1,2,1,3],[3,0,0,0,2,1],[1,0,0,3,1,3],[1,1,2,2,0,3],[2,1,0,3,1,2]]},
{"q":"公司高管霸凌被内部以'无实质证据'结案。",
 "o":["如目睹愿作证","匿名说出真相","公司都这样无力","联合同事发声","转发新闻关注","认真工作不参与","考虑辞职","写改善建议给高层"],
 "s":[[0,0,2,0,3,0],[0,0,1,1,2,0],[0,0,0,0,0,0],[0,0,1,2,3,1],[0,0,0,2,1,1],[0,0,0,0,0,0],[0,0,0,0,1,0],[0,0,2,1,1,2]]},
{"q":"一个人真正的财富是什么？",
 "o":["健康和家庭","知识和技能","时间不可再生","人际关系","金钱资产","经历回忆","影响力成就","内心平静自洽"],
 "s":[[0,0,0,3,0,2],[2,3,1,0,0,3],[1,1,0,0,0,3],[1,0,0,3,0,1],[0,0,0,0,0,0],[3,1,0,1,1,1],[1,0,1,0,2,1],[1,1,2,0,0,3]]},
{"q":"完全不熟的聚会，都是TA的朋友。你去吗？",
 "o":["去认识新朋友","陪朋友背景板也行","紧张但愿意试","社恐婉拒","到场后躲在角落","先问什么活动","带自己朋友一起","有趣主题就去"],
 "s":[[3,0,0,1,2,0],[0,0,0,3,1,0],[1,0,0,0,1,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[1,1,1,0,0,1],[1,0,0,1,1,0],[2,1,0,0,1,1]]},
{"q":"战乱中路过被炸的图书馆，满地散落书籍。",
 "o":["捡几本完好的保护","翻开一本就地读","心痛文明损失","拍照告诉外界","帮忙整理","快速离开危险","找孤本珍本","沉默默哀"],
 "s":[[1,0,0,2,2,1],[3,2,0,0,2,1],[0,0,0,3,0,3],[0,0,0,2,1,1],[1,0,0,2,1,1],[0,0,0,0,0,0],[2,3,0,0,2,2],[0,0,0,3,0,1]]},
{"q":"你所在行业因AI面临灭顶之灾。",
 "o":["已在学AI新技能","转做AI替代不了的工作","创业AI重构","相信人价值AI是工具","看同行再决定","焦虑未想好","考公进体制","危言耸听"],
 "s":[[2,1,1,0,2,3],[1,2,1,0,1,2],[3,2,2,0,3,3],[1,1,1,0,1,1],[1,1,0,0,0,1],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0]]},
{"q":"小行星50年后撞击地球。你现在做什么？",
 "o":["支持太空防御","活在当下50年很长","学天文航天","写信给50年后的人","推动全球合作","列心愿完成","信科技能解决","多陪家人"],
 "s":[[2,1,1,2,1,3],[2,0,0,0,1,1],[3,3,1,0,1,3],[1,1,0,3,0,3],[2,1,1,2,3,3],[3,0,0,0,2,2],[1,0,0,0,1,2],[0,0,0,3,0,1]]},
{"q":"如果世界只剩100个名额能移居火星，选择标准应该是什么？",
 "o":["抽签人人平等","科学家和医生优先","年轻人优先","先到先得","各国按人口配额","人类文明多样性优先","按贡献积分制","先把地球修好再说"],
 "s":[[0,0,0,2,1,1],[1,2,1,0,1,2],[1,0,0,0,1,1],[0,0,0,0,0,0],[1,0,1,2,1,2],[3,3,2,1,1,3],[2,2,3,0,2,3],[0,1,3,3,0,3]]},
]

TR = {
    "zh": {
        "title": "MindMirror · 人格镜像",
        "start": "🚀 开始答题",
        "restart": "🔄 再来一次",
        "question": "第 {n} / 8 题",
        "result_title": "🔮 你的人格画像",
        "total_score": "总分",
        "max_score": "满分",
        "share": "📋 复制分享文案",
        "export": "💾 导出报告",
        "hist_title": "📜 与上次对比",
        "no_hist": "六维变化都不大——你是个稳定的人。",
        "dim_names": ["好奇心","知识广度","批判思维","同理心","勇气","远见"],
        "summary_line1": "以上评价不是审判——是镜子。",
        "summary_line2": "今天的画像属于此刻的你。明天的你，可以是全新的版本。",
        "help_text": ("MindMirror 使用说明\n\n"
            "1. 每次固定8道题，从42题题库随机抽取\n"
            "2. 每题8个选项(A-H)，没有正确答案\n"
            "3. 请选择最贴近真实想法的——不要选'应该'选的\n"
            "4. 答完8题后生成6维人格画像+深度分析\n"
            "5. 分析包含尖锐评价、建议、批评或褒扬\n\n"
            "题目涵盖：人格·时事·科技·历史·经济·哲学·社会\n"
            "核心：直指人心。不讨好，不敷衍。"),
        "disclaimer": ("⚠️ 免责声明\n\n"
            "1. MindMirror 为人格探索与知识问答游戏，非心理学诊断工具。\n"
            "2. AI生成的分析仅供娱乐与自我反思。\n"
            "3. 所有题目、评分与分析均由开发者设计。\n"
            "4. 若分析引发不适，建议暂停寻求专业心理咨询。\n"
            "5. 本软件按原样(AS-IS)提供，不提供任何担保。\n\n"
            "© 永远的兰兰"),
        "about": ("MindMirror v1.1 — 人格镜像\n\n直指人心的人格探索问答\n"
            "Python 3 + tkinter · 桌面11MB · Web单文件\n"
            "42题题库 × 8选项 × 6维深度分析\n"
            "v1.1 新增: 六维雷达图 / 人格代号 / 一键分享\n"
            "历史对比 / 导出报告 / 隐藏彩蛋\n\n"
            "GitHub: github.com/podcatcher962/MindMirror\n"
            "© 永远的兰兰"),
    },
    "en": {
        "title": "MindMirror · Soul Mirror",
        "start": "🚀 Start Quiz",
        "restart": "🔄 Try Again",
        "question": "Q {n} / 8",
        "result_title": "🔮 Your Portrait",
        "total_score": "Total",
        "max_score": "Max",
        "share": "📋 Copy Share",
        "export": "💾 Export Report",
        "hist_title": "📜 vs last time",
        "no_hist": "No dimension moved much — you are steady.",
        "dim_names": ["Curiosity","Knowledge","Critical","Empathy","Courage","Vision"],
        "summary_line1": "This isn't judgment — it's a mirror.",
        "summary_line2": "Today's portrait is today's you. Tomorrow is unwritten.",
        "help_text": ("MindMirror Help\n\n"
            "1. 8 random questions from 42-question bank\n"
            "2. 8 options each, no right answer\n"
            "3. Pick what feels truest — not what you 'should' pick\n"
            "4. 6-dimension portrait + deep analysis after 8 questions\n"
            "5. Sharp feedback, real criticism, honest praise\n\n"
            "Core: Piercing honesty. No flattery, no filler."),
        "disclaimer": ("⚠️ Disclaimer\n\n"
            "1. Personality game, not diagnostic tool.\n"
            "2. AI analysis for entertainment & reflection.\n"
            "3. All content developer-designed.\n"
            "4. Seek professional help if distressed.\n"
            "5. AS-IS without warranty.\n\n"
            "© forever-chitanda"),
        "about": ("MindMirror v1.1 — Soul Mirror\n\nDeep 8-question personality quiz\n"
            "Python 3 + tkinter · Desktop 11MB · Web single-file\n"
            "42 Q × 8 opts × 6D deep analysis\n"
            "v1.1: Radar chart / persona names / 1-click share\n"
            "history compare / export report / hidden easter eggs\n\n"
            "GitHub: github.com/podcatcher962/MindMirror\n"
            "© forever-chitanda"),
    },
}

class MindMirror:
    def __init__(self):
        self.root = tk.Tk()
        self.lang = "zh"
        self.questions = []
        self.cur = 0
        self.scores = [0]*6
        self.root.title("MindMirror")
        self.root.geometry("600x700")
        self.root.minsize(500, 550)
        self.root.configure(bg="#1A1A2E")
        self.accent = "#7C4DFF"
        self.dark = "#1A1A2E"; self.card = "#252540"; self.fg = "#E0E0E0"
        self._build_menu(); self._build_ui(); self._toggle_lang()
        self.root.mainloop()

    def _t(self, k, **f):
        s = TR[self.lang].get(k, k)
        return s.format(**f) if f else s

    def _build_menu(self):
        mb = tk.Menu(self.root)
        hm = tk.Menu(mb, tearoff=0)
        hm.add_command(label=self._t("help_text")[:15], command=lambda: messagebox.showinfo("Help", self._t("help_text")))
        hm.add_command(label=self._t("disclaimer")[:15], command=lambda: messagebox.showinfo("Disclaimer", self._t("disclaimer")))
        hm.add_separator()
        hm.add_command(label=self._t("about")[:15], command=lambda: messagebox.showinfo("About", self._t("about")))
        mb.add_cascade(label="Help" if self.lang == "en" else "帮助", menu=hm)
        self.root.config(menu=mb)

    def _build_ui(self):
        tb = tk.Frame(self.root, bg=self.accent, height=42)
        tb.pack(fill=tk.X, padx=8, pady=(8,0)); tb.pack_propagate(False)
        self.title_lbl = tk.Label(tb, text="", font=('Microsoft YaHei UI',12,'bold'), fg="white", bg=self.accent)
        self.title_lbl.pack(side=tk.LEFT, padx=(16,4), pady=6)
        tk.Label(tb, text="永远的兰兰", font=('Microsoft YaHei UI',8), fg="#D1C4E9", bg=self.accent).pack(side=tk.LEFT, pady=6)
        self.lang_btn = tk.Button(tb, text="中/EN", font=('Microsoft YaHei UI',9,'bold'), bg="#4A148C", fg="white",
            relief=tk.FLAT, cursor="hand2", command=self._toggle_lang, padx=10, pady=3)
        self.lang_btn.pack(side=tk.RIGHT, padx=12, pady=6)

        self.content = tk.Frame(self.root, bg=self.card)
        self.content.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

        # HOME
        self.home = tk.Frame(self.content, bg=self.card)
        self.home.pack(fill=tk.BOTH, expand=True)
        tk.Label(self.home, text="🧠", font=('Microsoft YaHei UI', 52), bg=self.card).pack(pady=(50,10))
        self.welcome_lbl = tk.Label(self.home, text="", font=('Microsoft YaHei UI', 17, 'bold'), bg=self.card, fg=self.accent)
        self.welcome_lbl.pack(pady=(0,5))
        self.sub_lbl = tk.Label(self.home, text="", font=('Microsoft YaHei UI', 10), bg=self.card, fg="#8888AA")
        self.sub_lbl.pack(pady=(0,20))
        self.start_btn = tk.Button(self.home, text="", font=('Microsoft YaHei UI', 13, 'bold'),
            bg=self.accent, fg="white", relief=tk.FLAT, cursor="hand2", command=self._start, padx=32, pady=10)
        self.start_btn.pack(pady=(10,10))

        # QUIZ
        self.quiz = tk.Frame(self.content, bg=self.card)
        self.progress_lbl = tk.Label(self.quiz, text="", font=('Microsoft YaHei UI', 10), bg=self.card, fg="#8888AA")
        self.progress_lbl.pack(anchor='w', padx=16, pady=(16,4))
        self.q_lbl = tk.Label(self.quiz, text="", font=('Microsoft YaHei UI', 12), bg=self.card,
            fg=self.fg, justify=tk.LEFT)
        self.q_lbl.pack(anchor='w', padx=16, pady=(4,12), fill=tk.X)
        self.opt_btns = []
        self.opt_var = tk.StringVar(value="")
        for i in range(8):
            rb = tk.Radiobutton(self.quiz, text="选项 "+chr(65+i), variable=self.opt_var, value=str(i),
                font=('Microsoft YaHei UI', 10), bg="#303055", fg="#E0E0E0",
                selectcolor="#4A148C", activebackground="#303055", activeforeground="#E0E0E0",
                anchor='w', padx=14, pady=6, justify=tk.LEFT, cursor="hand2",
                command=lambda idx=i: self._select(idx),
                relief=tk.FLAT, indicatoron=0)
            rb.pack(fill=tk.X, padx=16, pady=2)
            self.opt_btns.append(rb)

        # RESULT
        self.result = tk.Frame(self.content, bg=self.card)
        self.result_title_lbl = tk.Label(self.result, text="", font=('Microsoft YaHei UI', 16, 'bold'),
            bg=self.card, fg=self.accent)
        self.result_title_lbl.pack(pady=(16,6))

    def _start(self):
        self.questions = random.sample(Q, 8)
        self.cur = 0; self.scores = [0]*6
        self.home.pack_forget(); self.result.pack_forget(); self.quiz.pack(fill=tk.BOTH, expand=True)
        self._show_q()

    def _show_q(self):
        if self.cur >= 8: self._show_result(); return
        q = self.questions[self.cur]
        self.progress_lbl.config(text=self._t("question", n=self.cur+1))
        self.q_lbl.config(text=q["q"])
        for i, btn in enumerate(self.opt_btns):
            btn.config(text=chr(65+i)+". " + q["o"][i], bg="#303055")

    def _select(self, idx):
        q = self.questions[self.cur]
        for i in range(6): self.scores[i] += q["s"][idx][i]
        for i, btn in enumerate(self.opt_btns): btn.config(bg="#4A148C" if i==idx else "#303055")
        self.cur += 1; self.root.after(500, self._show_q)

    def _persona(self):
        return persona_info(self.scores, self.lang)

    def _share_text(self):
        p = self._persona()
        dim_names = self._t("dim_names")
        line = "  ".join(f"{dim_names[i]} {round(self.scores[i]/24*100)}%" for i in range(6))
        t = p["total"]
        return (("🔮 MindMirror · 人格镜像\n我测出了【" if self.lang == "zh" else "🔮 MindMirror · Soul Mirror\nI got 【")
                + p["name"] + ("】\n总分 " if self.lang == "zh" else "】\nTotal ") + f"{t}/144（{round(t/144*100)}%）\n"
                + line + "\n" + ("测测你是哪种人格 → " if self.lang == "zh" else "Find your type → ")
                + "github.com/podcatcher962/MindMirror")

    def _copy_share(self):
        txt = self._share_text()
        self.root.clipboard_clear()
        self.root.clipboard_append(txt)
        messagebox.showinfo("MindMirror", "✅ " + ("分享文案已复制" if self.lang == "zh" else "Share text copied!"))

    def _export_report(self):
        p = self._persona()
        dim_names = self._t("dim_names")
        MAXD = 24
        out = ("MindMirror 人格镜像 · 报告\n" if self.lang == "zh" else "MindMirror Soul Mirror · Report\n")
        out += ("人格：" if self.lang == "zh" else "Type: ") + p["name"] + (f" ({p['egg'][0]})" if p["egg"] else "") + "\n"
        out += f"{self._t('total_score')}: {p['total']}/144（{round(p['total']/144*100)}%）\n" + "=" * 32 + "\n"
        for i in range(6):
            raw = self.scores[i]; norm = round(raw/MAXD*100)
            lv = "强" if norm >= 70 else "中" if norm >= 40 else "弱"
            desc = (DIMS[i]["high"][0] if norm >= 70 else DIMS[i]["mid"][0] if norm >= 40 else DIMS[i]["low"][0]) if self.lang == "zh" \
                else (DIMS[i]["high"][1] if norm >= 70 else DIMS[i]["mid"][1] if norm >= 40 else DIMS[i]["low"][1])
            out += f"{dim_names[i]} {raw}/{MAXD} ({norm}%) [{lv}]\n{desc}\n\n"
        out += "\n—— " + (self._t("summary_line2")) + " ——\n" + ("测测你：" if self.lang == "zh" else "Take it: ") + "github.com/podcatcher962/MindMirror"
        path = filedialog.asksaveasfilename(defaultextension=".txt", initialfile="MindMirror_report.txt",
            filetypes=[("Text", "*.txt")], title="Export Report")
        if not path: return
        try:
            with open(path, "w", encoding="utf-8") as f: f.write(out)
            messagebox.showinfo("MindMirror", "✅ " + ("报告已导出" if self.lang == "zh" else "Report exported!"))
        except Exception as e:
            messagebox.showerror("MindMirror", str(e))

    def _hist_text(self):
        h = load_hist()
        if len(h) < 2: return None
        prev = h[1]
        dim_names = self._t("dim_names")
        lines = [f"{self._t('hist_title')}", f"{'📜 上次的你：' if self.lang=='zh' else '📜 Last time: '}{prev['n']}　{prev['total']}/144 ({prev['pct']}%)"]
        changed = False
        for i in range(6):
            dv = round(self.scores[i]/24*100) - round(prev["s"][i]/24*100)
            if abs(dv) >= 10:
                changed = True
                arrow = "▲ +" if dv > 0 else "▼ "
                lines.append(f"· {dim_names[i]} {arrow}{dv}%")
        if not changed:
            lines.append("· " + self._t("no_hist"))
        return "\n".join(lines)

    def _radar(self, parent):
        cv = tk.Canvas(parent, width=210, height=210, bg="#1A1A2E", highlightthickness=0)
        cx, cy, R = 105, 105, 62
        import math
        ang = math.pi / 2
        for lv in range(1, 5):
            rr = R * lv / 4
            pts = [(cx + rr*math.cos(ang + i*math.pi/3), cy - rr*math.sin(ang + i*math.pi/3)) for i in range(6)]
            cv.create_polygon(pts, outline="#404070", fill="")
        for i in range(6):
            a = ang + i*math.pi/3
            cv.create_line(cx, cy, cx + R*math.cos(a), cy - R*math.sin(a), fill="#404070")
        pts = []
        for i in range(6):
            v = self.scores[i] / 24 * R
            a = ang + i*math.pi/3
            pts.append((cx + v*math.cos(a), cy - v*math.sin(a)))
        cv.create_polygon(pts, outline=self.accent, fill="#7C4DFF", stipple="gray50")
        dim_names = self._t("dim_names")
        for i in range(6):
            a = ang + i*math.pi/3
            lx, ly = cx + (R+22)*math.cos(a), cy - (R+22)*math.sin(a)
            cv.create_text(lx, ly, text=dim_names[i], fill="#8888AA", font=('Microsoft YaHei UI', 8))
        return cv

    def _show_result(self):
        self.quiz.pack_forget(); self.result.pack(fill=tk.BOTH, expand=True)
        for w in self.result.winfo_children():
            if w != self.result_title_lbl: w.destroy()
        self.result_title_lbl.config(text=self._t("result_title"))

        cv = tk.Canvas(self.result, bg=self.card, highlightthickness=0)
        sv = tk.Scrollbar(self.result, orient=tk.VERTICAL, command=cv.yview)
        sf = tk.Frame(cv, bg=self.card)
        sf.bind("<Configure>", lambda e: cv.configure(scrollregion=cv.bbox("all")))
        cv.create_window((0,0), window=sf, anchor="nw")
        cv.configure(yscrollcommand=sv.set)
        cv.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=8)
        sv.pack(side=tk.RIGHT, fill=tk.Y)

        # 人格卡片
        p = self._persona()
        pf = tk.Frame(sf, bg="#303055")
        pf.pack(fill=tk.X, pady=(0,12), padx=8)
        tk.Label(pf, text=p["name"], font=('Microsoft YaHei UI', 16, 'bold'), bg="#303055", fg=self.accent
            ).pack(pady=(10,2))
        tk.Label(pf, text=p["desc"], font=('Microsoft YaHei UI', 9), bg="#303055", fg="#8888AA",
            wraplength=500, justify=tk.CENTER).pack(padx=12, pady=(0,4))
        if p["egg"]:
            tk.Label(pf, text=p["egg"][0] if self.lang == "zh" else p["egg"][1], font=('Microsoft YaHei UI', 11, 'bold'),
                bg="#303055", fg="#FFD54F").pack(pady=(6,0))
            tk.Label(pf, text=p["egg"][2] if self.lang == "zh" else p["egg"][3], font=('Microsoft YaHei UI', 8),
                bg="#303055", fg="#8888AA", wraplength=500, justify=tk.CENTER).pack(padx=12, pady=(0,10))

        # Total score
        total = p["total"]
        MAX_SCORE = 144  # 8 Q × 6 D × 3 pts
        tf = tk.Frame(sf, bg="#303055")
        tf.pack(fill=tk.X, pady=(0,10), padx=8)
        tk.Label(tf, text=f"{self._t('total_score')}: {total} / {MAX_SCORE}", font=('Microsoft YaHei UI', 13, 'bold'),
            bg="#303055", fg="#FFF").pack(side=tk.LEFT, padx=16, pady=8)
        pct = total / MAX_SCORE * 100
        tk.Label(tf, text=f"{pct:.0f}%", font=('Consolas', 13, 'bold'), bg="#303055", fg=self.accent
            ).pack(side=tk.RIGHT, padx=16, pady=8)
        tbar = tk.Frame(sf, bg="#404070", height=10)
        tbar.pack(fill=tk.X, padx=8, pady=(0,6))
        tbar.pack_propagate(False)
        tfill = tk.Frame(tbar, bg="#00E676" if pct >= 70 else self.accent if pct >= 40 else "#FF5252", height=10)
        tfill.place(relwidth=pct/100, relheight=1)

        # 雷达图
        rf = tk.Frame(sf, bg="#1A1A2E")
        rf.pack(fill=tk.X, padx=8, pady=(0,8))
        self._radar(rf).pack(pady=6)

        dim_names = self._t("dim_names")
        for i in range(6):
            raw = self.scores[i]
            MAX_DIM = 24  # 8 Q × 3 pts
            norm = round(raw / MAX_DIM * 100)
            dim = DIMS[i]
            if norm >= 70: desc = dim["high"][0] if self.lang == "zh" else dim["high"][1]
            elif norm >= 40: desc = dim["mid"][0] if self.lang == "zh" else dim["mid"][1]
            else: desc = dim["low"][0] if self.lang == "zh" else dim["low"][1]

            row = tk.Frame(sf, bg=self.card)
            row.pack(fill=tk.X, pady=(6,2), padx=8)
            score_text = f"{raw}/{MAX_DIM} ({norm}%)"
            tk.Label(row, text=dim_names[i], font=('Microsoft YaHei UI', 11, 'bold'), bg=self.card, fg="#CCCCDD",
                anchor='w').pack(side=tk.LEFT, padx=(4,6))
            bb = tk.Frame(row, bg="#404070", height=13)
            bb.pack(side=tk.LEFT, fill=tk.X, expand=True)
            bb.pack_propagate(False)
            color = "#00E676" if norm >= 70 else self.accent if norm >= 40 else "#FF5252"
            bf = tk.Frame(bb, bg=color, height=13)
            bf.place(relwidth=norm/100, relheight=1)
            tk.Label(row, text=score_text, font=('Consolas', 10, 'bold'), bg=self.card, fg=color, width=14
                ).pack(side=tk.LEFT, padx=6)

            # Description
            dr = tk.Frame(sf, bg=self.card)
            dr.pack(fill=tk.X, pady=(1,6), padx=8)
            desc_lbl = tk.Label(dr, text=desc, font=('Microsoft YaHei UI', 9), bg=self.card, fg="#8888AA",
                wraplength=540, justify=tk.LEFT)
            desc_lbl.pack(anchor='w', padx=(12,0))

        # 历史对比
        ht = self._hist_text()
        if ht:
            hf = tk.Frame(sf, bg="#1A1A2E")
            hf.pack(fill=tk.X, padx=8, pady=(4,10))
            tk.Label(hf, text=ht, font=('Microsoft YaHei UI', 9), bg="#1A1A2E", fg="#8888AA",
                justify=tk.LEFT, anchor='w').pack(anchor='w', padx=12, pady=8)

        tk.Label(sf, text="", font=('Microsoft YaHei UI', 1), bg=self.card).pack()
        tk.Label(sf, text=self._t("summary_line1"), font=('Microsoft YaHei UI', 10, 'bold'),
            bg=self.card, fg="#AAAACC", wraplength=520, justify=tk.CENTER).pack(pady=(10,2))
        tk.Label(sf, text=self._t("summary_line2"), font=('Microsoft YaHei UI', 10),
            bg=self.card, fg="#8888AA", wraplength=520, justify=tk.CENTER).pack(pady=(0,8))

        # 分享/导出按钮行
        br = tk.Frame(sf, bg=self.card)
        br.pack(fill=tk.X, padx=8, pady=(4,8))
        tk.Button(br, text=self._t("share"), font=('Microsoft YaHei UI', 10, 'bold'),
            bg="#303055", fg="#E0E0E0", relief=tk.FLAT, cursor="hand2", command=self._copy_share, padx=8, pady=7
            ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0,4))
        tk.Button(br, text=self._t("export"), font=('Microsoft YaHei UI', 10, 'bold'),
            bg="#303055", fg="#E0E0E0", relief=tk.FLAT, cursor="hand2", command=self._export_report, padx=8, pady=7
            ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(4,0))

        tk.Button(sf, text=self._t("restart"), font=('Microsoft YaHei UI', 11, 'bold'),
            bg=self.accent, fg="white", relief=tk.FLAT, cursor="hand2", command=self._restart, padx=24, pady=8
            ).pack(pady=(6,16))

        # 保存历史
        try:
            save_hist({"t": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), "n": p["name"],
                       "total": total, "pct": round(pct), "s": self.scores[:]})
        except Exception:
            pass

    def _restart(self):
        self.result.pack_forget(); self.quiz.pack_forget(); self.home.pack(fill=tk.BOTH, expand=True)

    def _toggle_lang(self):
        self.lang = "en" if self.lang == "zh" else "zh"
        self.root.title(self._t("title")); self.title_lbl.config(text=self._t("title"))
        self.lang_btn.config(text="EN/中" if self.lang == "zh" else "中/EN")
        self.welcome_lbl.config(text="MindMirror · 人格镜像" if self.lang == "zh" else "MindMirror · Soul Mirror")
        self.sub_lbl.config(text="8题·8选项·6维画像·直指人心" if self.lang == "zh" else "8Q·8Opts·6D Portrait·Honest")
        self.start_btn.config(text=self._t("start"))
        self._build_menu()

if __name__ == "__main__":
    MindMirror()

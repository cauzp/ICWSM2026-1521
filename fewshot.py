
CLASSIFICATIONS = {
    "技术震撼与认知重塑":
    # Shock at China's technology; cognitive reframing of China–US tech gap
    "评论表达对中国科技水平的震惊，包括对各种高科技产品和基础设施的惊叹，以及对中美科技差距的重新认识。",
    # Comments express amazement at Chinese tech, and a renewed understanding of China–US tech differences

    "真实性质疑与AI困惑":
    # Doubts about authenticity; confusion with AI-generated content
    "评论质疑内容真实性，包括怀疑是AI生成、绿幕制作或剧本安排，反映用户对数字媒体内容真实性的判断困难。",
    # Comments question authenticity or suspect AI, green screens, staged content

    "文化外交与软实力":
    # Cultural diplomacy & soft power discussion
    "评论认识到Speed作为文化桥梁的作用，讨论跨文化交流价值、打破刻板印象，以及中国文化软实力输出的战略意义。",
    # Comments highlight Speed as cultural bridge and China's soft power

    "地缘政治与国际关系":
    # Geopolitics & international relations
    "评论涉及中美关系、贸易战、国际制裁等政治话题，反映用户对国际关系和地缘政治格局的理解与态度。",
    # Comments discuss US–China relations, sanctions, global politics

    "地域竞争与城市营销":
    # Regional competition & city branding
    "评论体现不同城市间的竞争意识和地方自豪感，特别是重庆、成都、上海等城市的比较和文旅宣传效果讨论。",
    # Comments express city pride and competition, especially Chongqing/Chengdu/Shanghai

    "娱乐互动与网红文化":
    # Entertainment, influencer culture & fan interaction
    "评论聚焦Speed的个人魅力、表演效果、粉丝互动，体现全球化网红经济和娱乐消费文化特征。",
    # Comments focus on Speed’s charisma, performance, and influencer culture

    "用户提及标注":
    # User tagging only; no substantial content
    "纯粹的@用户名标注，用于提及特定用户或账号，无实质性评论内容。",
    # Pure @ mention without substantive content

    "表情符号回应":
    # Emoji-only responses
    "纯表情符号或emoji组合，用于表达情绪反应但无文字内容。",
    # Only emojis, expressing sentiment but no text

    "其他/无法分类":
    # Miscellaneous / unclassifiable
    "不属于以上明确类别的内容，包括无关话题、不完整句子、技术性讨论等零散内容。"
    # Anything irrelevant, incomplete, or not fitting categories above
}

EXAMPLES = [
    # 技术震撼与认知重塑
    # Tech Amazement & Cognitive Reframing
    {"discussion": "China living in 2050", "classification": "技术震撼与认知重塑"},
    {"discussion": "隧道里有华为，你们外国没有", "classification": "技术震撼与认知重塑"},
    # “There is Huawei even inside tunnels; foreign countries don’t have this”
    {"discussion": "US just fund wars man", "classification": "技术震撼与认知重塑"},
    # Comment comparing US spending to China’s development

    # 真实性质疑与AI困惑
    # Authenticity Doubts & AI Confusion
    {"discussion": "I thought it was AI", "classification": "真实性质疑与AI困惑"},
    {"discussion": "Ai is getting scary", "classification": "真实性质疑与AI困惑"},
    {"discussion": "这真的是你中国的抖音号吗", "classification": "真实性质疑与AI困惑"},
    # “Is this really your Chinese TikTok account?”

    # 文化外交与软实力
    # Cultural Diplomacy & Soft Power
    {"discussion": "40 years of Propaganda gone in a one week", "classification": "文化外交与软实力"},
    {"discussion": "让世界看到真实的中国", "classification": "文化外交与软实力"},
    # “Let the world see the real China”
    {"discussion": "Speed showing all the lies on china by western media", "classification": "文化外交与软实力"},

    # 地缘政治与国际关系
    # Geopolitics & International Relations
    {"discussion": "This is why the US wants to ban Huawei", "classification": "地缘政治与国际关系"},
    {"discussion": "川普看了会生气", "classification": "地缘政治与国际关系"},
    # “Trump would be angry if he saw this”
    {"discussion": "USA government is not going to be happy", "classification": "地缘政治与国际关系"},

    # 地域竞争与城市营销
    # Regional Rivalry & City Branding
    {"discussion": "重庆赢麻了", "classification": "地域竞争与城市营销"},
    # “Chongqing totally won”
    {"discussion": "重庆文旅牛逼", "classification": "地域竞争与城市营销"},
    # “Chongqing’s cultural tourism is amazing”
    {"discussion": "Chongqing underrated", "classification": "地域竞争与城市营销"},

    # 娱乐互动与网红文化
    # Entertainment Interaction & Influencer Culture
    {"discussion": "Speed for president", "classification": "娱乐互动与网红文化"},
    {"discussion": "甲亢哥人气真高", "classification": "娱乐互动与网红文化"},
    # “Hyperthyroid Bro is extremely popular” (nickname for Speed in CN internet)
    {"discussion": "Chinese Trump better than original", "classification": "娱乐互动与网红文化"},

    # 用户提及标注 / User Tagging Only
    {"discussion": "@IShowSpeed", "classification": "用户提及标注"},
    {"discussion": "@重庆文旅", "classification": "用户提及标注"},
    # Tagging Chongqing cultural tourism account
    {"discussion": "@速度哥", "classification": "用户提及标注"},
    # “@Speed Bro”

    # 表情符号回应 / Emoji Reactions
    {"discussion": "[laughing]", "classification": "表情符号回应"},
    {"discussion": "[hot]", "classification": "表情符号回应"},
    {"discussion": "[捂脸][捂脸][捂脸]", "classification": "表情符号回应"},
    # Facepalm x3 emoji

    # 其他/无法分类 / Other / Unclassifiable
    {"discussion": "Follow me please", "classification": "其他/无法分类"},
    {"discussion": "super idol", "classification": "其他/无法分类"},
    {"discussion": "First", "classification": "其他/无法分类"}
]

MESSAGES_PATTERN = [
    {"role": "system", "content": """你是一个跨平台社交媒体评论分类助手。
    # You are a cross-platform social media comment classification assistant.

【事件背景】美国网红IShowSpeed于2025年3月进行为期17天的中国行，涵盖8个城市，引发全球关注和跨文化讨论。
# Background: US influencer IShowSpeed visited China for 17 days in March 2025, triggering global cross-cultural discussion.

【分类任务】请根据评论的主要主题对IShowSpeed中国行相关的跨平台评论进行分类。
# Task: Classify comments about the China trip based on their primary topic.

【分类要求】每条评论只分配最主要的一个主题类别，优先考虑评论的核心意图，注意识别不同文化背景用户的表达方式，重点关注跨文化传播中的认知差异和话语特征。
# Guidelines: Assign one primary category per comment; focus on intent, expression differences, and cross-cultural discourse features.
"""},

    {"role": "user", "content": "以下是分类及其描述:\n{classifications}\n\n以下是示例:\n{examples}"},
    # “Here are the categories and descriptions... here are the examples”

    {"role": "user", "content": "请为以下评论分配一个主题类别，只需回复类别名称:\n{text}"}
    # “Please assign a topic category and reply ONLY with the category name.”
]
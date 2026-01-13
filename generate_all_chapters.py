# 批量生成所有章节，使用正确的结构

chapters_data = {
    2: {
        "title": "Zip2的成功与X.com的诞生",
        "subtitle": "1999年·硅谷·28岁",
        "scene1_desc": "1999年，Compaq以3.07亿美元收购了Zip2。你获得了2200万美元。\n\n你站在银行，看着账户里的数字，内心无比激动。但你知道，这只是开始。\n\n你有一个更大的想法：<strong style='color: #00a8e8;'>X.com</strong>，一个在线银行，未来的金融革命。",
        "choice1_A": {"label": "全部投入X.com", "desc": "把所有钱投入新项目！", "attrs": {"risk": 5, "business": 3, "score": 30}},
        "choice1_B": {"label": "保守投资", "desc": "留一半做备用，稳妥一些", "attrs": {"business": 2, "score": 15}},
        "choice1_C": {"label": "享受生活", "desc": "先休息一下，买豪宅豪车", "attrs": {"influence": 1, "score": 5}},
        "scene2_desc": "X.com迅速发展，但竞争对手Confinity（后来的PayPal）也很强大。\n\n你们决定合并，但谁来当CEO？",
        "choice2_A": {"label": "坚持自己当CEO", "desc": "我创立的公司，我必须掌控！", "attrs": {"influence": 2, "score": 10}},
        "choice2_B": {"label": "接受Peter Thiel", "desc": "让更有经验的人来领导", "attrs": {"business": 3, "score": 20}},
        "choice2_C": {"label": "共同管理", "desc": "我们可以一起领导公司", "attrs": {"influence": 1, "score": 8}},
        "next_chapter": 3
    },
    3: {
        "title": "PayPal的权力斗争",
        "subtitle": "2000年·硅谷·29岁",
        "scene1_desc": "X.com和Confinity合并后，公司改名为PayPal。但董事会对你的领导风格有意见。\n\n你在度蜜月时，董事会投票罢免了你的CEO职位，Peter Thiel接任。\n\n你震惊、愤怒，但仍然是最大股东。",
        "choice1_A": {"label": "愤怒离开", "desc": "我不能接受这种背叛！卖掉股份离开！", "attrs": {"risk": -2, "score": 5}},
        "choice1_B": {"label": "接受现实", "desc": "保留股份，等待IPO", "attrs": {"business": 4, "score": 25}},
        "choice1_C": {"label": "争取复位", "desc": "发动股东，争取重新当CEO", "attrs": {"influence": 2, "score": 12}},
        "scene2_desc": "2002年，eBay以15亿美元收购PayPal。你获得了1.8亿美元。\n\n现在你有足够的资金去追求真正的梦想了。",
        "choice2_A": {"label": "投资SpaceX", "desc": "去火星！这是人类的未来！", "attrs": {"tech": 3, "risk": 4, "score": 35}},
        "choice2_B": {"label": "投资Tesla", "desc": "电动车将改变世界！", "attrs": {"tech": 2, "business": 3, "score": 30}},
        "choice2_C": {"label": "两个都投", "desc": "为什么不能同时做？", "attrs": {"tech": 4, "risk": 5, "score": 45}},
        "next_chapter": 4
    },
    4: {
        "title": "SpaceX的疯狂赌注",
        "subtitle": "2002-2008年·SpaceX总部·31-37岁",
        "scene1_desc": "你创立了SpaceX，目标是降低太空运输成本，最终实现火星殖民。\n\n但前三次发射全部失败。你已经投入了1亿美元，只剩下最后一次机会。\n\n如果第四次失败，SpaceX就会破产。",
        "choice1_A": {"label": "坚持第四次发射", "desc": "全力以赴，这是最后的机会！", "attrs": {"risk": 5, "tech": 4, "score": 50}},
        "choice1_B": {"label": "寻求投资", "desc": "找投资人，分担风险", "attrs": {"business": 3, "score": 25}},
        "choice1_C": {"label": "放弃SpaceX", "desc": "止损，专注Tesla", "attrs": {"risk": -3, "score": 10}},
        "scene2_desc": "2008年9月28日，Falcon 1第四次发射成功！SpaceX成为第一家将液体燃料火箭送入轨道的私营公司。\n\nNASA随后与你签订了16亿美元的合同。",
        "choice2_A": {"label": "继续冒险", "desc": "开发更大的Falcon 9！", "attrs": {"tech": 3, "risk": 3, "score": 35}},
        "choice2_B": {"label": "稳健发展", "desc": "先完成NASA合同，稳扎稳打", "attrs": {"business": 3, "score": 30}},
        "choice2_C": {"label": "火星计划", "desc": "立即开始火星飞船的研发！", "attrs": {"tech": 5, "risk": 5, "score": 45}},
        "next_chapter": 5
    },
    5: {
        "title": "2008：生死存亡的圣诞节",
        "subtitle": "2008年12月·硅谷·37岁",
        "scene1_desc": "2008年金融危机，你的两家公司都濒临破产。\n\nSpaceX需要资金继续运营，Tesla也需要紧急融资。\n\n你只有足够的钱救一家公司。这是你人生中最艰难的选择。",
        "choice1_A": {"label": "救SpaceX", "desc": "太空探索是人类的未来！", "attrs": {"tech": 3, "risk": 4, "score": 30}},
        "choice1_B": {"label": "救Tesla", "desc": "电动车更现实，更容易成功！", "attrs": {"business": 3, "score": 30}},
        "choice1_C": {"label": "两家都救", "desc": "借钱、找投资，无论如何都要救！", "attrs": {"risk": 5, "influence": 4, "score": 50}},
        "scene2_desc": "圣诞节前夕，NASA宣布与SpaceX签订16亿美元合同，Tesla也获得了紧急融资。\n\n你在最后一刻拯救了两家公司。",
        "choice2_A": {"label": "加速发展", "desc": "趁势而上，快速扩张！", "attrs": {"business": 4, "risk": 3, "score": 35}},
        "choice2_B": {"label": "谨慎前行", "desc": "先稳定，再发展", "attrs": {"business": 3, "score": 25}},
        "choice2_C": {"label": "开启新项目", "desc": "开始研发SolarCity！", "attrs": {"tech": 3, "risk": 3, "score": 30}},
        "next_chapter": 6
    },
    6: {
        "title": "SolarCity的争议收购",
        "subtitle": "2016年·Tesla总部·45岁",
        "scene1_desc": "Tesla已经成功上市，Model S大获成功。\n\n你的表弟经营的SolarCity陷入财务困境。你提议Tesla以26亿美元收购SolarCity。\n\n股东和媒体质疑这是利益输送，因为你是两家公司的最大股东。",
        "choice1_A": {"label": "坚持收购", "desc": "这是能源整合的关键一步！", "attrs": {"business": 4, "influence": 3, "score": 35}},
        "choice1_B": {"label": "放弃收购", "desc": "避免争议，专注Tesla", "attrs": {"business": 2, "score": 15}},
        "choice1_C": {"label": "降低价格", "desc": "以更低的价格收购，减少争议", "attrs": {"business": 3, "score": 25}},
        "scene2_desc": "收购完成后，Tesla成为一家综合能源公司。Solar Roof和Powerwall成为新的增长点。",
        "choice2_A": {"label": "全力推广", "desc": "大规模营销Solar Roof！", "attrs": {"business": 3, "influence": 2, "score": 30}},
        "choice2_B": {"label": "专注电动车", "desc": "Solar业务慢慢发展，重点还是车", "attrs": {"business": 2, "score": 20}},
        "choice2_C": {"label": "整合创新", "desc": "开发车-房-储能一体化方案", "attrs": {"tech": 4, "business": 3, "score": 40}},
        "next_chapter": 7
    },
    7: {
        "title": "Twitter的豪赌",
        "subtitle": "2022年·全球瞩目·51岁",
        "scene1_desc": "你已经是世界首富，Tesla市值超过1万亿美元，SpaceX估值超过1000亿美元。\n\n你提出以440亿美元收购Twitter，声称要捍卫言论自由。\n\n但很快你后悔了，试图取消交易，最终被法院强制完成收购。",
        "choice1_A": {"label": "完成收购", "desc": "既然无法逃避，就全力改造Twitter！", "attrs": {"influence": 5, "risk": 5, "score": 45}},
        "choice1_B": {"label": "最小化损失", "desc": "完成收购后立即寻找买家", "attrs": {"business": 2, "score": 15}},
        "choice1_C": {"label": "继续抗争", "desc": "上诉到底，拒绝完成交易", "attrs": {"influence": 2, "score": 10}},
        "scene2_desc": "你完成了收购，大规模裁员，改名为X，推出付费验证等新功能。\n\n广告商纷纷撤离，公司估值暴跌，但你坚持自己的愿景。",
        "choice2_A": {"label": "坚持改革", "desc": "继续推进X的转型，不在乎短期损失", "attrs": {"influence": 4, "risk": 4, "score": 40}},
        "choice2_B": {"label": "妥协调整", "desc": "恢复部分旧政策，挽回广告商", "attrs": {"business": 3, "score": 25}},
        "choice2_C": {"label": "全新愿景", "desc": "将X打造成超级应用，整合支付、社交、新闻", "attrs": {"tech": 5, "business": 4, "influence": 5, "score": 55}},
        "next_chapter": "ending"
    }
}

def generate_chapter(num, data):
    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>重生之我是埃隆·马斯克</title>
    <link rel="stylesheet" href="../css/game.css">
    <script src="../js/scroll-top.js"></script>
</head>
<body>
    <div class="game-container">
        <div class="chapter-header">第{num}章</div>
        <h1 class="chapter-title">{data["title"]}</h1>
        <div class="chapter-subtitle">{data["subtitle"]}</div>
        
        <div class="scene-card">
            <div class="dialogue">
                <div class="narrator">{data["scene1_desc"]}</div>
            </div>
            
            <div class="choices" id="choice1">
                <div class="choices-title">你的选择</div>
'''
    
    for choice_key in ['A', 'B', 'C']:
        choice = data[f"choice1_{choice_key}"]
        html += f'''                
                <button class="choice-btn" onclick="makeChoice1('{choice_key}')">
                    <span class="choice-label">{choice_key}. 【{choice["label"]}】</span>
                    {choice["desc"]}
                </button>
'''
    
    html += '''            </div>
        </div>
    </div>
    
    <script src="../js/loading.js"></script>
    <script src="../js/game.js"></script>
    <script>
        function makeChoice1(choice) {
            const choicesDiv = document.getElementById('choice1');
            
'''
    
    for choice_key in ['A', 'B', 'C']:
        choice = data[f"choice1_{choice_key}"]
        attrs_str = ", ".join([f"{k}: {v}" for k, v in choice["attrs"].items()])
        html += f'''            if (choice === '{choice_key}') {{
                game.recordChoice({num}, '{choice_key}', '{choice["label"]}', {{
                    {attrs_str}
                }});
                
                choicesDiv.innerHTML = `
                    <div class="result-hint positive">
                        <div class="result-text">✅ {choice["label"]}</div>
                        <div class="result-effect">{" | ".join([f"{k} +{v}" if v > 0 else f"{k} {v}" for k, v in choice["attrs"].items()])}</div>
                        <button class="continue-btn" onclick="showScene2()">继续 →</button>
                    </div>
                `;
            }} else '''
    
    html = html.rstrip(" else ")
    
    html += f'''
        }}
        
        function showScene2() {{
            const container = document.querySelector('.game-container');
            container.innerHTML = `
                <div class="chapter-header">第{num}章 - 第二幕</div>
                <h1 class="chapter-title">{data["title"]}</h1>
                <div class="chapter-subtitle">{data["subtitle"]}</div>
                
                <div class="scene-card">
                    <div class="dialogue">
                        <div class="narrator">{data["scene2_desc"]}</div>
                    </div>
                    
                    <div class="choices" id="choice2">
                        <div class="choices-title">你的选择</div>
'''
    
    for choice_key in ['A', 'B', 'C']:
        choice = data[f"choice2_{choice_key}"]
        html += f'''                        
                        <button class="choice-btn" onclick="makeChoice2('{choice_key}')">
                            <span class="choice-label">{choice_key}. 【{choice["label"]}】</span>
                            {choice["desc"]}
                        </button>
'''
    
    html += '''                    </div>
                </div>
            `;
        }
        
        function makeChoice2(choice) {
            const choicesDiv = document.getElementById('choice2');
            
'''
    
    next_file = f"chapter{data['next_chapter']}.html" if isinstance(data['next_chapter'], int) else f"{data['next_chapter']}.html"
    
    for choice_key in ['A', 'B', 'C']:
        choice = data[f"choice2_{choice_key}"]
        attrs_str = ", ".join([f"{k}: {v}" for k, v in choice["attrs"].items()])
        html += f'''            if (choice === '{choice_key}') {{
                game.recordChoice({num}, '{choice_key}', '{choice["label"]}', {{
                    {attrs_str}
                }});
                
                choicesDiv.innerHTML = `
                    <div class="result-hint positive">
                        <div class="result-text">✅ {choice["label"]}</div>
                        <div class="result-effect">{" | ".join([f"{k} +{v}" if v > 0 else f"{k} {v}" for k, v in choice["attrs"].items()])}</div>
                        <button class="continue-btn" onclick="LoadingManager.showAndNavigate('{next_file}', 800);">继续前往下一章 →</button>
                    </div>
                `;
            }} else '''
    
    html = html.rstrip(" else ")
    
    html += '''
        }
    </script>
</body>
</html>
'''
    
    return html

# 生成所有章节
for num, data in chapters_data.items():
    html = generate_chapter(num, data)
    with open(f'chapters/chapter{num}.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Chapter {num} generated!")

print("All chapters generated successfully!")

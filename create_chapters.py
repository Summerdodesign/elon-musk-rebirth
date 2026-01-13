#!/usr/bin/env python3
# -*- coding: utf-8 -*-

chapters_data = {
    2: {
        'title': 'Zip2的成功与X.com的诞生',
        'time': '1999年 · 硅谷 · 28岁',
        'progress': 28,
        'content': '''
            <div class="narrator">
                1999年，康柏电脑公司以超过3亿美元收购了Zip2。你获得了2200万美元。
            </div>

            <p>28岁，财务自由。银行账户里躺着2200万美元。</p>

            <p>朋友们劝你享受生活："马斯克，你已经成功了！买辆跑车，环游世界，享受人生吧！"</p>

            <p>但你的脑海中已经有了下一个计划：<strong style="color: #00a8e8;">X.com</strong>，一个革命性的在线银行。</p>

            <p><strong style="color: #e82127;">"互联网将成为人类的主要金融仓库。"</strong> 你坚信这一点。</p>

            <div class="narrator">
                但这意味着要把所有的钱再次投入一个未知的领域...
            </div>
        ''',
        'choices': [
            {
                'id': 'A',
                'label': '【继续创业】',
                'text': '将全部资金投入X.com在线银行！真正的创业者不会停下脚步！',
                'effects': {'business': 3, 'risk': 4, 'score': 30},
                'result': '✅ 你选择了继续创业！',
                'detail': '你将2200万美元全部投入X.com。所有人都说你疯了，但你相信自己的判断。'
            },
            {
                'id': 'B',
                'label': '【投资理财】',
                'text': '拿出一半投资其他公司，一半创业。分散风险才是明智之举。',
                'effects': {'business': 2, 'risk': 2, 'score': 15},
                'result': '你选择了保守策略',
                'detail': '你保留了一半资金作为保险。虽然安全，但限制了发展速度。'
            },
            {
                'id': 'C',
                'label': '【享受生活】',
                'text': '先休息一年，环游世界。人生不只有工作！',
                'effects': {'influence': 1, 'score': 5},
                'result': '⚠️ 你错过了最佳时机',
                'detail': '一年后你回来时，互联网金融的窗口期已经关闭了大半...'
            }
        ]
    },
    3: {
        'title': 'PayPal的权力斗争',
        'time': '2000年 · 硅谷 · 29岁',
        'progress': 42,
        'content': '''
            <div class="narrator">
                2000年，X.com与Confinity合并，形成了PayPal。但董事会内部暗流涌动...
            </div>

            <p>Peter Thiel和其他董事对你的管理风格有异议。他们认为你太激进，决策太快。</p>

            <p>更糟的是，你正在度蜜月时，接到了一个电话：</p>

            <p><strong style="color: #e82127;">"埃隆，董事会投票罢免了你的CEO职位。Peter Thiel将接任。"</strong></p>

            <div class="narrator">
                你的第一反应是愤怒。这是背叛！但冷静下来后，你意识到必须做出选择...
            </div>
        ''',
        'choices': [
            {
                'id': 'A',
                'label': '【立即回国】',
                'text': '放弃蜜月，回去争夺权力！我不能就这样被赶走！',
                'effects': {'risk': 2, 'influence': -2, 'score': 5},
                'result': '⚠️ 你的强硬态度适得其反',
                'detail': '你的反抗让董事会更加坚定。你失去了更多支持...'
            },
            {
                'id': 'B',
                'label': '【接受现实】',
                'text': '继续度蜜月，保留股份。有时候，退一步是为了更大的成功。',
                'effects': {'business': 3, 'risk': 2, 'score': 25},
                'result': '✅ 你做出了明智的选择！',
                'detail': '2002年，PayPal以15亿美元被eBay收购。你获得了1.65亿美元！'
            },
            {
                'id': 'C',
                'label': '【愤怒退出】',
                'text': '卖掉所有股份，愤然离开！我不需要这些背叛者！',
                'effects': {'score': 0},
                'result': '💀 Game Over',
                'detail': '冲动的决定让你失去了1.65亿美元的财富。没有这笔钱，你无法创立SpaceX和投资Tesla...'
            }
        ]
    },
    4: {
        'title': 'SpaceX的疯狂赌注',
        'time': '2002年 · 洛杉矶 · 31岁',
        'progress': 56,
        'content': '''
            <div class="narrator">
                2002年，你用PayPal的收益创立了SpaceX。所有人都说你疯了。
            </div>

            <p>"私人公司做火箭？这是烧钱的无底洞！"</p>

            <p>"马斯克，你应该投资房地产或者科技股，而不是火箭！"</p>

            <p>但你从小就梦想着太空探索。你相信人类必须成为多行星物种，才能确保文明的延续。</p>

            <p><strong style="color: #00a8e8;">"我想死在火星上。只是不要在撞击时死去。"</strong></p>

            <div class="narrator">
                前三次火箭发射全部失败。1亿美元几乎烧光。团队士气低落，投资人要求你放弃...
            </div>

            <p>只剩下最后一次机会了。</p>
        ''',
        'choices': [
            {
                'id': 'A',
                'label': '【坚持到底】',
                'text': '用最后的钱进行第四次发射！成功或者破产，没有第三条路！',
                'effects': {'tech': 4, 'risk': 5, 'score': 30},
                'result': '✅ 第四次发射成功了！',
                'detail': '2008年9月28日，Falcon 1成功进入轨道！SpaceX成为第一家成功发射液体燃料火箭的私人公司！'
            },
            {
                'id': 'B',
                'label': '【寻求融资】',
                'text': '向投资人妥协，稀释股权换取资金。活下来最重要。',
                'effects': {'business': 2, 'risk': 2, 'score': 15},
                'result': '你保住了公司',
                'detail': '虽然失去了部分控制权，但SpaceX活了下来。'
            },
            {
                'id': 'C',
                'label': '【战略撤退】',
                'text': '暂停发射，重新设计火箭。不能再失败了。',
                'effects': {'tech': 2, 'score': 10},
                'result': '你选择了谨慎',
                'detail': '但时间就是金钱。竞争对手正在追赶...'
            }
        ]
    },
    5: {
        'title': '生死存亡的圣诞节',
        'time': '2008年12月 · 金融危机 · 37岁',
        'progress': 70,
        'content': '''
            <div class="narrator">
                2008年12月，全球金融危机。Tesla和SpaceX同时面临破产。
            </div>

            <p>Tesla的Model S还在开发中，资金链断裂。SpaceX虽然成功发射了Falcon 1，但需要更多资金继续运营。</p>

            <p>你的银行账户里只剩下最后的钱——只够救一家公司。</p>

            <p><strong style="color: #e82127;">"埃隆，你必须做出选择。救Tesla还是SpaceX？"</strong></p>

            <div class="narrator">
                这是你人生中最艰难的决定。两个都是你的梦想，但你只能选择一个...
            </div>

            <p>或者...</p>
        ''',
        'choices': [
            {
                'id': 'A',
                'label': '【两家都救】',
                'text': '将最后的钱平分给两家公司！我拒绝放弃任何一个梦想！',
                'effects': {'risk': 5, 'business': 3, 'score': 30},
                'result': '✅ 圣诞奇迹！',
                'detail': '12月23日，NASA宣布给SpaceX 16亿美元合同！同一天，Tesla获得最后一轮融资！两家公司都得救了！'
            },
            {
                'id': 'B',
                'label': '【救Tesla】',
                'text': '电动车更现实，放弃SpaceX。至少能保住一个梦想。',
                'effects': {'business': 2, 'score': 15},
                'result': '你保住了Tesla',
                'detail': 'Tesla存活了下来，但你失去了太空梦想...'
            },
            {
                'id': 'C',
                'label': '【救SpaceX】',
                'text': '太空探索是终极使命！Tesla可以重来，但SpaceX不能倒。',
                'effects': {'tech': 2, 'score': 15},
                'result': '你保住了SpaceX',
                'detail': 'SpaceX继续发展，但你失去了电动车革命的机会...'
            }
        ]
    },
    6: {
        'title': 'SolarCity的争议收购',
        'time': '2016年 · 硅谷 · 45岁',
        'progress': 84,
        'content': '''
            <div class="narrator">
                2016年，Tesla市值飙升。但你的表兄弟创立的SolarCity陷入了财务困境。
            </div>

            <p>董事会强烈反对收购："这是利益输送！你不能用Tesla的钱救你亲戚的公司！"</p>

            <p>媒体也在质疑你的动机。</p>

            <p>但你看到了一个完整的拼图：<strong style="color: #00a8e8;">太阳能发电 + 电池储能 + 电动汽车 = 完整的可持续能源生态</strong></p>

            <div class="narrator">
                这不是救助亲戚，这是完成能源革命的最后一块拼图...
            </div>
        ''',
        'choices': [
            {
                'id': 'A',
                'label': '【坚持收购】',
                'text': '以26亿美元收购SolarCity！整合为Tesla Energy，完成能源生态！',
                'effects': {'business': 3, 'influence': -1, 'score': 25},
                'result': '✅ 你完成了能源生态！',
                'detail': 'Tesla Energy成为完整的可持续能源公司：发电、储能、用电一体化！'
            },
            {
                'id': 'B',
                'label': '【放弃收购】',
                'text': '避免利益冲突嫌疑。声誉比生态更重要。',
                'effects': {'influence': 2, 'score': 15},
                'result': '你保住了声誉',
                'detail': '但失去了能源生态的完整性...'
            },
            {
                'id': 'C',
                'label': '【低价收购】',
                'text': '压低价格，减少争议。既要收购，又要降低风险。',
                'effects': {'business': 1, 'score': 10},
                'result': '⚠️ 两边都不满意',
                'detail': '低价收购导致家庭关系破裂，董事会仍然不满...'
            }
        ]
    },
    7: {
        'title': 'Twitter的豪赌',
        'time': '2022年 · 全球 · 51岁',
        'progress': 98,
        'content': '''
            <div class="narrator">
                2022年，你是世界首富。但你对Twitter的言论审查制度越来越不满。
            </div>

            <p>你相信言论自由是民主社会的基石。Twitter应该成为"数字公共广场"，而不是被少数人控制的平台。</p>

            <p>于是你提出了一个疯狂的报价：<strong style="color: #e82127;">440亿美元</strong>。</p>

            <p>所有人都说你疯了："这个价格太高了！Twitter根本不值这么多钱！"</p>

            <div class="narrator">
                但你不在乎。有些事情比金钱更重要...
            </div>
        ''',
        'choices': [
            {
                'id': 'A',
                'label': '【完成收购】',
                'text': '以440亿美元收购Twitter！改造它为真正的"数字公共广场"！',
                'effects': {'influence': 4, 'risk': 5, 'score': 30},
                'result': '✅ 你改变了社交媒体的未来！',
                'detail': '你大刀阔斧改革Twitter，虽然争议不断，但你坚信言论自由的价值！'
            },
            {
                'id': 'B',
                'label': '【重新谈判】',
                'text': '要求降价或取消交易。440亿太贵了！',
                'effects': {'business': 2, 'score': 15},
                'result': '你避免了过高的价格',
                'detail': '但失去了改造社交媒体的机会...'
            },
            {
                'id': 'C',
                'label': '【放弃收购】',
                'text': '专注于Tesla和SpaceX。社交媒体不是我的战场。',
                'effects': {'tech': 2, 'score': 15},
                'result': '你选择了专注',
                'detail': '但错过了影响公共话语权的历史性机会...'
            }
        ]
    }
}

def create_chapter_html(chapter_num, data):
    choices_html = ''
    for choice in data['choices']:
        choices_html += f'''
                <button class="choice-btn" onclick="makeChoice('{choice['id']}')">
                    <span class="choice-label">{choice['id']}. {choice['label']}</span>
                    {choice['text']}
                </button>
'''
    
    choice_logic = ''
    for choice in data['choices']:
        effect_str = ', '.join([f"{k}: {v}" for k, v in choice['effects'].items()])
        choice_logic += f'''
            if (choice === '{choice['id']}') {{
                effects = {{ {effect_str} }};
                resultHTML = `
                    <div class="result-hint {('positive' if choice['result'].startswith('✅') else 'negative' if '⚠️' in choice['result'] or '💀' in choice['result'] else '')}">
                        <div class="result-text">{choice['result']}</div>
                        <div class="result-effect">{' | '.join([f"{k.replace('tech', '技术能力').replace('business', '商业嗅觉').replace('risk', '风险承受').replace('influence', '影响力')} {'+' if v > 0 else ''}{v}" for k, v in choice['effects'].items()])}</div>
                        <p style="margin-top: 15px;">{choice['detail']}</p>
                    </div>
                `;
            }}'''
    
    next_chapter = 'ending.html' if chapter_num == 7 else f'chapter{chapter_num + 1}.html'
    
    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>重生之我是埃隆·马斯克</title>
    <link rel="stylesheet" href="../css/game.css">
</head>
<body>
    <div class="progress-bar">
        <div class="progress-fill" style="width: {data['progress']}%;"></div>
    </div>

    <div class="loading-overlay" id="loadingOverlay">
        <div class="loading-spinner"></div>
        <div class="loading-text">正在加载下一章...</div>
    </div>

    <div class="game-container">
        <div class="chapter-header">
            <div class="chapter-number">第{['一', '二', '三', '四', '五', '六', '七'][chapter_num-1]}章</div>
            <h1 class="chapter-title">{data['title']}</h1>
            <div class="chapter-time">{data['time']}</div>
        </div>

        <div class="scene-card">
            <div class="dialogue">
                {data['content']}
            </div>

            <div class="choices">
                <div class="choices-title">你的选择</div>
                {choices_html}
            </div>

            <div id="result" style="display: none;"></div>
        </div>
    </div>

    <script src="../js/game.js"></script>
    <script src="../js/loading.js"></script>
    <script src="../js/scroll-top.js"></script>
    <script>
        const game = new GameManager();
        
        function makeChoice(choice) {{
            const resultDiv = document.getElementById('result');
            const choicesDiv = document.querySelector('.choices');
            
            let effects = {{}};
            let resultHTML = '';
            
            {choice_logic}
            
            game.recordChoice({chapter_num}, choice, '{data['title']}', effects);
            
            resultDiv.innerHTML = resultHTML + `
                <button class="continue-btn" onclick="LoadingManager.showAndNavigate('{next_chapter}', 800);">
                    {'查看结局 →' if chapter_num == 7 else '继续前往下一章 →'}
                </button>
            `;
            resultDiv.style.display = 'block';
            choicesDiv.style.display = 'none';
        }}
    </script>
</body>
</html>'''
    
    return html

# 生成所有章节
for chapter_num, data in chapters_data.items():
    html = create_chapter_html(chapter_num, data)
    with open(f'chapters/chapter{chapter_num}.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Chapter {chapter_num} created!")

print("All chapters created successfully!")

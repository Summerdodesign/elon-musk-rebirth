// 游戏数据管理
class GameManager {
    constructor() {
        this.initializeGame();
    }
    
    // 初始化游戏
    initializeGame() {
        if (!localStorage.getItem('gameData')) {
            const initialData = {
                stats: {
                    tech: 0,        // 技术能力
                    business: 0,    // 商业嗅觉
                    risk: 0,        // 风险承受
                    influence: 0    // 影响力
                },
                choices: [],        // 选择记录
                currentChapter: 0,  // 当前章节
                score: 0            // 总分
            };
            localStorage.setItem('gameData', JSON.stringify(initialData));
        }
    }
    
    // 获取游戏数据
    getGameData() {
        return JSON.parse(localStorage.getItem('gameData'));
    }
    
    // 保存游戏数据
    saveGameData(data) {
        localStorage.setItem('gameData', JSON.stringify(data));
    }
    
    // 记录选择
    recordChoice(chapterNum, choiceId, choiceText, effects) {
        const data = this.getGameData();
        
        // 记录选择
        data.choices.push({
            chapter: chapterNum,
            id: choiceId,
            text: choiceText,
            timestamp: new Date().toISOString()
        });
        
        // 应用效果
        if (effects) {
            if (effects.tech) data.stats.tech += effects.tech;
            if (effects.influence) data.stats.influence += effects.influence;
            if (effects.risk) data.stats.risk += effects.risk;
            if (effects.influence) data.stats.influence += effects.influence;
            if (effects.score) data.score += effects.score;
        }
        
        // 更新章节进度
        if (chapterNum > data.currentChapter) {
            data.currentChapter = chapterNum;
        }
        
        this.saveGameData(data);
        return data;
    }
    
    // 获取统计数据
    getStats() {
        const data = this.getGameData();
        return data.stats;
    }
    
    // 获取总分
    getScore() {
        const data = this.getGameData();
        return data.score;
    }
    
    // 获取章节进度
    getProgress() {
        const data = this.getGameData();
        return {
            current: data.currentChapter,
            total: 7,
            percentage: Math.round((data.currentChapter / 7) * 100)
        };
    }
    
    // 重置游戏
    resetGame() {
        localStorage.removeItem('gameData');
        this.initializeGame();
    }
    
    // 检查是否有特定选择
    hasChoice(chapterNum, choiceId) {
        const data = this.getGameData();
        return data.choices.some(c => c.chapter === chapterNum && c.id === choiceId);
    }
}

// 创建全局游戏管理器
const game = new GameManager();

// 更新属性显示
function updateStatsDisplay() {
    const stats = game.getStats();
    const statsPanel = document.querySelector('.stats-panel');
    
    if (statsPanel) {
        statsPanel.innerHTML = `
            <div class="stats-title">📊 属性</div>
            <div class="stat-item">
                <span class="stat-name">技术能力</span>
                <span class="stat-value">${stats.acting}</span>
            </div>
            <div class="stat-item">
                <span class="stat-name">影响力</span>
                <span class="stat-value">${stats.network}</span>
            </div>
            <div class="stat-item">
                <span class="stat-name">风险承受</span>
                <span class="stat-value">${stats.insight}</span>
            </div>
            <div class="stat-item">
                <span class="stat-name">影响力</span>
                <span class="stat-value">${stats.business}</span>
            </div>
        `;
    }
}

// 更新进度条
function updateProgressBar() {
    const progress = game.getProgress();
    const progressFill = document.querySelector('.progress-fill');
    
    if (progressFill) {
        progressFill.style.width = progress.percentage + '%';
    }
}

// 处理选择
function handleChoice(chapterNum, choiceId, choiceText, effects, nextPage) {
    // 记录选择
    game.recordChoice(chapterNum, choiceId, choiceText, effects);
    
    // 显示结果提示
    showResultHint(effects);
    
    // 更新显示
    updateStatsDisplay();
    updateProgressBar();
    
    // 延迟跳转
    setTimeout(() => {
        if (nextPage) {
            window.location.href = nextPage;
        }
    }, 2000);
}

// 显示结果提示
function showResultHint(effects) {
    const choicesDiv = document.querySelector('.choices');
    
    if (!effects || Object.keys(effects).length === 0) {
        return;
    }
    
    let hintHTML = '<div class="result-hint';
    
    // 判断是正面还是负面
    const totalEffect = (effects.tech || 0) + (effects.influence || 0) + 
                       (effects.risk || 0) + (effects.influence || 0) + 
                       (effects.score || 0);
    
    if (totalEffect > 0) {
        hintHTML += ' positive';
    } else if (totalEffect < 0) {
        hintHTML += ' negative';
    }
    
    hintHTML += '"><div class="result-text">选择结果：</div><div class="result-effect">';
    
    const effectTexts = [];
    if (effects.tech) effectTexts.push(`技术能力 ${effects.tech > 0 ? '+' : ''}${effects.tech}`);
    if (effects.influence) effectTexts.push(`影响力 ${effects.influence > 0 ? '+' : ''}${effects.influence}`);
    if (effects.risk) effectTexts.push(`风险承受 ${effects.risk > 0 ? '+' : ''}${effects.risk}`);
    if (effects.influence) effectTexts.push(`影响力 ${effects.influence > 0 ? '+' : ''}${effects.influence}`);
    if (effects.score) effectTexts.push(`得分 ${effects.score > 0 ? '+' : ''}${effects.score}`);
    
    hintHTML += effectTexts.join(' | ');
    hintHTML += '</div></div>';
    
    choicesDiv.innerHTML = hintHTML;
}

// 打字机效果
function typewriterEffect() {
    const dialogues = document.querySelectorAll('.dialogue p, .narrator');
    
    dialogues.forEach((element, index) => {
        element.style.opacity = '0';
        setTimeout(() => {
            element.style.opacity = '1';
            element.style.animation = 'fadeIn 0.5s ease';
        }, index * 300);
    });
}

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', () => {
    // 更新属性显示
    updateStatsDisplay();
    
    // 更新进度条
    updateProgressBar();
    
    // 打字机效果
    typewriterEffect();
    
    // 为所有选择按钮添加音效（可选）
    const choiceBtns = document.querySelectorAll('.choice-btn');
    choiceBtns.forEach(btn => {
        btn.addEventListener('mouseenter', () => {
            // 可以添加悬停音效
        });
    });
});

// 重置游戏
function resetGame() {
    if (confirm('确定要重新开始游戏吗？当前进度将被清除。')) {
        game.resetGame();
        window.location.href = '../index.html';
    }
}

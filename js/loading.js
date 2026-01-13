// 加载动画管理
const LoadingManager = {
    overlay: null,
    
    // 初始化加载动画
    init() {
        if (!this.overlay) {
            this.overlay = document.createElement('div');
            this.overlay.className = 'loading-overlay';
            this.overlay.innerHTML = `
                <div class="loading-content">
                    <div class="loading-spinner"></div>
                    <div class="loading-text">正在加载下一章...</div>
                </div>
            `;
            document.body.appendChild(this.overlay);
        }
    },
    
    // 显示加载动画
    show(text = '正在加载下一章...') {
        this.init();
        const textElement = this.overlay.querySelector('.loading-text');
        if (textElement) {
            textElement.textContent = text;
        }
        this.overlay.classList.add('active');
    },
    
    // 隐藏加载动画
    hide() {
        if (this.overlay) {
            this.overlay.classList.remove('active');
        }
    },
    
    // 显示加载动画并跳转
    showAndNavigate(url, delay = 800) {
        this.show();
        setTimeout(() => {
            window.location.href = url;
        }, delay);
    }
};

// 页面加载完成后初始化
window.addEventListener('DOMContentLoaded', () => {
    LoadingManager.init();
});

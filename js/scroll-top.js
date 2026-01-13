// 页面加载时自动滚动到顶部
window.addEventListener('load', function() {
    window.scrollTo(0, 0);
});

// 页面显示时也滚动到顶部（处理浏览器后退的情况）
window.addEventListener('pageshow', function() {
    window.scrollTo(0, 0);
});

// 立即执行一次
window.scrollTo(0, 0);

// Default to warm-paper light theme unless the visitor explicitly chose dark mode.
(function () {
  try {
    var saved = localStorage.getItem('aditya-theme');
    var theme = saved === 'dark' ? 'dark' : 'light';
    document.documentElement.setAttribute('data-theme', theme);
  } catch (e) {
    document.documentElement.setAttribute('data-theme', 'light');
  }
})();

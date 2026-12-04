(() => {
  const theme = localStorage.getItem('theme') || 'auto';
  const isDark = window.matchMedia('(prefers-color-scheme: dark)').matches;

  document.documentElement.setAttribute('data-bs-theme', theme === 'auto' ? (isDark ? 'dark' : 'light') : theme);
})();

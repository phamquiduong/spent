const html = document.documentElement;
const toggle = document.getElementById('theme-toggle');
const media = window.matchMedia('(prefers-color-scheme: dark)');

const themes = ['light', 'dark', 'auto'];

const icons = {
  light: '<i class="bi bi-sun"></i>',
  dark: '<i class="bi bi-moon-stars"></i>',
  auto: '<i class="bi bi-circle-half"></i>',
};

function applyTheme(theme) {
  const resolvedTheme = theme === 'auto' ? (media.matches ? 'dark' : 'light') : theme;

  html.setAttribute('data-bs-theme', resolvedTheme);
  toggle.innerHTML = icons[theme];
  toggle.title = theme.charAt(0).toUpperCase() + theme.slice(1);
  toggle.setAttribute('aria-label', `Theme: ${theme}`);
}

let currentTheme = localStorage.getItem('theme') || 'auto';

applyTheme(currentTheme);

toggle.addEventListener('click', () => {
  const index = themes.indexOf(currentTheme);
  currentTheme = themes[(index + 1) % themes.length];

  localStorage.setItem('theme', currentTheme);
  applyTheme(currentTheme);
});

media.addEventListener('change', () => {
  if (currentTheme === 'auto') {
    applyTheme('auto');
  }
});

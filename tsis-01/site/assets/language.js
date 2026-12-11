const languageLinks = document.querySelectorAll('.locales a');
const sections = new Set(['#top', '#about', '#projects', '#contact']);

function syncLanguageLinks() {
  for (const link of languageLinks) {
    const destination = new URL(link.getAttribute('href'), window.location.href);
    destination.hash = sections.has(window.location.hash) ? window.location.hash : '';
    link.href = destination.href;
  }
}

syncLanguageLinks();
window.addEventListener('hashchange', syncLanguageLinks);

const languageLinks = document.querySelectorAll('.locales a');
const routeMessage = document.getElementById('route-message');
const sections = new Set(['#top', '#main', '#about', '#education', '#projects', '#interests', '#plans', '#contact']);

function syncLanguageLinks() {
  const hash = window.location.hash;
  const knownSection = sections.has(hash);
  routeMessage.hidden = !hash || knownSection;
  for (const link of languageLinks) {
    const destination = new URL(link.getAttribute('href'), window.location.href);
    destination.hash = knownSection ? hash : '';
    link.href = destination.href;
  }
}

syncLanguageLinks();
window.addEventListener('hashchange', syncLanguageLinks);

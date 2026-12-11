import { readFileSync } from 'node:fs';

const page = readFileSync(new URL('./page.html', import.meta.url), 'utf8');

export function respond(res, result, html) {
  const contentType = html ? 'text/html' : 'application/json';
  res.writeHead(result?.status ?? 200, {
    'Content-Type': contentType + '; charset=utf-8',
    'Cache-Control': 'no-store',
    'X-Content-Type-Options': 'nosniff',
    'Referrer-Policy': 'no-referrer',
  });

  if (html) {
    const resultMarkup = result ? '<output aria-live="polite">' + result.message + '</output>' : '';
    res.end(page.replace('<!-- RESULT -->', resultMarkup));
  } else {
    res.end(JSON.stringify(result));
  }
}

import { readFileSync } from 'node:fs';

const page = readFileSync(new URL('./page.html', import.meta.url), 'utf8');

export function respond(res, result, html) {
  res.statusCode = result?.status ?? 200;
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('Referrer-Policy', 'no-referrer');
  if (html) {
    res.setHeader('Content-Type', 'text/html; charset=utf-8');
    const resultMarkup = result ? '<output aria-live="polite">' + result.message + '</output>' : '';
    res.end(page.replace('<!-- RESULT -->', resultMarkup));
  } else {
    res.setHeader('Content-Type', 'application/json; charset=utf-8');
    res.end(JSON.stringify(result));
  }
}

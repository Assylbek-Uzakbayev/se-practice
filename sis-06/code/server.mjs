import { createServer } from 'node:http';
import { quote } from './logic.mjs';
import { respond } from './output.mjs';
import { validate } from './validate.mjs';

const port = Number(process.env.PORT ?? 4186);

createServer((req, res) => {
  const url = new URL(req.url, 'http://localhost');
  if (req.method === 'GET' && url.pathname === '/') {
    respond(res, null, true);
  } else if (req.method === 'GET' && url.pathname === '/quote') {
    respond(res, quote(validate(url.searchParams)), req.headers.accept?.includes('text/html'));
  } else {
    respond(res, { status: 404, code: 'not_found', message: 'Page not found.', total: null }, false);
  }
}).listen(port, '127.0.0.1', () => {
  console.log('Print Quote at http://127.0.0.1:' + port);
});

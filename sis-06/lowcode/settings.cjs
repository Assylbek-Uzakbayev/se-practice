module.exports = {
  uiHost: '127.0.0.1',
  uiPort: 4187,
  httpAdminRoot: process.env.SIS_EDITOR === '1' ? '/editor' : false,
  httpNodeRoot: '/',
  flowFile: 'flows.json',
  editorTheme: { projects: { enabled: false } },
  logging: { console: { level: 'info' } },
};

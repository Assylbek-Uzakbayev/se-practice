# Print Quote — Node-RED

Node-RED 5.0.10, free self-hosted edition. Node.js 24 was used. From the repository root:

```sh
cd sis-06/lowcode
npm ci
npx --no-install node-red --userDir . --settings settings.cjs
```

Open http://127.0.0.1:4187. HTTP In, Switch, Change, Template and HTTP Response nodes implement the same request and response as the JavaScript service. The rules live in Switch/Change node settings and use JSONata. The browser is a static form rendered by the Template node. No Function nodes, remote services, built-in AI or paid add-ons are required.

`flows.json` is the complete flow export. To inspect the visual flow, enable the loopback-only editor using `SIS_EDITOR=1 npx --no-install node-red --userDir . --settings settings.cjs`, and open http://127.0.0.1:4187/editor/. In PowerShell, set `$env:SIS_EDITOR='1'` on the preceding line. Use the default command again to disable the editor.

The contracted 503 is produced by the running flow when no foil rate exists. Money values are fictional. There are no orders, accounts, secrets or stored user inputs.

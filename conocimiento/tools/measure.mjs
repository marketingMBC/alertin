import { spawn } from 'node:child_process'; import { mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
const [page, list, out] = process.argv.slice(2);
const CH='/Users/rodrigorequena/Library/Caches/ms-playwright/chromium-1255/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing';
const port=9800+Math.floor(Math.random()*100);
const p=spawn(CH,['--headless=new','--allow-file-access-from-files',`--remote-debugging-port=${port}`,`--user-data-dir=${mkdtempSync('/private/tmp/claude-501/s/189867667334/scratchpad/chm')}`,page],{stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));let t;for(let i=0;i<40;i++){try{t=await (await fetch(`http://127.0.0.1:${port}/json`)).json();if(t.find(x=>x.type==='page'))break}catch{}await sleep(250)}
await sleep(1500);
const ws=new WebSocket(t.find(x=>x.type==='page').webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);
ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id===1){writeFileSync(out,JSON.stringify(m.result.result.value));ws.close();p.kill();process.exit(0)}};
ws.send(JSON.stringify({id:1,method:'Runtime.evaluate',params:{expression:`measure(${readFileSync(list,'utf8')})`,awaitPromise:true,returnByValue:true}}));

// node shot.mjs <url> <outprefix> [width] [height] [nshots] [clickSelector]
import { spawn } from 'node:child_process';
import { mkdtempSync } from 'node:fs';
import { writeFileSync } from 'node:fs';
const [url, out, W='1440', H='900', N='6', click] = process.argv.slice(2);
const CH='/Users/rodrigorequena/Library/Caches/ms-playwright/chromium-1255/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing';
const port = 9300+Math.floor(Math.random()*500);
const p = spawn(CH,['--headless=new','--hide-scrollbars',`--remote-debugging-port=${port}`,`--user-data-dir=${mkdtempSync('/private/tmp/claude-501/s/189867667334/scratchpad/chr')}`,`--window-size=${W},${H}`,'about:blank'],{stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let tabs; for(let i=0;i<40;i++){try{tabs=await (await fetch(`http://127.0.0.1:${port}/json`)).json();if(tabs.length)break}catch{}await sleep(250)}
const ws=new WebSocket(tabs.find(t=>t.type==='page').webSocketDebuggerUrl); await new Promise(r=>ws.onopen=r);
let id=0; const pend={}; ws.onmessage=e=>{const m=JSON.parse(e.data); if(m.id&&pend[m.id]){pend[m.id](m);delete pend[m.id]}};
const send=(method,params={})=>new Promise(r=>{const i=++id;pend[i]=r;ws.send(JSON.stringify({id:i,method,params}))});
await send('Page.enable'); await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride',{width:+W,height:+H,deviceScaleFactor:1,mobile:+W<600});
await send('Page.navigate',{url}); await sleep(7000);
const ev=async e=>(await send('Runtime.evaluate',{expression:e,awaitPromise:true,returnByValue:true})).result?.result?.value;
const total=await ev('document.documentElement.scrollHeight'); console.log('height',total);
const n=+N;
for(let i=0;i<n;i++){ const y=Math.round(i*(Math.max(0,total-+H))/Math.max(1,n-1)); await ev(`window.scrollTo(0,${y})`); await sleep(1500);
  const r=await send('Page.captureScreenshot',{format:'png'}); writeFileSync(`${out}_${i}.png`,Buffer.from(r.result.data,'base64')); }
if(click){ await ev(`(document.querySelector(${JSON.stringify(click)})||{}).scrollIntoView?.({block:'center'}); document.querySelector(${JSON.stringify(click)})?.click(); 1`); await sleep(1500);
  const r=await send('Page.captureScreenshot',{format:'png'}); writeFileSync(`${out}_click.png`,Buffer.from(r.result.data,'base64'));}
ws.close(); p.kill();

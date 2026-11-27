const http=require('http'),fs=require('fs');const P=+(process.env.CDPPORT||9222),U=process.argv[2],O=process.argv[3];
const W=+(process.argv[4]||390),H=+(process.argv[5]||844);
let E='';if(process.env.EVALFILE)E=fs.readFileSync(process.env.EVALFILE,'utf8');
const g=p=>new Promise((r,j)=>http.get({host:'127.0.0.1',port:P,path:p},x=>{let d='';x.on('data',c=>d+=c);x.on('end',()=>r(JSON.parse(d)))}).on('error',j));
(async()=>{const t=(await g('/json')).find(x=>x.type==='page');const ws=new WebSocket(t.webSocketDebuggerUrl);
let id=0;const pend=new Map(),logs=[];
ws.addEventListener('message',e=>{const m=JSON.parse(e.data);if(m.id&&pend.has(m.id)){pend.get(m.id)(m);pend.delete(m.id)}
if(m.method==='Runtime.exceptionThrown')logs.push('[EXC] '+JSON.stringify(m.params.exceptionDetails).slice(0,400));
if(m.method==='Log.entryAdded'&&m.params.entry.level!=='verbose')logs.push('[log] '+m.params.entry.text)});
const s=(me,pa)=>new Promise(r=>{const i=++id;pend.set(i,r);ws.send(JSON.stringify({id:i,method:me,params:pa||{}}))});
await new Promise(r=>ws.addEventListener('open',r));await s('Page.enable');await s('Runtime.enable');await s('Log.enable');
await s('Emulation.setDeviceMetricsOverride',{width:W,height:H,deviceScaleFactor:1,mobile:W<600});
await s('Page.navigate',{url:U});await new Promise(r=>setTimeout(r,2600));
if(E){const r=await s('Runtime.evaluate',{expression:E,returnByValue:true,awaitPromise:true,userGesture:process.env.USERGESTURE==='1'});
console.log(r.result.exceptionDetails?'EXC '+JSON.stringify(r.result.exceptionDetails).slice(0,500):'EVAL: '+JSON.stringify(r.result.result.value))}
const sh=await s('Page.captureScreenshot',{format:'png'});fs.writeFileSync(O,Buffer.from(sh.result.data,'base64'));
console.log(logs.length?logs.join('\n'):'no console errors');ws.close();process.exit(0)})();

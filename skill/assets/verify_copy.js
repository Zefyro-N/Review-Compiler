const http=require('http'),fs=require('fs');
// Review-Compiler · 验证「一键复制」真的写进剪贴板
// 用法（Chrome 已开 --remote-debugging-port=9222）：
//   node verify_copy.js file:///<产物>.html <表达式文件.js>
// 要点：headless 默认没有焦点、也没有剪贴板权限，必须
//   Emulation.setFocusEmulationEnabled + Browser.grantPermissions，
//   并且 Runtime.evaluate 带 userGesture:true，否则 execCommand/clipboard 一定失败。
const P=9222, U=process.argv[2], EXPRFILE=process.argv[3];
const g=p=>new Promise((r,j)=>http.get({host:'127.0.0.1',port:P,path:p},x=>{let d='';x.on('data',c=>d+=c);x.on('end',()=>r(JSON.parse(d)))}).on('error',j));
(async()=>{
  const t=(await g('/json')).find(x=>x.type==='page');
  const ws=new WebSocket(t.webSocketDebuggerUrl);
  let id=0; const pend=new Map(); const logs=[];
  ws.addEventListener('message',e=>{const m=JSON.parse(e.data);
    if(m.id&&pend.has(m.id)){pend.get(m.id)(m);pend.delete(m.id)}
    if(m.method==='Runtime.exceptionThrown')logs.push('[EXC] '+JSON.stringify(m.params.exceptionDetails).slice(0,300));});
  const s=(me,pa)=>new Promise(r=>{const i=++id;pend.set(i,r);ws.send(JSON.stringify({id:i,method:me,params:pa||{}}))});
  await new Promise(r=>ws.addEventListener('open',r));
  await s('Page.enable'); await s('Runtime.enable');
  // 关键：打开焦点模拟 + 授予剪贴板权限（headless 默认没有焦点）
  await s('Emulation.setFocusEmulationEnabled',{enabled:true});
  await s('Browser.grantPermissions',{permissions:['clipboardReadWrite','clipboardSanitizedWrite']});
  await s('Page.navigate',{url:U});
  await new Promise(r=>setTimeout(r,2600));
  const expr=fs.readFileSync(EXPRFILE,'utf8');
  const r=await s('Runtime.evaluate',{expression:expr,returnByValue:true,awaitPromise:true,userGesture:true});
  console.log(r.result.exceptionDetails?('EXC '+JSON.stringify(r.result.exceptionDetails).slice(0,400)):'RES: '+JSON.stringify(r.result.result.value));
  if(logs.length) console.log(logs.join('\n'));
  ws.close(); process.exit(0);
})();

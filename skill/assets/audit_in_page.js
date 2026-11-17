/* Review-Compiler · 页面内全量审计
 * 用法（Chrome 已开 --remote-debugging-port=9222）：
 *   EVALFILE=audit_in_page.js node shot.js file:///<output>.html out.png 1440 900
 * 作用：把每一道题强制展开渲染一遍，统计 $ 残留、katex-error、字体加载数，
 *       并逐个视图点一遍，确认没有空白页 / 报错。
 */
(async function(){
  const sl = ms => new Promise(r => setTimeout(r, ms));
  const N = s => document.querySelectorAll(s).length;
  const r = {};
  let dollar = 0, kerr = 0, errs = [], noMath = [];

  DATA.qs.forEach(q => {
    const box = document.createElement('div');
    box.innerHTML = card(q);                                   // 只生成题干
    const acc = box.querySelector('.acc');                     // 手动补答案区
    acc.innerHTML = accBody(q); acc.dataset.built = '1';
    tex(box);
    dollar += (box.innerText.match(/\$/g) || []).length;        // 页面上不该再出现 $
    const k = box.querySelectorAll('.katex-error');
    kerr += k.length;
    if (k.length) errs.push(q.id);
    if (!box.querySelector('.katex')) noMath.push(q.id);
  });

  r.questions = DATA.qs.length;
  r.dollarLeft = dollar;          // 必须 0
  r.katexErrors = kerr;           // 必须 0
  r.badIds = errs.slice(0, 5);
  r.questionsWithoutMath = noMath.length;   // 正常（纯文字题）
  r.fontsLoaded = document.fonts.size;      // 必须 ≥ 10
  r.katexLoaded = !!document.querySelector('#main .katex, .katex');

  // 名词 / 知识点公式
  let te = 0, ke = 0;
  DATA.terms.forEach(t => {
    const d = document.createElement('div');
    d.innerHTML = (t.d || '') + (t.f ? t.f : '');
    tex(d); te += d.querySelectorAll('.katex-error').length;
  });
  DATA.kp.forEach(k => {
    const d = document.createElement('div');
    d.innerHTML = k.body || '';
    tex(d); ke += d.querySelectorAll('.katex-error').length;
  });
  r.termErrors = te; r.kpErrors = ke;

  // 视图巡检
  const nav = v => { const b = document.querySelector('#nav [data-v="' + v + '"]'); if (b) b.click(); };
  const views = {};
  for (const v of ['kp','term','exam','lib','bank']) {
    nav(v); await sl(120);
    views[v] = document.querySelector('#main').innerText.trim().length;
  }
  r.viewChars = views;             // 每个视图都必须 > 0（不能白屏）
  r.headerHeight = document.querySelector('.topbar').offsetHeight;

  // 首屏性能基线
  r.firstPaintCards = N('.card');
  r.domNodes = document.getElementsByTagName('*').length;
  r.heapMB = performance.memory ? Math.round(performance.memory.usedJSHeapSize / 1048576) : null;

  // 署名
  r.signature = { header: !!document.querySelector('.sig'), footer: !!document.querySelector('#foot') };
  return JSON.stringify(r, null, 1);
})()

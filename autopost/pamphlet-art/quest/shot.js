const { chromium } = require('playwright');
(async()=>{
  const scale = +(process.argv[3]||1);
  const out = process.argv[2];
  const b = await chromium.launch();
  const p = await b.newPage({viewport:{width:748,height:1056},deviceScaleFactor:scale});
  await p.goto('file://'+process.cwd()+'/page.html');
  await p.waitForTimeout(500);
  const m = await p.evaluate(()=>{
    const r=s=>{const e=document.querySelector(s).getBoundingClientRect();return [Math.round(e.top),Math.round(e.bottom)]};
    return {head:r('.head'),evo:r('.evo'),road:r('.road'),grid:r('.grid'),foot:r('.foot'),
      over:[...document.querySelectorAll('.c4,.nd,.stage,.lead,.h1b')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.className)};
  });
  console.log(JSON.stringify(m));
  await p.screenshot({path:out});
  await b.close();
})();

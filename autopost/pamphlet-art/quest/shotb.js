const { chromium } = require('playwright');
(async()=>{
  const b = await chromium.launch();
  const p = await b.newPage({viewport:{width:720,height:240},deviceScaleFactor:+(process.argv[3]||1)});
  await p.goto('file://'+process.cwd()+'/'+process.argv[4]);
  await p.waitForTimeout(400);
  console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.t1,.sub,.map,.feat,.note,.goal')].map(e=>{const r=e.getBoundingClientRect();return [e.className,Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]}))));
  await p.screenshot({path:process.argv[2],omitBackground:true});
  await b.close();
})();

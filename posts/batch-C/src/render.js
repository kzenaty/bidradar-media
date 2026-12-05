const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});
const ids=process.argv.slice(2);
for(const n of ids){await p.goto('file://'+path.resolve('html/'+n+'.html'));await p.evaluate(()=>document.fonts.ready);
const ok=await p.evaluate(()=>document.fonts.check('800 40px Tajawal','منافسة')&&document.fonts.check('400 20px Tajawal','منافسة')&&[...document.fonts].filter(f=>f.status==='loaded').length>=3);
if(!ok){console.log('FONT FAIL',n);continue}
await p.waitForFunction(()=>document.body.dataset.fs||!document.querySelector('.dcard,.card,.shot'));await p.waitForTimeout(150);await p.screenshot({path:'out/BidRadar-'+n+'.png'});}
await b.close();console.log('done')})();

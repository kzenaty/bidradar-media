const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();
for(const n of process.argv.slice(2)){const h=n.includes('-')?1350:1080;const p=await b.newPage({viewport:{width:1080,height:h}});
await p.goto('file://'+path.resolve('html/'+n+'.html'));await p.evaluate(()=>document.fonts.ready);
const ok=await p.evaluate(()=>document.fonts.check('800 40px Tajawal','منافسة')&&document.fonts.check('400 20px Tajawal','منافسة'));
const fam=await p.evaluate(()=>[...document.fonts].filter(f=>f.status==='loaded').length);
// overlap check: text block bottom vs card top
const ov=await p.evaluate(()=>{const t=document.querySelector('.txt').getBoundingClientRect();const c=document.querySelector('.card,.dcard');return c?Math.round(c.getBoundingClientRect().top-t.bottom):null});
console.log(n,'font',ok,fam,'gap',ov);
await p.screenshot({path:'out/BidRadar-'+n+'.png'});await p.close()}
await b.close()})();

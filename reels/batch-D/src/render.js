const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();
const ids=process.argv.slice(3);const fpsMode=process.argv[2];
for(const id of ids){const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve('reel-'+id+'.html'));await p.evaluate(()=>document.fonts.ready);
const ok=await p.evaluate(()=>document.fonts.check('800 40px Tajawal','منافسة'));
const dir='frames-'+id;fs.mkdirSync(dir,{recursive:true});
const times=fpsMode==='still'?[0,3,5.5,9.5]:[...Array(300).keys()].map(i=>i/30);
for(let i=0;i<times.length;i++){await p.evaluate(t=>setT(t),times[i]);
await p.screenshot({path:`${dir}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
console.log(id,'font',ok,times.length);await p.close()}
await b.close()})();

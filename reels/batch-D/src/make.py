import json
R=json.load(open('reels.json'))
for rid,post,chip,c1,c2 in R:
    html=f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><link rel="stylesheet" href="fonts.css"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;}}body{{position:relative;font-family:Tajawal;background:#071734}}
.bg{{position:absolute;inset:0;background:radial-gradient(ellipse 900px 600px at 70% 8%,#123a8f 0%,rgba(18,58,143,.35) 40%,transparent 75%),#071734}}
.arc{{position:absolute;left:-700px;top:1250px;width:1400px;height:1400px;border-radius:50%;border:2px solid rgba(80,130,220,.14)}}
.chip{{position:absolute;right:60px;top:200px;background:#1f5cff;color:#fff;font-weight:800;font-size:38px;padding:12px 24px 10px;border-radius:12px}}
.card{{position:absolute;left:60px;top:290px;width:960px;height:960px;border-radius:28px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.45);border:2px solid rgba(90,140,230,.25)}}
.card img{{width:100%;height:100%;display:block;transform-origin:50% 50%}}
.bar{{position:absolute;left:60px;top:1290px;width:960px;height:6px;border-radius:3px;background:rgba(255,255,255,.12)}}
.fill{{position:absolute;right:0;top:0;height:6px;border-radius:3px;background:#4f9ef3}}
.cap{{position:absolute;left:90px;right:90px;top:1340px;text-align:center;color:#fff;font-weight:800;font-size:52px;line-height:1.4}}
.cta{{position:absolute;left:0;right:0;top:1660px;text-align:center}}
.cta p{{color:#92a5c6;font-size:36px;font-weight:500}}
.cta b{{display:block;color:#4f9ef3;font-size:38px;font-weight:800;margin-top:8px}}
</style></head><body><div class="bg"></div><div class="arc"></div>
<div class="chip">{chip}</div>
<div class="card"><img id="im" src="/home/user/repo/posts/batch-D/BidRadar-{post}.png"></div>
<div class="bar"><div class="fill" id="fl"></div></div>
<div class="cap" id="c1">{c1}</div><div class="cap" id="c2" style="opacity:0">{c2}</div>
<div class="cta"><p>احجزوا عرضاً حياً للمنصة</p><b dir="ltr">bidradr.com</b></div>
<script>
const ease=x=>x<0?0:x>1?1:x*x*(3-2*x);
window.setT=t=>{{
document.getElementById('im').style.transform='scale('+(1+0.05*t/10)+')';
document.getElementById('fl').style.width=(96*t)+'px';
const a=1-ease((t-4.2)/0.5), b=ease((t-4.9)/0.5);
const c1=document.getElementById('c1'),c2=document.getElementById('c2');
c1.style.opacity=a;c1.style.transform='translateY('+(-20*(1-a))+'px)';
c2.style.opacity=b;c2.style.transform='translateY('+(20*(1-b))+'px)';
}};setT(0);
</script></body></html>'''
    open(f'reel-{rid}.html','w',encoding='utf-8').write(html)

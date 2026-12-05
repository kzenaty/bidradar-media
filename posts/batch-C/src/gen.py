import json, os
T = json.load(open('/mnt/project-files/dec-batch-C/texts.json', encoding='utf-8'))
os.makedirs('html', exist_ok=True)

CSS = """
:root{--navy-900:#081733;--navy-800:#0b204d;--ink-900:#0b1b33;--ink-700:#3a4a63;--slate-500:#5a6b86;--blue-500:#1e5eff;--blue-400:#3972ff;--sky-400:#4da3ff;--mist-100:#dce6f5;--mist-400:#8fa6c8;--tint-50:#e9f0ff;--surface-50:#f6f8fb;--white:#fff;--line-200:#e6ebf2;--green-700:#17734a;--green-50:#e7f6ee;--amber-700:#9a5b00;--amber-50:#fff4e0}
html,body{margin:0;padding:0}
.cv{width:1080px;height:1080px;position:relative;overflow:hidden;font-family:"Tajawal",sans-serif;direction:rtl;box-sizing:border-box}
.cv *{box-sizing:border-box}
p{margin:0}
.logo{position:absolute;top:86px;left:86px;height:62px}
.label{font-size:34px;font-weight:700;line-height:1.3;margin:0 0 40px}
.h{font-size:84px;font-weight:800;line-height:1.22}
.h em{font-style:normal}
.h span,.h em{white-space:nowrap}
.b{font-size:34px;font-weight:400;line-height:1.55;margin-top:32px}
.txt{position:absolute;right:80px;left:80px}
.foot{position:absolute;bottom:56px;left:80px;right:80px;display:flex;justify-content:space-between;font-size:26px}
/* dark */
.dark{background:var(--navy-900);color:#fff}
.dark .glow{position:absolute;top:-260px;right:-260px;width:760px;height:760px;border-radius:50%;background:radial-gradient(closest-side,rgba(18,55,141,.95),rgba(8,23,51,0))}
.dark .arc{position:absolute;left:-520px;bottom:-560px;width:1120px;height:1120px;border-radius:50%;border:2px solid rgba(77,163,255,.14)}
.dark .label{color:var(--mist-400)}
.dark .h{font-size:80px}
.dark .h em{color:var(--sky-400)}
.dark .b{color:var(--mist-100)}
.dark .foot{color:var(--mist-400)}
.dcard{position:absolute;right:80px;left:80px;background:var(--navy-800);border:1px solid rgba(77,163,255,.22);border-radius:24px;padding:30px 34px}
/* light */
.light{background:var(--surface-50);color:var(--ink-900)}
.light .label{color:var(--blue-500)}
.light .h em{color:var(--blue-500)}
.light .b{color:var(--slate-500)}
.card{position:absolute;right:80px;left:-40px;background:#fff;border-radius:24px;box-shadow:0 24px 64px rgba(8,23,51,.12);border:1px solid var(--line-200);overflow:hidden;padding:30px 36px 30px 120px}
.shot{position:absolute;right:80px;left:-40px;border-radius:24px;box-shadow:0 24px 64px rgba(8,23,51,.12);border:1px solid var(--line-200);overflow:hidden;background:#fff}
.shot img{display:block;width:100%}
/* cta */
.cta{background:var(--blue-500);color:#fff}
.cta .glow{position:absolute;left:-300px;bottom:-300px;width:800px;height:800px;border-radius:50%;background:radial-gradient(closest-side,rgba(18,55,141,.85),rgba(30,94,255,0))}
.cta .label{color:rgba(255,255,255,.85)}
.cta .b{color:#fff;opacity:.92}
.cta .contact{position:absolute;right:80px;bottom:132px;font-size:26px;line-height:1.6;direction:ltr;text-align:right}
.cta .btn{position:absolute;left:80px;bottom:150px;background:#fff;color:var(--blue-500);font-weight:800;font-size:34px;padding:20px 40px;border-radius:12px}
/* atoms */
.chip{display:inline-block;font-size:22px;font-weight:700;padding:6px 16px;border-radius:8px;white-space:nowrap}
.c1{background:var(--green-50);color:var(--green-700)}
.c2{background:var(--tint-50);color:var(--blue-500)}
.c3{background:var(--amber-50);color:var(--amber-700)}
.c4{background:#eef1f5;color:var(--slate-500)}
.row{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:16px 0;border-bottom:1px solid var(--line-200);font-size:26px;font-weight:500;color:var(--ink-700)}
.row:last-child{border-bottom:0}
.ct{font-size:28px;font-weight:800;color:var(--ink-900);margin-bottom:10px}
.dct{font-size:26px;font-weight:700;color:var(--mist-400);margin-bottom:14px}
.dtxt{font-size:28px;line-height:1.55;font-weight:500;color:#fff}
.dchip{display:inline-block;font-size:22px;font-weight:700;padding:6px 16px;border-radius:8px;background:rgba(77,163,255,.16);color:var(--sky-400);margin:0 0 0 10px;white-space:nowrap}
.blur{display:inline-block;height:22px;border-radius:6px;background:linear-gradient(90deg,#cfd7e3,#e4e9f0);filter:blur(3px);vertical-align:middle}
.dblur{display:inline-block;height:22px;border-radius:6px;background:rgba(220,230,245,.35);filter:blur(3px);vertical-align:middle}
.note{font-size:20px;color:var(--slate-500)}
"""

FIT = "<script>document.fonts.ready.then(function(){var t=document.querySelector('.txt'),h=document.querySelector('.h'),c=document.querySelector('.dcard,.card,.shot');if(!c)return;var dark=!!document.querySelector('.dcard');var fs=parseFloat(getComputedStyle(h).fontSize);\nfunction wide(){return [].some.call(h.children,function(e){return e.tagName!='BR'&&e.getBoundingClientRect().width>t.clientWidth+1})}while(wide()&&fs>56){fs-=2;h.style.fontSize=fs+'px'}function tb(){return t.getBoundingClientRect().bottom}\nif(dark){while(tb()+44>c.getBoundingClientRect().top&&fs>56){fs-=2;h.style.fontSize=fs+'px'}var g=c.getBoundingClientRect().top-tb();if(g>110){t.style.top=(t.offsetTop+(g-70)/2)+'px'}}\nelse{while(tb()+56>600&&fs>60){fs-=2;h.style.fontSize=fs+'px'}c.style.top=Math.max(tb()+56,500)+'px'}\ndocument.body.dataset.fs=fs;document.body.dataset.ok=(tb()+30<c.getBoundingClientRect().top)?'1':'0';});</script>"

def head(n):
    return f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><link rel="stylesheet" href="../fonts.css"><style>{CSS}</style></head><body>'

def H(p):
    return f'<span>{p["h1"]}</span><br><em>{p["h2"]}</em>'

def dark(n, top, card_html, card_top, card_h=None):
    p = T[str(n)]
    st = 'bottom:128px;'
    return head(n) + f'''<div class="cv dark"><div class="glow"></div><div class="arc"></div>
<img class="logo" src="../assets/logo-white.png">
<div class="txt" style="top:{top}px"><p class="label">{p["label"]}</p><p class="h">{H(p)}</p><p class="b">{p["sub"]}</p></div>
<div class="dcard" style="{st}">{card_html}</div>
<div class="foot"><span>منصة إدارة المنافسات</span><span dir="ltr">bidradr.com</span></div></div>{FIT}</body></html>'''

def light(n, media_html, media_top=560, kind='card'):
    p = T[str(n)]
    return head(n) + f'''<div class="cv light"><img class="logo" src="../assets/logo-color.png">
<div class="txt" style="top:150px"><p class="label">{p["label"]}</p><p class="h">{H(p)}</p><p class="b">{p["sub"]}</p></div>
<div class="{kind}" style="top:{media_top}px;bottom:-40px">{media_html}</div></div>{FIT}</body></html>'''

def cta(n):
    p = T[str(n)]
    return head(n) + f'''<div class="cv cta"><div class="glow"></div><img class="logo" src="../assets/logo-white.png">
<div class="txt" style="top:330px"><p class="label">{p["label"]}</p><p class="h">{H(p)}</p><p class="b">{p["sub"]}</p></div>
<div class="contact">bidradr.com<br>sales@bidradr.com</div><div class="btn">احجز عرضاً حياً للمنصة</div></div></body></html>'''

P = {}
# 61 dark: tender row with level + reason
P[61] = dark(61, 220, '''<div style="display:flex;justify-content:space-between;align-items:center"><div class="dtxt" style="font-weight:700">تشغيل خدمات أمن المعلومات</div><span class="chip c1">مناسبة جداً</span></div>
<div class="dtxt" style="color:var(--mist-100);font-size:24px;margin-top:12px;font-weight:400">لماذا تناسبكم؟ تشغيل خدمات أمن المعلومات من خدماتكم، والمنافسة تطابق «الأمن السيبراني المدار».</div>''', 760)
# 62 light: four levels list
P[62] = light(62, '''<div class="ct">جميع المنافسات · الأنسب أولاً</div>
<div class="row"><span>تشغيل مركز العمليات الأمنية</span><span class="chip c1">مناسبة جداً</span></div>
<div class="row"><span>تجديد رخص أنظمة الحماية</span><span class="chip c2">مناسبة</span></div>
<div class="row"><span>تحديث البنية التحتية للشبكة</span><span class="chip c3">قد تناسب</span></div>
<div class="row"><span>توريد أثاث مكتبي</span><span class="chip c4">غير مناسبة</span></div>''')
# 63 dark: why card
P[63] = dark(63, 200, '''<div class="dct">لماذا تناسبكم؟</div>
<div class="dtxt" style="font-size:26px">تجديد رخص وبرامج الأمن السيبراني مع تقييم الثغرات، وهي من خدماتكم.</div>
<div style="margin-top:16px"><span class="dchip">الأمن السيبراني المدار · في العنوان</span><span class="dchip">اختبار الاختراق · في الوصف</span></div>
<div style="margin-top:18px;font-size:22px;color:var(--mist-400)">رأيكم: <span class="dchip" style="background:rgba(255,255,255,.08);color:#fff">مناسبة</span><span class="dchip" style="background:rgba(255,255,255,.08);color:#fff">غير مناسبة</span></div>''', 690)
# 64 light: two cards purpose
def pcard(title, purpose, chip, cls):
    return f'''<div style="flex:1;border:1px solid var(--line-200);border-radius:16px;padding:22px 24px">
<div style="font-size:26px;font-weight:800;color:var(--ink-900)">{title}</div>
<div style="font-size:20px;font-weight:700;color:var(--slate-500);margin-top:14px">الغاية من المنافسة</div>
<div style="font-size:22px;line-height:1.5;color:var(--ink-700);margin-top:4px;min-height:100px">{purpose}</div>
<span class="chip {cls}" style="margin-top:12px">{chip}</span></div>'''
P[64] = light(64, '<div style="display:flex;gap:20px">' + pcard('تجهيز مركز العمليات', 'تشغيل مركز عمليات أمنية لمراقبة الحوادث السيبرانية على مدار الساعة.', 'مناسبة جداً', 'c1') + pcard('تجهيز مركز العمليات', 'تأثيث قاعة اجتماعات وتجهيزها بالشاشات وأنظمة الصوت.', 'غير مناسبة', 'c4') + '</div>', 560)
P[65] = cta(65)
# 66 dark: renewal timeline
yrs = ''.join(f'<div style="flex:1;text-align:center"><div style="width:22px;height:22px;border-radius:50%;margin:0 auto 10px;background:{c}"></div><div style="font-size:30px;font-weight:800;color:{t}">{y}</div><div style="font-size:20px;color:var(--mist-400)">{s}</div></div>' for y,s,c,t in [('2023','رُسّيت','var(--sky-400)','#fff'),('2024','رُسّيت','var(--sky-400)','#fff'),('2025','رُسّيت','var(--sky-400)','#fff'),('2026','مطروحة الآن','#fff','var(--sky-400)')])
P[66] = dark(66, 200, f'''<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:22px"><div class="dtxt" style="font-weight:700">تجديد رخص وبرامج الأمن السيبراني</div><span class="dchip">تجديد لمنافسة سابقة</span></div>
<div style="position:relative;display:flex"><div style="position:absolute;top:10px;right:12%;left:12%;height:2px;background:rgba(77,163,255,.35)"></div>{yrs}</div>''', 700)
# 67 light: previous values table (illustrative)
rows = ''.join(f'<div class="row"><span style="width:120px;font-weight:800;color:var(--ink-900)">{y}</span><span style="flex:1">{v}</span><span style="width:170px;text-align:left">{c}</span></div>' for y,v,c in [('2026','مطروحة الآن','—'),('2025','4.2 مليون ريال','3 متقدمين'),('2024','4.8 مليون ريال','6 متقدمين'),('2023','3.9 مليون ريال','4 متقدمين')])
P[67] = light(67, f'''<div style="display:flex;justify-content:space-between;align-items:center"><div class="ct">نسخ سابقة من هذه المنافسة</div><span class="note">أرقام للتوضيح</span></div>
<div class="row" style="font-size:22px;color:var(--slate-500);font-weight:700"><span style="width:120px">السنة</span><span style="flex:1">قيمة الترسية</span><span style="width:170px;text-align:left">المتقدمون</span></div>{rows}''', 560)
# 68 dark: preference suggestion
P[68] = dark(68, 200, '''<div class="dct">تفضيلات الملاءمة · اقتراح من قراراتكم</div>
<div class="dtxt" style="font-size:30px;font-weight:700">«توريد التراخيص فقط لا يناسبنا»</div>
<div style="font-size:22px;color:var(--mist-100);margin-top:8px">لا يُطبَّق قبل موافقتكم، ويمكنكم إزالته في أي وقت.</div>
<div style="margin-top:18px"><span class="chip" style="background:var(--blue-500);color:#fff">موافقة</span> <span class="chip" style="background:rgba(255,255,255,.08);color:#fff">تجاهل</span></div>''', 700)
# 69 light: services screenshot
P[69] = light(69, '''<div style="display:flex;justify-content:space-between;align-items:center"><div class="ct" style="font-size:32px">خدماتنا</div><span class="chip c2" style="font-size:22px">حدّث خدماتنا</span></div>
<div class="note" style="font-size:22px;margin-bottom:8px">اكتبوا اسم شركتكم أو رابط موقعكم، أو ارفعوا ملفكم التعريفي.</div>
<div class="row"><span>أمن الشبكات</span><span class="chip c4">معتمدة</span></div>
<div class="row"><span>اختبار الاختراق</span><span class="chip c4">معتمدة</span></div>
<div class="row" style="background:var(--tint-50);border-radius:12px;padding:16px 18px;border:0"><span><span style="font-size:20px;color:var(--blue-500);font-weight:700">اقتراح جديد</span><br>مركز العمليات الأمنية</span><span><span class="chip" style="background:var(--blue-500);color:#fff">اعتماد</span> <span class="chip c4">تجاهل</span></span></div>''')
# 70 dark: contacts card blurred
crow = lambda t: f'<div style="display:flex;justify-content:space-between;align-items:center;padding:10px 0;border-bottom:1px solid rgba(77,163,255,.15)"><div><span class="dblur" style="width:190px"></span><div style="font-size:22px;color:var(--mist-100);margin-top:6px">{t}</div></div><span class="dchip">إظهار المحفوظ</span></div>'
P[70] = dark(70, 190, '<div class="dct">جهات الاتصال في الجهة</div>' + crow('مدير عام تقنية المعلومات') + crow('مدير إدارة المشاريع') + crow('مدير الأمن السيبراني'), 640)
# 71 light: company contacts search
prow = lambda t, d: f'<div class="row"><span><span class="blur" style="width:200px"></span><br><span style="font-size:22px">{t} · {d}</span></span><span class="chip c2">إظهار البريد</span></div>'
P[71] = light(71, '<div style="display:flex;justify-content:space-between;align-items:center"><div class="ct">البحث عن جهات اتصال</div><span class="blur" style="width:220px;height:26px"></span></div>' + prow('مدير المشتريات', 'إدارة المشتريات') + prow('مدير المشاريع', 'إدارة المشاريع') + prow('مدير الشراكات', 'تطوير الأعمال'), 560)
# 72 dark: search button
P[72] = dark(72, 200, '''<div style="display:inline-block;background:var(--blue-500);color:#fff;font-size:26px;font-weight:700;padding:14px 26px;border-radius:12px">ابحث عن جهات اتصال في هذه الجهة</div>
<div style="margin-top:22px;display:flex;gap:16px"><div style="flex:2;background:rgba(255,255,255,.06);border-radius:12px;padding:14px 20px;font-size:22px;color:var(--mist-400)">الجهة <span class="dblur" style="width:220px;margin-right:12px"></span></div><div style="flex:1;background:rgba(255,255,255,.06);border-radius:12px;padding:14px 20px;font-size:22px;color:var(--mist-400)">الموقع <span style="color:#fff;margin-right:8px">الرياض</span></div></div>''', 720)
# 73 light: what to do today
def tcol(title, items):
    its = ''.join(f'<div style="display:flex;justify-content:space-between;gap:10px;padding:10px 0;border-bottom:1px solid var(--line-200);font-size:22px;color:var(--ink-700)"><span>{i}</span><span class="chip c1" style="font-size:18px;padding:4px 10px">مناسبة جداً</span></div>' for i in items)
    return f'<div style="flex:1;border:1px solid var(--line-200);border-radius:16px;padding:18px 20px"><div style="font-size:24px;font-weight:800;color:var(--ink-900);margin-bottom:6px">{title}</div>{its}</div>'
P[73] = light(73, '<div class="ct">ماذا أفعل اليوم؟</div><div style="display:flex;gap:18px">' + tcol('تغلق قريباً', ['تشغيل خدمات أمن المعلومات', 'تجديد رخص الحماية']) + tcol('الأنسب لكم من الجديد', ['إدارة الثغرات السيبرانية', 'النسخ الاحتياطي والتعافي']) + '</div>', 560)
# 74 dark: chat
P[74] = dark(74, 190, '''<div style="display:flex;justify-content:flex-start"><div style="background:var(--blue-500);border-radius:18px;padding:12px 22px;font-size:24px;font-weight:500">ما المنافسات التي تغلق هذا الأسبوع وتناسبنا؟</div></div>
<div style="margin-top:16px;background:rgba(255,255,255,.06);border-radius:18px;padding:16px 22px;font-size:23px;line-height:1.55;color:var(--mist-100)"><span style="color:var(--sky-400);font-weight:700;text-decoration:underline">تشغيل خدمات أمن المعلومات</span> · تغلق خلال 4 أيام<br>مناسبة جداً: تشغيل خدمات أمن المعلومات من خدماتكم.</div>''', 690)
P[75] = cta(75)

for n, h in P.items():
    open(f'html/{n}.html', 'w', encoding='utf-8').write(h)
print('ok', len(P))

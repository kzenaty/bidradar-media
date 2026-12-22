import os
os.makedirs('html', exist_ok=True)
CSS = """
:root{--navy-900:#081733;--navy-800:#0b204d;--ink-900:#0b1b33;--ink-700:#3a4a63;--slate-500:#5a6b86;--blue-500:#1e5eff;--sky-400:#4da3ff;--mist-100:#dce6f5;--mist-400:#8fa6c8;--tint-50:#e9f0ff;--surface-50:#f6f8fb;--line-200:#e6ebf2;--green-700:#17734a;--green-50:#e7f6ee;--amber-700:#9a5b00;--amber-50:#fff4e0}
html,body{margin:0;padding:0}p{margin:0}
.cv{width:1080px;position:relative;overflow:hidden;font-family:"Tajawal",sans-serif;direction:rtl;box-sizing:border-box}
.cv *{box-sizing:border-box}
.logo{position:absolute;top:80px;left:80px;height:66px}
.txt{position:absolute;right:80px;left:80px}
.label{font-size:32px;font-weight:700;line-height:1.3;margin:0 0 34px;display:flex;align-items:center;gap:14px}
.num{display:inline-flex;align-items:center;justify-content:center;width:46px;height:46px;border-radius:10px;background:var(--blue-500);color:#fff;font-size:26px;font-weight:800}
.h{font-size:80px;font-weight:800;line-height:1.24}
.h em{font-style:normal}
.b{font-size:34px;font-weight:400;line-height:1.6;margin-top:30px}
.foot{position:absolute;bottom:52px;left:80px;right:80px;display:flex;justify-content:space-between;font-size:24px}
.dark{background:var(--navy-900);color:#fff}
.dark .glow{position:absolute;top:-260px;right:-260px;width:760px;height:760px;border-radius:50%;background:radial-gradient(closest-side,rgba(18,55,141,.95),rgba(8,23,51,0))}
.dark .arc{position:absolute;left:-520px;bottom:-560px;width:1120px;height:1120px;border-radius:50%;border:2px solid rgba(77,163,255,.14)}
.dark .label{color:var(--mist-400)}.dark .h em{color:var(--sky-400)}.dark .b{color:var(--mist-100)}.dark .foot{color:var(--mist-400)}
.light{background:var(--surface-50);color:var(--ink-900)}
.light .label{color:var(--blue-500)}.light .h em{color:var(--blue-500)}.light .b{color:var(--slate-500)}.light .foot{color:var(--slate-500)}
.cta{background:var(--blue-500);color:#fff}
.cta .glow{position:absolute;left:-300px;bottom:-300px;width:800px;height:800px;border-radius:50%;background:radial-gradient(closest-side,rgba(18,55,141,.85),rgba(30,94,255,0))}
.cta .label{color:rgba(255,255,255,.85)}.cta .b{color:#fff;opacity:.92}
.cta .contact{position:absolute;right:80px;bottom:150px;font-size:26px;line-height:1.6;direction:ltr;text-align:right}
.cta .btn{position:absolute;left:80px;bottom:160px;background:#fff;color:var(--blue-500);font-weight:800;font-size:34px;padding:20px 40px;border-radius:12px}
.dcard{position:absolute;right:80px;left:80px;background:var(--navy-800);border:1px solid rgba(77,163,255,.22);border-radius:24px;padding:30px 34px}
.card{position:absolute;right:80px;left:80px;background:#fff;border-radius:24px;box-shadow:0 24px 64px rgba(8,23,51,.12);border:1px solid var(--line-200);padding:30px 36px}
.chip{display:inline-block;font-size:22px;font-weight:700;padding:6px 16px;border-radius:8px;white-space:nowrap}
.c1{background:var(--green-50);color:var(--green-700)}.c2{background:var(--tint-50);color:var(--blue-500)}.c3{background:var(--amber-50);color:var(--amber-700)}.c4{background:#eef1f5;color:var(--slate-500)}
.row{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:15px 0;border-bottom:1px solid var(--line-200);font-size:25px;font-weight:500;color:var(--ink-700)}
.row:last-child{border-bottom:0}
.ct{font-size:27px;font-weight:800;color:var(--ink-900);margin-bottom:8px}
.dct{font-size:25px;font-weight:700;color:var(--mist-400);margin-bottom:14px}
.dtxt{font-size:27px;line-height:1.55;font-weight:500;color:#fff}
.drow{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px 0;border-bottom:1px solid rgba(77,163,255,.15);font-size:25px;color:var(--mist-100)}
.drow:last-child{border-bottom:0}
.dchip{display:inline-block;font-size:22px;font-weight:700;padding:6px 16px;border-radius:8px;background:rgba(77,163,255,.16);color:var(--sky-400);white-space:nowrap}
.blur{display:inline-block;height:22px;border-radius:6px;background:linear-gradient(90deg,#cfd7e3,#e4e9f0);filter:blur(3px);vertical-align:middle}
.dblur{display:inline-block;height:22px;border-radius:6px;background:rgba(220,230,245,.35);filter:blur(3px);vertical-align:middle}
.note{font-size:20px;color:var(--slate-500)}
"""
def head(h): return f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><link rel="stylesheet" href="../fonts.css"><style>{CSS}</style></head><body><div class="cv" style="height:{h}px">'
END='</div></body></html>'
def foot(pg=None):
    mid=f'<span dir="ltr">{pg}</span>' if pg else ''
    return f'<div class="foot"><span>منصة إدارة المنافسات</span>{mid}<span dir="ltr">bidradr.com</span></div>'
def slide(kind,h,label,h1,h2,sub,card,pg,num=None,top=250):
    logo='logo-color' if kind=='light' else 'logo-white'
    deco='<div class="glow"></div><div class="arc"></div>' if kind=='dark' else ''
    n=f'<span class="num">{num}</span>' if num else ''
    box='dcard' if kind=='dark' else 'card'
    z='zoom:1.22;' if h==1350 else ''
    cardh=f'<div class="{box}" style="bottom:{120 if h==1350 else 140}px;{z}">{card}</div>' if card else ''
    return head(h).replace('<div class="cv"',f'<div class="cv {kind}"')+f'''{deco}<img class="logo" src="../assets/{logo}.png">
<div class="txt" style="top:{top}px"><p class="label">{n}<span>{label}</span></p><p class="h"><span>{h1}</span><br><em>{h2}</em></p><p class="b">{sub}</p></div>{cardh}{foot(pg)}'''+END

S={}
H=1350
S['76-1']=slide('dark',H,'تحديثات نوفمبر وديسمبر','ما الجديد','في BidRadar؟','6 تحديثات تسهّل عمل فريق المنافسات.',None,'1 / 8',top=380).replace(foot('1 / 8'),'<div style="position:absolute;right:80px;bottom:150px;font-size:30px;font-weight:700;color:var(--sky-400)">اسحبوا للتالي ←</div>'+foot('1 / 8'))
S['76-2']=slide('light',H,'الملاءمة','كل منافسة','بمستوى واضح','«مناسبة جداً» أو «مناسبة» أو «قد تناسب»، ومعها سطر يوضح لماذا تناسبكم.',
'''<div class="row"><span style="font-weight:700;color:var(--ink-900)">تشغيل خدمات أمن المعلومات</span><span class="chip c1">مناسبة جداً</span></div>
<div style="font-size:23px;line-height:1.6;color:var(--ink-700);padding:12px 0 4px">لماذا تناسبكم؟ المنافسة تطلب تشغيل مركز عمليات أمنية، وهو من خدماتكم.</div>
<div style="margin-top:10px"><span class="chip c2">الخدمة المطابقة: الأمن السيبراني المدار · في الوصف</span></div>''','2 / 8',1)
S['76-3']=slide('dark',H,'رأيكم','رأيكم يحسّن','ما يصلكم','اضغطوا «مناسبة» أو «غير مناسبة»، فيقترح BidRadar تعديل تفضيلاتكم قبل موافقتكم.',
'''<div class="dct">اقتراح تفضيل من اختياراتكم</div>
<div class="dtxt" style="font-size:29px;font-weight:700">«توريد التراخيص وحده لا يناسبنا»</div>
<div style="font-size:22px;color:var(--mist-100);margin-top:10px">بُني الاقتراح على منافسات اخترتم أنها «غير مناسبة». <span style="color:var(--sky-400);text-decoration:underline">عرض المنافسات</span></div>
<div style="margin-top:18px;display:flex;gap:12px"><span class="chip" style="background:var(--blue-500);color:#fff">موافقة</span><span class="chip" style="background:rgba(255,255,255,.08);color:#fff">تجاهل</span></div>''','3 / 8',2)
S['76-4']=slide('light',H,'صفحة المنافسة','المنافسة كاملة','في صفحة واحدة','وصفها والغاية منها، وآخر موعد للاستفسارات، والمنافسون المحتملون في مجالكم.',
'''<div class="ct">تشغيل خدمات أمن المعلومات</div>
<div class="row"><span>الغاية من المنافسة</span><span style="color:var(--ink-900)">تشغيل مركز عمليات أمنية</span></div>
<div class="row"><span>آخر موعد للاستفسارات</span><span class="chip c3">بعد 5 أيام</span></div>
<div class="row"><span>المنافسون المحتملون</span><span><span class="blur" style="width:100px"></span> <span class="blur" style="width:90px"></span></span></div>''','4 / 8',3)
def col(t,items,cls,chip):
    its=''.join(f'<div style="padding:10px 0;border-bottom:1px solid rgba(77,163,255,.15);font-size:21px;color:var(--mist-100);line-height:1.4">{i}</div>' for i in items)
    return f'<div style="flex:1;background:rgba(255,255,255,.04);border-radius:14px;padding:16px 18px"><div style="font-size:20px;font-weight:800;color:#fff;margin-bottom:4px;white-space:nowrap">{t}</div>{its}<span class="dchip" style="margin-top:12px;font-size:18px">{chip}</span></div>'
S['76-5']=slide('dark',H,'ماذا أفعل اليوم؟','ابدؤوا يومكم','بالأهم','لوحة يومية تعرض ما يغلق قريباً، والجديد المناسب جداً، والأنسب لكم من جديد الأسبوع.',
'<div class="dct">ماذا أفعل اليوم؟</div><div style="display:flex;gap:14px">'+col('يغلق قريباً',['تجديد رخص الحماية','صيانة الشبكات'],'','خلال 3 أيام')+col('جديد ومناسب جداً',['إدارة الثغرات','مركز البيانات'],'','اليوم')+col('الأنسب هذا الأسبوع',['التعافي من الكوارث','أمن السحابة'],'','هذا الأسبوع')+'</div>','5 / 8',4)
S['76-6']=slide('light',H,'إدارة المنافسات','موعد لفريقكم','قبل الموعد الرسمي','موعد داخلي لكل منافسة، ومراحل أوضح، وسجل نشاط، وأداء الفريق ونسبة فوزه.',
'''<div class="ct">تشغيل خدمات أمن المعلومات</div>
<div class="row"><span>الموعد الداخلي للفريق</span><span class="chip c2">بعد 6 أيام</span></div>
<div class="row"><span>آخر موعد لتقديم العروض</span><span class="chip c4">بعد 10 أيام</span></div>
<div class="row" style="justify-content:flex-start;gap:10px"><span class="chip c4">مراجعة</span><span class="chip c4">تأكيد المشاركة</span><span class="chip c2">العرض الفني</span><span class="chip c4">العرض المالي</span></div>''','6 / 8',5)
S['76-7']=slide('dark',H,'المساعد','اسألوا','مساعد BidRadar','يجيب عن أسئلتكم عن المنافسات والترسيات، ويوضح عمّ بحث. وتجدونه في أعلى كل صفحة.',
'''<div style="display:flex;justify-content:flex-start"><div style="background:var(--blue-500);border-radius:18px;padding:12px 22px;font-size:24px;font-weight:500">كم منافسة طُرحت في مجالنا خلال آخر 30 يوماً؟</div></div>
<div style="margin-top:16px;background:rgba(255,255,255,.06);border-radius:18px;padding:16px 22px;font-size:23px;line-height:1.6;color:var(--mist-100)"><span style="color:var(--sky-400);font-weight:700">بحثتُ في:</span> منافسات الأمن السيبراني وتشغيل مراكز البيانات، آخر 30 يوماً.<br>ثم الجواب وقائمة المنافسات بروابطها.</div>''','7 / 8',6)
S['76-8']=head(H).replace('<div class="cv"','<div class="cv cta"')+'''<div class="glow"></div><img class="logo" src="../assets/logo-white.png">
<div class="txt" style="top:420px"><p class="label"><span>عرض حي</span></p><p class="h"><span>شاهدوا التحديثات</span><br><em>على منافساتكم</em></p><p class="b">عرض حي لفريقكم، على خدماتكم ونشاطاتكم.</p></div>
<div class="contact">bidradr.com<br>sales@bidradr.com</div><div class="btn">احجز عرضاً حياً للمنصة</div><div class="foot" style="color:rgba(255,255,255,.8)"><span>منصة إدارة المنافسات</span><span dir="ltr">8 / 8</span><span></span></div>'''+END
# 77 PostLight 1080
S['77']=slide('light',1080,'إدارة المنافسات','موعد فريقكم','غير موعد الجهة','موعد داخلي لكل منافسة، قبل آخر موعد لتقديم العروض.',
'''<div class="ct">تشغيل خدمات أمن المعلومات</div>
<div class="row"><span>الموعد الداخلي للفريق</span><span class="chip c2">بعد 6 أيام</span></div>
<div class="row"><span>آخر موعد لتقديم العروض</span><span class="chip c4">بعد 10 أيام</span></div>''',None,top=200).replace('bottom:140px','bottom:130px')
# 78 ScoreRing-style light 1080
ring='''<div style="display:flex;align-items:center;gap:56px"><div style="position:relative;width:250px;height:250px;flex:none"><svg width="250" height="250" viewBox="0 0 340 340" style="transform:rotate(-90deg)"><circle cx="170" cy="170" r="148" fill="none" stroke="#e9f0ff" stroke-width="24"/><circle cx="170" cy="170" r="148" fill="none" stroke="#1e5eff" stroke-width="24" stroke-linecap="round" stroke-dasharray="930 930"/></svg><div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center"><b style="font-size:96px;line-height:1;font-weight:800;color:var(--ink-900)">50</b><span style="font-size:24px;color:var(--slate-500)">منافسة</span></div></div>
<div style="flex:1"><div class="ct" style="display:flex;justify-content:space-between;align-items:center">أنسب المنافسات لشركتكم <span class="chip c2">PDF</span></div>
<div class="row"><span>1. تشغيل خدمات أمن المعلومات</span><span class="chip c1">مناسبة جداً</span></div>
<div class="row"><span>2. تجديد رخص الحماية</span><span class="chip c1">مناسبة جداً</span></div>
<div class="row"><span>3. صيانة الشبكات</span><span class="chip c2">مناسبة</span></div></div></div>'''
S['78']=slide('light',1080,'تحميل المنافسات','أنسب 50 منافسة لكم','في ملف واحد','ملف PDF جاهز للمشاركة مع فريقكم.',ring,None,top=200).replace('bottom:140px','bottom:130px')
for k,v in S.items(): open(f'html/{k}.html','w',encoding='utf-8').write(v)
print(len(S))

# ---- group 2
def tile(n,l):
    return f'<div style="flex:1;background:rgba(255,255,255,.05);border-radius:16px;padding:18px 20px;text-align:center"><div style="font-size:52px;font-weight:800;color:#fff;line-height:1.1">{n}</div><div style="font-size:22px;color:var(--mist-400);margin-top:6px">{l}</div></div>'
G={}
G['79']=slide('dark',1080,'أداء الفريق','نسبة فوز فريقكم','أمامكم في كل وقت','تحليلات الأداء ونسبة الفوز في مكان واحد.',
'<div style="display:flex;justify-content:space-between;align-items:center" class="dct"><span>أداء الفريق</span><span style="font-size:19px;font-weight:500">أرقام للتوضيح</span></div><div style="display:flex;gap:14px">'+tile('24','منافسة دخلناها')+tile('7','فزنا بها')+tile('<span dir="ltr">29%</span>','نسبة الفوز')+'</div>',None,top=200).replace('bottom:140px','bottom:130px')
G['80']=head(1080).replace('<div class="cv"','<div class="cv cta"')+'''<div class="glow"></div><img class="logo" src="../assets/logo-white.png">
<div class="txt" style="top:300px"><p class="label"><span>عرض حي</span></p><p class="h"><span>شاهدوا تحديثات BidRadar</span><br><em>على منافساتكم</em></p><p class="b">عرض حي لفريقكم، على خدماتكم ونشاطاتكم.</p></div>
<div class="contact">bidradr.com<br>sales@bidradr.com</div><div class="btn">احجز عرضاً حياً للمنصة</div>'''+END
G['81']=slide('light',1080,'الملاءمة','أي خدمة من خدماتكم','طابقت هذه المنافسة؟','سطر مع كل منافسة يوضح السبب.',
'''<div class="row"><span style="font-weight:700;color:var(--ink-900)">صيانة وتشغيل شبكات الاتصالات</span><span class="chip c1">مناسبة جداً</span></div>
<div style="font-size:23px;line-height:1.6;color:var(--ink-700);padding:12px 0 4px">لماذا تناسبكم؟ المنافسة تطلب صيانة الشبكات وتشغيلها، وهي من خدماتكم.</div>
<div style="margin-top:10px"><span class="chip c2">الخدمة المطابقة: تشغيل الشبكات · في العنوان</span></div>''',None,top=200).replace('bottom:140px','bottom:130px')
for k,v in G.items(): open(f'html/{k}.html','w',encoding='utf-8').write(v)

# ---- group 3
G3={}
G3['82']=slide('dark',1080,'تفضيلات الملاءمة','رأيكم في المنافسة','يحسّن ما يصلكم','«مناسبة» أو «غير مناسبة»، والقرار لكم.',
'''<div style="display:flex;justify-content:space-between;align-items:center"><div class="dtxt" style="font-weight:700">توريد تراخيص برمجيات مكتبية</div><span style="display:flex;gap:10px"><span class="chip" style="background:rgba(255,255,255,.08);color:#fff">مناسبة</span><span class="chip" style="background:var(--blue-500);color:#fff">غير مناسبة</span></span></div>
<div style="margin-top:18px;border-top:1px solid rgba(77,163,255,.15);padding-top:16px;font-size:23px;line-height:1.6;color:var(--mist-100)"><span style="color:var(--sky-400);font-weight:700">اقتراح:</span> «توريد التراخيص وحده لا يناسبنا» · <span style="text-decoration:underline">عرض المنافسات التي بُني عليها</span></div>''',None,top=200).replace('bottom:140px','bottom:130px')
rows=''.join(f'<div class="row"><span style="width:110px;font-weight:800;color:var(--ink-900)">{y}</span><span style="flex:1">{v}</span><span style="width:160px;text-align:left">{c}</span></div>' for y,v,c in [('2024','3.8 مليون ريال','5 متقدمين'),('2022','3.1 مليون ريال','4 متقدمين')])
G3['83']=slide('light',1080,'منافسات تتكرر','منافسة أُعيد طرحها؟','BidRadar تميّزها لكم','ونسخها السابقة منذ 2022، بقيمتها وعدد المتقدمين.',
f'''<div style="display:flex;justify-content:space-between;align-items:center"><div class="ct">صيانة أنظمة المراقبة الأمنية</div><span class="chip c3">أُعيد طرحها</span></div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:4px"><span class="note" style="font-size:21px">النسخ السابقة من هذه المنافسة</span><span class="note">أرقام للتوضيح</span></div>{rows}''',None,top=170).replace('bottom:140px','bottom:120px')
G3['84']=slide('dark',1080,'مساعد BidRadar','اسألوا المساعد الذكي،','واعرفوا عمّ بحث','تجدونه في أعلى كل صفحة.',
'''<div style="display:flex;justify-content:flex-start"><div style="background:var(--blue-500);border-radius:18px;padding:12px 22px;font-size:24px;font-weight:500">كم منافسة طُرحت في مجالنا خلال آخر 30 يوماً؟</div></div>
<div style="margin-top:16px;background:rgba(255,255,255,.06);border-radius:18px;padding:16px 22px;font-size:23px;line-height:1.6;color:var(--mist-100)"><span style="color:var(--sky-400);font-weight:700">بحثتُ في:</span> منافسات صيانة الشبكات وتشغيلها، آخر 30 يوماً.<br>ثم الجواب وقائمة المنافسات بروابطها.</div>''',None,top=200).replace('bottom:140px','bottom:130px')
for k,v in G3.items(): open(f'html/{k}.html','w',encoding='utf-8').write(v)

# ---- group 4
G4={}
G4['85']=slide('dark',1080,'ماذا أفعل اليوم؟','الجديد المناسب لكم','في أول اللوحة','وما يغلق قريباً، في لوحة يومية تبدأ بالأهم.',
'<div class="dct">ماذا أفعل اليوم؟</div><div style="display:flex;gap:14px">'+col('يغلق قريباً',['صيانة الشبكات','تجديد رخص الحماية'],'','خلال 3 أيام')+col('جديد ومناسب جداً',['تشغيل مركز البيانات','إدارة الثغرات'],'','اليوم')+col('الأنسب هذا الأسبوع',['أمن السحابة','التعافي من الكوارث'],'','هذا الأسبوع')+'</div>',None,top=180).replace('bottom:140px','bottom:130px')
prow=lambda t: f'<div class="row"><span><span class="blur" style="width:190px"></span><br><span style="font-size:22px">{t}</span></span><span class="chip c1">بيانات موثقة</span></div>'
G4['86']=slide('light',1080,'جهات الاتصال','البحث عن جهات الاتصال،','بالذكاء الاصطناعي','للوصول إلى الأشخاص المناسبين في الشركات والجهات التي تستهدفونها.',
'<div style="display:flex;justify-content:space-between;align-items:center"><div class="ct">جهات الاتصال</div><span class="blur" style="width:200px;height:26px"></span></div>'+prow('مدير المشتريات · إدارة المشتريات')+prow('مدير تقنية المعلومات · الإدارة التقنية'),None,top=170).replace('bottom:140px','bottom:120px')
drow=lambda t: f'<div class="drow"><span><span class="dblur" style="width:200px"></span></span><span style="font-size:22px">{t}</span></div>'
G4['90']=slide('dark',1080,'جهات الاتصال','قبل لقاء أعمال أو معرض','اعرفوا من ستقابلون','الشركات ومسؤولوها في BidRadar.',
'<div class="dct">الشركات المشاركة في المعرض</div>'+drow('مدير المبيعات · مدير المشاريع')+drow('مدير الشراكات · مدير المشتريات')+drow('مدير تطوير الأعمال'),None,top=180).replace('bottom:140px','bottom:130px')
G4['90']=G4['90'].replace('</style>','.h{font-size:68px}.h span{white-space:nowrap}</style>')
for k,v in G4.items(): open(f'html/{k}.html','w',encoding='utf-8').write(v)
G5={}
G5['87']=slide('light',1080,'جهات الاتصال','تتوسعون إلى منطقة جديدة؟','اعرفوا من فيها','الشركات والجهات في المنطقة، ومسؤولوها ومسمياتهم.',
'<div style="display:flex;justify-content:space-between;align-items:center"><div class="ct">جهات الاتصال</div><span class="chip c1">المنطقة الشرقية</span></div>'+prow('مدير المشتريات · إدارة المشتريات')+prow('مدير المشاريع · إدارة المشاريع'),None,top=170).replace('bottom:140px','bottom:120px')
vrow=lambda t: f'<div class="drow"><span><span class="dblur" style="width:180px"></span><br><span style="font-size:22px">{t}</span></span><span style="font-size:22px;color:var(--sky-400)">بريد وهاتف موثقان</span></div>'
G5['88']=slide('dark',1080,'جهات الاتصال','بيانات تواصل موثقة','لفريق المبيعات','ليتواصل فريقكم مع الأشخاص المناسبين في الشركات التي يستهدفها.',
'<div class="dct">بيانات التواصل</div>'+vrow('مدير تقنية المعلومات')+vrow('مدير المشتريات'),None,top=180).replace('bottom:140px','bottom:130px')
G5['89']=slide('light',1080,'جهات الاتصال','تبيعون للقطاع الخاص؟','اعرفوا الأشخاص المناسبين','في الشركات التي تستهدفونها، بمسمياتهم وإداراتهم.',
'<div style="display:flex;justify-content:space-between;align-items:center"><div class="ct">جهات الاتصال</div><span class="blur" style="width:200px;height:26px"></span></div>'+prow('مدير تقنية المعلومات · الإدارة التقنية')+prow('مدير العمليات · إدارة العمليات'),None,top=170).replace('bottom:140px','bottom:120px')
for k,v in G5.items(): open(f'html/{k}.html','w',encoding='utf-8').write(v)
for k in ('87','89'):
    G5[k]=G5[k].replace('top:170px','top:240px').replace('</style>','.h{font-size:66px}.h span,.h em{white-space:nowrap}</style>')
    open(f'html/{k}.html','w',encoding='utf-8').write(G5[k])

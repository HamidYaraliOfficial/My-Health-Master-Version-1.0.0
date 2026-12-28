"""Compose 1600x900 store images from real app screenshots (Chromium renders the text, so Persian shaping/RTL is correct)."""
import sys, os, base64
from playwright.sync_api import sync_playwright
SH, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
FONT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'web', 'fonts'))
T = {  # (en title, en sub, fa title, fa sub, screens)
 1:('My Health Master','Your personal health companion — records, medications and trends in one private place.','مدیر سلامت من','همراه شخصی سلامت شما — پرونده‌ها، داروها و روندها در یک جای خصوصی.',['records','care','home','insights','profile_dark']),
 2:('Everything at a glance','Vitals, today\'s doses and your next appointment on one calm dashboard.','همه‌چیز در یک نگاه','شاخص‌ها، داروهای امروز و نوبت بعدی در یک داشبورد آرام.',['home','home_dark','addvital']),
 3:('Records and lab results','Sort documents by category and keep results with the reference range from your report.','پرونده‌ها و آزمایش‌ها','اسناد را دسته‌بندی کنید و نتایج را با محدودهٔ مرجع گزارش خود نگه دارید.',['records','labs','addmed']),
 4:('Medications and vitals','Log every dose and measurement, then see the history as clear charts.','داروها و شاخص‌ها','هر نوبت مصرف و اندازه‌گیری را ثبت کنید و تاریخچه را در نمودار ببینید.',['care','weight','addvital']),
 5:('Insights in light and dark','Trends built only from what you record — never fake numbers.','تحلیل در حالت روشن و تاریک','روندهایی که فقط از ثبت‌های خودتان ساخته می‌شوند؛ بدون عدد ساختگی.',['insights','insights_dark','weight_dark']),
 6:('Family and appointments','Separate profiles for each family member and a simple appointment list.','خانواده و نوبت‌ها','پروفایل جدا برای هر عضو خانواده و فهرست ساده نوبت‌ها.',['appts','family','onboarding']),
 7:('Private and offline','No account, no internet permission. English and فارسی, with real RTL.','خصوصی و آفلاین','بدون حساب کاربری و بدون مجوز اینترنت. فارسی و English با چیدمان واقعی راست‌به‌چپ.',['profile','profile_dark','create']),
}
def b64(p): return 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
def html(n, lang):
    en = lang=='en'; t = T[n]; title, sub = (t[0],t[1]) if en else (t[2],t[3]); scr = t[4]
    w = 262 if len(scr)==5 else 340; gap = 18 if len(scr)==5 else 36
    phones=''
    for i,s in enumerate(scr):
        big = (len(scr)==5 and i==2); ww = w+40 if big else w
        mt = 150 if (len(scr)==5 and not big) else (60 if big else 20)
        phones += f'<div class="ph" style="width:{ww}px;margin-top:{mt}px"><img src="{b64(f"{SH}/{lang}/{s}.png")}"></div>'
    return f'''<html lang="{lang}" dir="{'ltr' if en else 'rtl'}"><style>
@font-face{{font-family:V;src:url(file://{FONT}/vazir-Bold.woff2);font-weight:700}}@font-face{{font-family:V;src:url(file://{FONT}/vazir-Regular.woff2);font-weight:400}}
@font-face{{font-family:I;src:url(file://{FONT}/inter-Bold.woff2);font-weight:700}}@font-face{{font-family:I;src:url(file://{FONT}/inter-Regular.woff2);font-weight:400}}
*{{box-sizing:border-box;margin:0}}body{{width:1600px;height:900px;overflow:hidden;background:linear-gradient(135deg,#EAF2FF,#F7FAFF 55%,#DCE9FF);font-family:{'I' if en else 'V'},V,I,sans-serif;color:#102A56;position:relative}}
.t{{position:absolute;top:50px;{'left' if en else 'right'}:80px;width:{ '1440px' if n!=1 else '900px'}}}h1{{font-size:{54 if n!=1 else 64}px;font-weight:700;line-height:1.25}}p{{font-size:26px;color:#4B5E80;margin-top:10px;max-width:980px;line-height:1.6}}
.row{{position:absolute;left:0;right:0;top:{ 225 if n!=1 else 195}px;display:flex;justify-content:center;gap:{gap}px;direction:ltr}}
.ph{{border:9px solid #0E1626;border-radius:44px;overflow:hidden;background:#0E1626;box-shadow:0 30px 60px rgba(16,42,86,.28)}}.ph img{{display:block;width:100%}}
.f{{position:absolute;bottom:14px;left:0;right:0;text-align:center;font-size:17px;color:#fff;background:rgba(16,42,86,.0);}}
.tag{{position:absolute;bottom:0;left:0;right:0;height:52px;background:rgba(37,99,235,.95);color:#fff;display:flex;align-items:center;justify-content:center;font-size:20px;gap:30px}}
</style><body><div class="t"><h1>{title}</h1><p>{sub}</p></div><div class="row">{phones}</div>
<div class="tag"><span>{'Designed by Hamid &amp; Hamed Yarali' if en else 'طراحی و ساخت: حمید و حامد یارعلی (Hamid &amp; Hamed Yarali)'}</span><span>{'Screens simulated from the app with Demo data' if en else 'تصاویر شبیه‌سازی‌شده از خود برنامه با داده‌های نمایشی'}</span></div></body></html>'''
with sync_playwright() as p:
    b = p.chromium.launch(args=['--allow-file-access-from-files']); pg = b.new_page(viewport={'width':1600,'height':900})
    for lang in ('en','fa'):
        for n in T:
            f=f'/tmp/sc_{lang}{n}.html'; open(f,'w').write(html(n,lang)); pg.goto('file://'+f); pg.wait_for_timeout(300)
            pg.screenshot(path=f'{OUT}/store-{n:02d}-{lang}.png')
    b.close()
print('composed')

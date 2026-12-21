# -*- coding: utf-8 -*-
import json, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from data import *

ROOT = Path(__file__).resolve().parent.parent
AMAP = {a["slug"]: a for a in AREAS}
urls = []

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"

ORG = {"@context": "https://schema.org", "@type": ["LegalService", "Attorney"], "@id": SITE + "/#firma",
       "name": NAME, "url": SITE + "/", "telephone": "+90 551 244 34 35", "email": MAIL,
       "image": SITE + "/assets/og.png", "logo": SITE + "/assets/favicon.svg", "priceRange": "$$",
       "address": {"@type": "PostalAddress", "streetAddress": "Cevizli Mah. Nursanlar Plaza-3 No: 52", "addressLocality": "Kartal",
                   "addressRegion": "İstanbul", "addressCountry": "TR"},
       "areaServed": [{"@type": "AdministrativeArea", "name": d["name"] + ", İstanbul"} for d in DISTRICTS],
       "knowsAbout": [a["name"] for a in AREAS]}
ORG["priceRange"] = None; del ORG["priceRange"]

def crumbs_ld(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(trail)]}

def page(path, title, desc, body, active="", head_extra="", schema=None, trail=None, hero=None):
    urls.append(path)
    full = title if NAME in title else f"{title} | {NAME}"
    sch = [ORG] if path == "/" else [{"@context": "https://schema.org", "@type": "LegalService", "@id": SITE + "/#firma", "name": NAME}]
    if trail: sch.append(crumbs_ld(trail))
    sch += schema or []
    nav = [("Anasayfa", "/"), ("Hakkımızda", "/hakkimizda/"), ("Çalışma Alanları", "/calisma-alanlari/"), ("Blog", "/blog/"), ("İletişim", "/iletisim/")]
    navh = "".join(f'<a href="{u}"{" aria-current=page" if (active == u) else ""}>{n}</a>' for n, u in nav)
    fa = "".join(f'<li><a href="/calisma-alanlari/{a["slug"]}/">{a["name"]}</a></li>' for a in AREAS)
    fd = "".join(f'<li><a href="/blog/{d["slug"]}/">{d["name"]} Avukat</a></li>' for d in DISTRICTS[:7])
    fd2 = "".join(f'<li><a href="/blog/{d["slug"]}/">{d["name"]} Avukat</a></li>' for d in DISTRICTS[7:])
    html = f'''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(full)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}{path}"><meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#101a2e"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<meta property="og:locale" content="tr_TR"><meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{esc(full)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/assets/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/style.css">{head_extra}
{"".join(ld(s) for s in sch)}</head><body>
<a class="skip" href="#icerik">İçeriğe geç</a>
<header class="site"><div class="wrap">
<a class="logo" href="/" aria-label="{NAME} anasayfa"><svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="3" fill="#9a7330"/><text x="20" y="29" text-anchor="middle" font-family="Georgia,serif" font-size="26" font-weight="700" fill="#101a2e">§</text></svg><span><b>Babayiğit</b><small>Hukuk ve Danışmanlık</small></span></a>
<nav class="main" aria-label="Ana menü">{navh}</nav>
<a class="tel" href="tel:{TEL_INTL}">{TEL}</a></div></header>
<main id="icerik">{body}</main>
<footer class="site"><div class="wrap"><div class="fgrid">
<div><h2>{NAME}</h2><address style="font-style:normal">{ADDR}<br><a href="tel:{TEL_INTL}">{TEL}</a><br><a href="mailto:{MAIL}">{MAIL}</a></address>
<p style="margin-top:1rem"><a href="https://wa.me/{TEL_INTL[1:]}" rel="noopener">WhatsApp ile yazın</a></p></div>
<div><h2>Çalışma Alanları</h2><ul>{fa}</ul></div>
<div><h2>Anadolu Yakası</h2><div style="display:grid;grid-template-columns:1fr 1fr;gap:0 1rem"><ul>{fd}</ul><ul>{fd2}</ul></div></div></div>
<p class="legal">Bu sitedeki içerikler genel bilgilendirme amaçlıdır; hukuki tavsiye niteliği taşımaz ve avukat-müvekkil ilişkisi kurmaz. Her olay kendi özelliklerine göre değerlendirilmelidir. © 2026 {NAME}</p></div></footer>
</body></html>'''
    out = ROOT / path.lstrip("/") / "index.html" if path != "/404.html" else ROOT / "404.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")

def head(h1, lead, trail_items):
    cr = ' &rsaquo; '.join(f'<a href="{u}">{n}</a>' for n, u in trail_items[:-1]) + f' &rsaquo; {trail_items[-1][0]}'
    return f'<div class="page-head"><div class="wrap"><div class="crumbs">{cr}</div><h1>{esc(h1)}</h1><p>{esc(lead)}</p></div></div>'

def cta(text="Hukuki durumunuzu birlikte değerlendirelim"):
    return f'<section class="cta"><div class="wrap"><h2>{text}</h2><p>Randevu için arayabilir, e-posta veya WhatsApp ile yazabilirsiniz.</p><div class="btns"><a class="btn p" href="tel:{TEL_INTL}">{TEL}</a><a class="btn s" href="mailto:{MAIL}">E-posta gönderin</a><a class="btn s" href="/iletisim/">İletişim sayfası</a></div></div></section>'

def area_cards(slugs=None):
    return '<div class="grid">' + "".join(f'<a class="card" href="/calisma-alanlari/{a["slug"]}/"><h3>{a["name"]}</h3><p>{esc(a["short"])}</p></a>' for a in AREAS if not slugs or a["slug"] in slugs) + "</div>"

def dist_chips(skip=None):
    return '<ul class="chips">' + "".join(f'<li><a href="/blog/{d["slug"]}/">{d["name"]} Avukat</a></li>' for d in DISTRICTS if d["slug"] != skip) + "</ul>"

def faq_html(faqs): return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs)
def faq_ld(faqs): return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
NOTE = '<p class="note">Bu sayfadaki bilgiler genel niteliktedir; süre ve şartlar olayın özelliklerine ve güncel mevzuata göre değişebilir. Somut durumunuz için bir avukata danışınız.</p>'

# ---- Anasayfa
home_faq = [("Büronuz nerede, randevu nasıl alınır?", f"Büromuz {ADDR} adresindedir. {TEL} numaralı telefondan, {MAIL} adresinden veya WhatsApp üzerinden randevu alabilirsiniz."),
            ("Hangi ilçelere hizmet veriyorsunuz?", "Büromuz Kartal'dadır; İstanbul'un Anadolu Yakası'ndaki tüm ilçelerde (Adalar, Ataşehir, Beykoz, Çekmeköy, Kadıköy, Kartal, Maltepe, Pendik, Sancaktepe, Sultanbeyli, Şile, Tuzla, Ümraniye, Üsküdar) müvekkillerimizle çalışıyoruz. Gerekli hâllerde çevrimiçi görüşme yapılır."),
            ("İlk görüşmede ne konuşulur?", "Olay dinlenir, elinizdeki belgeler gözden geçirilir, olası hukuki yollar ve süreler hakkında bilgi verilir. Ücretlendirme ve sürecin nasıl ilerleyeceği yazılı olarak netleştirilir.")]
page("/", "Kartal Avukat | Babayiğit Hukuk ve Danışmanlık",
     "Kartal merkezli hukuk bürosu: ceza, aile, iş, gayrimenkul ve miras, ticaret ve sigorta hukuku alanlarında İstanbul Anadolu Yakası'nda hukuki danışmanlık ve dava takibi.",
     f'''<div class="hero"><div class="wrap"><span class="eyebrow">Kartal · İstanbul</span>
<h1>Hukuki süreçlerde açık ve düzenli yol arkadaşlığı</h1>
<p class="lead">Babayiğit Hukuk ve Danışmanlık; ceza, aile, iş, gayrimenkul ve miras, ticaret ve sigorta hukuku alanlarında İstanbul Anadolu Yakası'ndaki bireylere ve işletmelere hukuki danışmanlık ve dava takibi sunar.</p>
<div class="btns"><a class="btn p" href="tel:{TEL_INTL}">{TEL}</a><a class="btn s" href="/calisma-alanlari/">Çalışma alanlarımız</a></div></div></div>
<section><div class="wrap"><span class="eyebrow">Çalışma alanları</span><h2>Hangi konularda destek veriyoruz?</h2>{area_cards()}</div></section>
<section class="alt"><div class="wrap cols"><div><span class="eyebrow">Yaklaşımımız</span><h2>Her dosyada üç ilke</h2></div>
<div class="prose"><p><b>Açıklık.</b> Süreç, olası sonuçlar ve maliyet kalemleri baştan ve anlaşılır bir dille anlatılır.</p><p><b>Düzen.</b> Süreler takip edilir, dosyadaki gelişmeler müvekkile zamanında bildirilir.</p><p><b>Gizlilik.</b> Müvekkilimizin anlattığı her şey, avukatlık meslek kurallarının gerektirdiği gizlilikle korunur.</p></div></div></section>
<section><div class="wrap"><span class="eyebrow">Süreç</span><h2>Birlikte nasıl çalışıyoruz?</h2>
<ol class="steps"><li><b>Görüşme</b>Olayı ve belgeleri dinler, inceleriz.</li><li><b>Değerlendirme</b>Hukuki yolları, süreleri ve beklentileri açıkça paylaşırız.</li><li><b>Takip</b>Başvuru veya dava sürecini yürütür, gelişmeleri bildiririz.</li><li><b>Bilgilendirme</b>Dosya sonuçlandığında yapılacakları birlikte netleştiririz.</li></ol></div></section>
<section class="alt"><div class="wrap"><span class="eyebrow">Anadolu Yakası</span><h2>Bulunduğunuz ilçede hukuki destek</h2><p class="prose">Büromuz Kartal'dadır; Anadolu Yakası'ndaki tüm ilçelerde müvekkillerimizle çalışıyoruz. İlçenizi seçerek o bölgeye özel bilgilere ulaşabilirsiniz.</p>{dist_chips()}</div></section>
<section><div class="wrap prose"><span class="eyebrow">Sık sorulanlar</span><h2>Merak ettikleriniz</h2>{faq_html(home_faq)}</div></section>{cta()}''',
     active="/", schema=[faq_ld(home_faq)])

# ---- Hakkımızda
page("/hakkimizda/", "Hakkımızda: Babayiğit Hukuk ve Danışmanlık",
     "Babayiğit Hukuk ve Danışmanlık, Kartal merkezli hukuk bürosudur. Çalışma ilkelerimizi, hizmet alanlarımızı ve iletişim bilgilerimizi bu sayfada bulabilirsiniz.",
     head("Hakkımızda", "Kartal'da, Anadolu Yakası'ndaki bireylerin ve işletmelerin hukuki ihtiyaçları için çalışan bir hukuk bürosu.", [("Anasayfa", "/"), ("Hakkımızda", "/hakkimizda/")]) +
     f'''<section><div class="wrap cols"><div class="prose"><h2>Büromuz</h2>
<p>Babayiğit Hukuk ve Danışmanlık, İstanbul'un Kartal ilçesinde hizmet veren bir hukuk bürosudur. Ceza, aile, iş, gayrimenkul ve miras, ticaret ve sözleşmeler ile sigorta hukuku alanlarında bireylere ve işletmelere hukuki danışmanlık ve dava takibi sunuyoruz.</p>
<p>Amacımız, müvekkilimizin hukuki durumunu anlaşılır bir dille ortaya koymak, süreç boyunca onu düzenli olarak bilgilendirmek ve her adımı mevzuata ve avukatlık meslek kurallarına uygun yürütmektir.</p>
<h2>Çalışma ilkelerimiz</h2><ul><li><b>Dürüst bilgilendirme:</b> Sonuç vaat etmeyiz; olası yolları, süreleri ve riskleri olduğu gibi anlatırız.</li><li><b>Gizlilik:</b> Müvekkil ile paylaşılan bilgiler gizlilik yükümlülüğü kapsamında korunur.</li><li><b>Süre takibi:</b> Hak düşürücü süreler ve duruşma tarihleri takvime işlenir.</li><li><b>Erişilebilirlik:</b> Randevu ile yüz yüze, ayrıca telefon ve çevrimiçi görüşme imkânı sunarız.</li></ul>
<h2>Hizmet verdiğimiz bölge</h2><p>Büromuz Kartal'dadır; İstanbul Anadolu Yakası'ndaki tüm ilçelerde müvekkillerimizle çalışıyoruz.</p>{dist_chips()}</div>
<aside><address class="office"><b>{NAME}</b><br>{ADDR}<br><br>Telefon: <a href="tel:{TEL_INTL}">{TEL}</a><br>E-posta: <a href="mailto:{MAIL}">{MAIL}</a></address>
<p class="note">Avukatlık mesleği, reklam ve tanıtım konusunda sınırlamalara tabidir. Bu sitede yalnızca bilgilendirme amaçlı içerik yer alır.</p></aside></div></section>{cta()}''',
     active="/hakkimizda/", trail=[("Anasayfa", "/"), ("Hakkımızda", "/hakkimizda/")])

# ---- Çalışma alanları
page("/calisma-alanlari/", "Çalışma Alanları: Ceza, Aile, İş, Gayrimenkul, Ticaret, Sigorta",
     "Kartal'da ceza hukuku, aile hukuku, iş hukuku, gayrimenkul ve miras hukuku, ticaret ve sözleşmeler ile sigorta hukuku alanlarında hukuki danışmanlık ve dava takibi.",
     head("Çalışma Alanları", "Altı temel alanda hukuki danışmanlık ve dava takibi.", [("Anasayfa", "/"), ("Çalışma Alanları", "/calisma-alanlari/")]) +
     f'<section><div class="wrap">{area_cards()}<p class="note">Listede yer almayan bir konu için de bize ulaşabilirsiniz; uygun olup olmadığını ilk görüşmede birlikte değerlendiririz.</p></div></section>' + cta(),
     active="/calisma-alanlari/", trail=[("Anasayfa", "/"), ("Çalışma Alanları", "/calisma-alanlari/")])

for a in AREAS:
    p = f"/calisma-alanlari/{a['slug']}/"
    others = "".join(f'<li><a href="/calisma-alanlari/{b["slug"]}/">{b["name"]}</a></li>' for b in AREAS if b is not a)
    body = head(a["name"], a["lead"], [("Anasayfa", "/"), ("Çalışma Alanları", "/calisma-alanlari/"), (a["name"], p)]) + f'''
<section><div class="wrap cols"><div class="prose"><h2>{a["name"]} alanında hizmetlerimiz</h2><ul>{"".join(f"<li>{esc(s)}</li>" for s in a["services"])}</ul>
<h2>Çalışma şeklimiz</h2><p>{esc(a["process"])}</p>
<h2>Sık sorulan sorular</h2>{faq_html(a["faq"])}{NOTE}</div>
<aside><address class="office"><b>Randevu</b><br>{ADDR}<br><br><a href="tel:{TEL_INTL}">{TEL}</a><br><a href="mailto:{MAIL}">{MAIL}</a></address>
<h3 style="margin-top:2rem">Diğer alanlar</h3><ul class="prose">{others}</ul></aside></div></section>
<section class="alt"><div class="wrap"><h2>İlçenize özel bilgiler</h2>{dist_chips()}</div></section>{cta()}'''
    page(p, f"{a['name']} Kartal Avukat", a["meta"], body, active="/calisma-alanlari/",
         trail=[("Anasayfa", "/"), ("Çalışma Alanları", "/calisma-alanlari/"), (a["name"], p)], schema=[faq_ld(a["faq"])])

# ---- Blog
page("/blog/", "Blog: İstanbul Anadolu Yakası Avukat Rehberi",
     "İstanbul Anadolu Yakası'ndaki ilçelere göre hukuki danışmanlık ve dava takibi rehberi: Kartal, Pendik, Maltepe, Kadıköy, Ataşehir, Ümraniye ve diğer ilçeler.",
     head("Blog", "Anadolu Yakası'ndaki her ilçe için hukuki danışmanlık ve dava takibi rehberi.", [("Anasayfa", "/"), ("Blog", "/blog/")]) +
     '<section><div class="wrap"><div class="grid">' + "".join(f'<a class="card" href="/blog/{d["slug"]}/"><h3>{d["name"]} Avukatlık: Hukuki Danışmanlık ve Dava Takibi</h3><p>{esc(d["ctx"].split(";")[0] + ".")}</p></a>' for d in DISTRICTS) + "</div></div></section>" + cta(),
     active="/blog/", trail=[("Anasayfa", "/"), ("Blog", "/blog/")])

for d in DISTRICTS:
    p = f"/blog/{d['slug']}/"; t = f"{d['name']} Avukatlık: Hukuki Danışmanlık ve Dava Takibi"; n = d["name"]
    faqs = [(f"{n} bölgesinde yaşıyorum, görüşme için büronuza gelmem gerekir mi?", f"Zorunlu değildir. Büromuz Kartal'dadır; ancak {d['loc']} yaşayan veya çalışan müvekkillerimizle telefon ve çevrimiçi görüşme yoluyla da çalışabiliriz. Belge imzası gibi gerekli işlemler için randevu verilir."),
            (f"{n} avukat seçerken nelere dikkat edilmelidir?", "Avukatın çalışma alanını, sürecin nasıl yürütüleceğini, bilgilendirme şeklini ve ücretlendirmenin yazılı olarak belirlenmesini baştan netleştirmek önemlidir. Avukattan sonuç garantisi beklememek gerekir.")]
    focus = "".join(f'<h3><a href="/calisma-alanlari/{s}/">{AMAP[s]["name"]}</a></h3><p>{esc(c)}</p>' for s, c in d["focus"])
    body = head(t, ("Büromuzun bulunduğu ilçede ve çevresinde hukuki destek alanlarımız." if n == "Kartal" else f"{n} ve çevresinde yaşayanlar için Kartal merkezli büromuzun hukuki destek alanları."), [("Anasayfa", "/"), ("Blog", "/blog/"), (t, p)]) + f'''
<section><div class="wrap cols"><article class="prose"><p>{esc(d["ctx"])}</p>
<p>Babayiğit Hukuk ve Danışmanlık olarak {d["loc"]} yaşayan ve çalışan kişilere ve işletmelere hukuki danışmanlık ve dava takibi hizmeti veriyoruz. Aşağıda bu bölgede sık karşılaşılan hukuki ihtiyaçları ve bunlara ilişkin çalışma alanlarımızı bulabilirsiniz.</p>
<h2>{d["loc"]} sık karşılaşılan hukuki ihtiyaçlar</h2>{focus}
<h2>Büromuza ulaşım ve görüşme</h2><p>{esc(d["access"])}</p>
<h2>Süreç nasıl işler?</h2><ol><li>Telefon, e-posta veya WhatsApp ile randevu alırsınız.</li><li>Olayı ve elinizdeki belgeleri birlikte inceleriz.</li><li>Hukuki yolları, süreleri ve olası maliyet kalemlerini açıklarız.</li><li>Karar verdiğinizde başvuru veya dava sürecini yürütür, gelişmeleri size bildiririz.</li></ol>
<h2>Sık sorulan sorular</h2>{faq_html(faqs)}{NOTE}</article>
<aside><address class="office"><b>Randevu</b><br>{ADDR}<br><br><a href="tel:{TEL_INTL}">{TEL}</a><br><a href="mailto:{MAIL}">{MAIL}</a></address>
<h3 style="margin-top:2rem">Çalışma alanları</h3>{area_cards()}</aside></div></section>
<section class="alt"><div class="wrap"><h2>Diğer ilçeler</h2><ul class="chips">{"".join(f'<li><a href="/blog/{x["slug"]}/">{x["name"]} Avukat</a></li>' for x in DISTRICTS if x is not d)}</ul></div></section>{cta()}'''
    art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": t, "datePublished": DATE, "dateModified": DATE, "inLanguage": "tr",
           "mainEntityOfPage": SITE + p, "author": {"@id": SITE + "/#firma"}, "publisher": {"@id": SITE + "/#firma"}, "image": SITE + "/assets/og.png"}
    page(p, t, f"{n} ve çevresinde ceza, aile, iş, gayrimenkul, ticaret ve sigorta hukuku alanlarında hukuki danışmanlık ve dava takibi. Kartal merkezli büromuzla randevu alın.",
         body, active="/blog/", trail=[("Anasayfa", "/"), ("Blog", "/blog/"), (t, p)], schema=[art, faq_ld(faqs)])

# ---- İletişim
page("/iletisim/", "İletişim: Kartal Hukuk Bürosu Randevu",
     f"Babayiğit Hukuk ve Danışmanlık iletişim: {ADDR}. Telefon {TEL}, e-posta {MAIL}. Randevu için arayın veya yazın.",
     head("İletişim", "Randevu için arayabilir, e-posta veya WhatsApp ile yazabilirsiniz.", [("Anasayfa", "/"), ("İletişim", "/iletisim/")]) +
     f'''<section><div class="wrap cols"><div><address class="office"><b>{NAME}</b><br>{ADDR}<br><br>
Telefon: <a href="tel:{TEL_INTL}">{TEL}</a><br>E-posta: <a href="mailto:{MAIL}">{MAIL}</a><br>WhatsApp: <a href="https://wa.me/{TEL_INTL[1:]}" rel="noopener">{TEL}</a></address>
<div class="btns"><a class="btn d" href="https://www.google.com/maps/search/?api=1&amp;query={esc("Nursanlar Plaza-3 Cevizli Kartal İstanbul".replace(" ", "+"))}" rel="noopener">Yol tarifi al</a></div></div>
<div class="prose"><h2>Randevu nasıl alınır?</h2><p>Telefonla veya e-postayla bize ulaşın; konuyu kısaca belirtin. Size uygun bir görüşme zamanı belirleyelim. Görüşme büromuzda yüz yüze, telefonla veya çevrimiçi yapılabilir.</p>
<p>Lütfen e-postada kimlik numarası, banka bilgisi gibi hassas bilgileri paylaşmayın; belgeleri ilk görüşmede veya güvenli yollarla iletebilirsiniz.</p><h2>Hizmet bölgesi</h2><p>İstanbul Anadolu Yakası'ndaki tüm ilçeler.</p>{dist_chips()}</div></div></section>''',
     active="/iletisim/", trail=[("Anasayfa", "/"), ("İletişim", "/iletisim/")],
     schema=[{"@context": "https://schema.org", "@type": "ContactPage", "url": SITE + "/iletisim/", "mainEntity": {"@id": SITE + "/#firma"}}])

# ---- 404
page("/404.html", "Sayfa bulunamadı", "Aradığınız sayfa bulunamadı.",
     f'<section><div class="wrap prose"><h1>Sayfa bulunamadı</h1><p>Aradığınız sayfa taşınmış veya silinmiş olabilir. Aşağıdaki bağlantılardan devam edebilirsiniz.</p><div class="btns"><a class="btn d" href="/">Anasayfa</a><a class="btn d" href="/calisma-alanlari/">Çalışma alanları</a><a class="btn d" href="/iletisim/">İletişim</a></div></div></section>')
urls.remove("/404.html")
(ROOT / "404.html").write_text((ROOT / "404.html").read_text(encoding="utf-8").replace('content="index,follow,max-image-preview:large"', 'content="noindex"'), encoding="utf-8")

# ---- sitemap, robots, CNAME, .nojekyll, favicon
pr = lambda u: "1.0" if u == "/" else ("0.8" if u.count("/") <= 2 else "0.7")
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{DATE}</lastmod><priority>{pr(u)}</priority></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
(ROOT / "CNAME").write_text("babayigithukuk.com.tr\n")
(ROOT / ".nojekyll").write_text("")
(ROOT / "assets" / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="6" fill="#101a2e"/><text x="20" y="30" text-anchor="middle" font-family="Georgia,serif" font-size="28" font-weight="700" fill="#c19a4b">§</text></svg>')
print(len(urls), "pages")

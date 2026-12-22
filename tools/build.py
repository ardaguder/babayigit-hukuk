# -*- coding: utf-8 -*-
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from data import *

ROOT = Path(__file__).resolve().parent.parent
BASE = "/babayigit-hukuk"  # github.io proje adresi önizlemesi; alan adına geçince "" yap ve yeniden derle
urls = []
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
ld = lambda o: '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False, separators=(",", ":")) + "</script>"
ORG = {"@context": "https://schema.org", "@type": ["LegalService", "Attorney"], "@id": SITE + "/#firma", "name": NAME, "url": SITE + "/",
       "telephone": "+90 551 244 34 35", "email": MAIL, "image": SITE + "/assets/og.png", "logo": SITE + "/assets/favicon.svg",
       "address": {"@type": "PostalAddress", "streetAddress": "Cevizli Mah. Nursanlar Plaza-3 No: 52", "addressLocality": "Kartal", "addressRegion": "İstanbul", "addressCountry": "TR"},
       "openingHours": "Mo-Fr 09:00-18:00", "areaServed": [{"@type": "AdministrativeArea", "name": d["name"] + ", İstanbul"} for d in DISTRICTS],
       "knowsAbout": [a[1] for a in AREAS]}
TEL_SVG = '<svg aria-hidden="true" fill="none" height="18" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.6" viewBox="0 0 24 24" width="18"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'
WA_SVG = '<svg aria-hidden="true" fill="#fff" height="32" viewBox="0 0 24 24" width="32"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>'
COURT = '<svg aria-label="Sütunlu adliye binası çizimi" fill="none" role="img" stroke="#b38b4a" stroke-linecap="round" stroke-linejoin="round" stroke-width="3" viewBox="0 0 360 320"><path d="M40 110 180 40 320 110Z"/><circle cx="180" cy="86" r="12"/><rect height="16" width="260" x="50" y="118"/><g><rect height="110" width="24" x="63" y="142"/><rect height="110" width="24" x="116" y="142"/><rect height="110" width="24" x="168" y="142"/><rect height="110" width="24" x="220" y="142"/><rect height="110" width="24" x="273" y="142"/></g><path d="M75 150v94M128 150v94M180 150v94M232 150v94M285 150v94" opacity=".55" stroke-width="1.5"/><rect height="10" width="260" x="50" y="252"/><rect height="10" width="288" x="36" y="262"/><rect height="10" width="316" x="22" y="272"/></svg>'
ico = lambda i, cls="ill", label="": f'<svg aria-label="{esc(label)}" class="{cls}" role="img" viewBox="0 0 160 110"><use href="/assets/sprite.svg#{i}"/></svg>'
emb = lambda w, h: f'<svg aria-hidden="true" class="emb" height="{h}" viewBox="0 0 1244 1108" width="{w}"><use href="/assets/sprite.svg#emblem"/></svg>'
NAV = [("anasayfa", "Anasayfa", "/"), ("hakkimizda", "Hakkımızda", "/hakkimizda/"), ("calisma", "Çalışma alanları", "/calisma-alanlari/"), ("hesaplama", "Hesaplamalar", "/hesaplamalar/"), ("baglantilar", "Bağlantılar", None), ("blog", "Blog", "/blog/"), ("iletisim", "İletişim", "/iletisim/")]
CALCS = [("kidem-tazminati", "Kıdem tazminatı", "i-is", "İşe giriş ve çıkış tarihinizle kıdem tazminatınızı hesaplayın."),
         ("trafik-kazasi-tazminati", "Trafik kazası tazminatı", "i-sigorta", "Yaralanma ve ölümlü kazalarda bilgilerinizi avukatlarımıza iletin."),
         ("arac-deger-kaybi-ve-hasar-tazminati", "Araç değer kaybı ve hasar tazminatı", "i-sozlesme", "Aracınızın hasar ve değer kaybı dosyası için ön değerlendirme isteyin.")]
LINK_GROUPS = [
 ("Yargı ve Adalet Kurumları", [("T.C. Adalet Bakanlığı", "https://www.adalet.gov.tr"), ("UYAP Vatandaş Portalı", "https://vatandas.uyap.gov.tr"), ("Anayasa Mahkemesi", "https://www.anayasa.gov.tr"), ("Yargıtay Başkanlığı", "https://www.yargitay.gov.tr"), ("Danıştay Başkanlığı", "https://www.danistay.gov.tr"), ("Uyuşmazlık Mahkemesi", "https://www.uyusmazlik.gov.tr")]),
 ("Meslek Örgütleri", [("Türkiye Barolar Birliği (TBB)", "https://www.barobirlik.org.tr"), ("İstanbul Barosu", "https://www.istanbulbarosu.org.tr")]),
 ("Mevzuat ve Resmî Yayınlar", [("Mevzuat Bilgi Sistemi", "https://www.mevzuat.gov.tr"), ("T.C. Resmî Gazete", "https://www.resmigazete.gov.tr"), ("e-Devlet Kapısı", "https://www.turkiye.gov.tr")]),
 ("Alternatif Çözüm ve Tahkim", [("Sigorta Tahkim Komisyonu", "https://www.sigortatahkim.org"), ("Tüketici Hakem Heyeti Başvurusu", "https://www.turkiye.gov.tr"), ("Arabuluculuk Daire Başkanlığı", "https://adb.adalet.gov.tr"), ("Kişisel Verileri Koruma Kurumu (KVKK)", "https://www.kvkk.gov.tr"), ("Kamu Denetçiliği Kurumu (Ombudsmanlık)", "https://www.ombudsman.gov.tr")]),
]
SUB = {"calisma": [(n, f"/calisma-alanlari/{x[0]}/") for x in AREAS for n in [x[1]]], "hesaplama": [(n, f"/hesaplamalar/{sl}/") for sl, n, _, _ in CALCS], "baglantilar": []}
NOTE = '<p class="note" style="margin-top:1.5rem">Bu yazı genel bilgilendirme amaçlıdır; hukuki görüş niteliği taşımaz.</p>'
CTA = f'<div class="cta"><p><b>Hukuki destek için bizi arayın:</b> <a class="more" href="tel:{TEL_INTL}">{TEL}</a></p><a class="btn fill" href="/iletisim/">Randevu talep edin</a></div>'

import hashlib
CSSV = hashlib.md5((ROOT / "assets" / "style.css").read_bytes()).hexdigest()[:8]  # önbellek aşımı
NAV_JS = r'''<script>(function(){var h=document.querySelector('header.top'),b=h.querySelector('.nb');function t(el,o){el.setAttribute('aria-expanded',o)}
b.addEventListener('click',function(){var o=!h.classList.contains('open');h.classList.toggle('open',o);t(b,o);b.setAttribute('aria-label',o?'Menüyü kapat':'Menüyü aç')});
h.querySelectorAll('.st,.dl').forEach(function(x){x.addEventListener('click',function(){var d=x.parentNode,o=!d.classList.contains('open');d.classList.toggle('open',o);t(x,o)})});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&h.classList.contains('open')){h.classList.remove('open');t(b,false);b.focus()}})})();</script>'''
def page(path, title, desc, body, active="", trail=None, schema=None, script="", noindex=False):
    if len(title) > 65 and title.endswith(" | " + NAME): title = title[:-len(NAME)] + "Babayiğit Hukuk"  # arama sonucunda kesilmesin
    if not noindex: urls.append(path)
    def _a(k, n, u): return f'<a href="{u}"{" aria-current=page" if k == active else ""}>{n}</a>'
    sublink = lambda sn, su: f'<a href="{su}"' + (' target="_blank" rel="noopener"' if su.startswith("http") else "") + f'>{sn}</a>'
    head = lambda k, n, u: f'<button type="button" class="dl" aria-haspopup="true" aria-expanded="false">{n}</button>' if u is None else _a(k, n, u) + f'<button type="button" class="st" aria-expanded="false" aria-label="{n} alt menüsü"></button>'
    subs = lambda k: "".join(f'<div class="sg"><b>{g}</b>' + "".join(sublink(sn, su) for sn, su in it) + '</div>' for g, it in LINK_GROUPS) if k == "baglantilar" else "".join(sublink(sn, su) for sn, su in SUB[k])
    nav = "".join(f'<div class="dd">{head(k, n, u)}<div class="sub{" wide" if k == "baglantilar" else ""}">' + subs(k) + '</div></div>' if k in SUB else _a(k, n, u) for k, n, u in NAV)
    sch = [ORG] if path == "/" else [{"@context": "https://schema.org", "@type": "LegalService", "@id": SITE + "/#firma", "name": NAME}]
    if trail: sch.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(trail)]})
    sch += schema or []
    fa = "".join(f'<a href="/calisma-alanlari/{a[0]}/">{a[1]}</a>' for a in AREAS)
    robots = "noindex" if noindex else "index,follow,max-image-preview:large"
    html = f'''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}{path}"><meta name="robots" content="{robots}"><meta name="theme-color" content="#111b2e">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<meta property="og:locale" content="tr_TR"><meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}/assets/og.png"><meta name="twitter:card" content="summary_large_image">
<link href="https://fonts.googleapis.com" rel="preconnect"><link crossorigin href="https://fonts.gstatic.com" rel="preconnect">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&amp;family=Marcellus&amp;family=Source+Sans+3:wght@400;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={CSSV}">{"".join(ld(s) for s in sch)}</head><body>
<a class="skip" href="#icerik">İçeriğe geç</a>
<header class="top"><div class="wrap"><a aria-label="{NAME}, anasayfa" class="brand" href="/">{emb(65, 58)}<span class="bt"><b>BABAYİĞİT</b><small>HUKUK VE DANIŞMANLIK</small></span></a><button type="button" class="nb" aria-expanded="false" aria-controls="nav" aria-label="Menüyü aç"><span></span></button><nav id="nav" aria-label="Ana menü">{nav}</nav></div></header>
<main id="icerik">{body}</main>
<footer><div class="wrap"><div class="f-top"><div class="f-brand"><a aria-label="{NAME}, anasayfa" class="brand lg" href="/">{emb(108, 96)}<span class="bt"><b>BABAYİĞİT</b><small>HUKUK VE DANIŞMANLIK</small></span></a>
<p>Sigorta, ceza, aile, iş ve gayrimenkul hukukunda dava takibi ve hukuki danışmanlık.</p><p style="margin-top:.8rem">Cevizli Mah. Nursanlar Plaza-3<br>No: 52, Kartal / İstanbul</p></div>
<div class="f-cols"><div class="f-col"><h4>Çalışma alanları</h4>{fa}</div><div class="f-col"><h4>Kurumsal</h4><a href="/hesaplamalar/">Hesaplamalar</a><a href="/kvkk/">KVKK</a><a href="/sss/">SSS</a><a href="/gizlilik/">Gizlilik</a><a href="/cerezler/">Çerezler</a></div><div class="f-col"><h4>Sosyal</h4><a href="https://www.instagram.com/babayigithukuk/" rel="noopener" target="_blank">Instagram</a><a href="https://x.com/babayigithukuk" rel="noopener" target="_blank">Twitter</a><a href="https://www.linkedin.com/company/babayigithukuk/" rel="noopener" target="_blank">LinkedIn</a><a href="https://wa.me/{WA}" rel="noopener" target="_blank">WhatsApp</a></div></div></div>
<div class="f-bottom"><span>© 2026 {NAME} - Tüm hakları saklıdır.</span><div class="f-tel"><span>İletişim</span><a href="mailto:{MAIL}">{MAIL}</a></div></div></div></footer>
<div class="fab"><a aria-label="WhatsApp ile yazın" class="fab-wa" href="https://wa.me/{WA}" rel="noopener" target="_blank" title="WhatsApp">{WA_SVG}</a><a aria-label="Hemen arayın" class="fab-tel" href="tel:{TEL_INTL}" title="Ara">{TEL_SVG.replace('width="18"','width="26"').replace('height="18"','height="26"')}</a></div>{script}
{NAV_JS}
</body></html>'''
    html = re.sub(r'(href|src)="/(?!/)', rf'\1="{BASE}/', html) if BASE else html
    out = ROOT / "404.html" if path == "/404.html" else ROOT / path.lstrip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True); out.write_text(html, encoding="utf-8")

def phead(h1, p, back=None):
    b = f'<a class="back" href="{back[1]}">← {back[0]}</a>' if back else ""
    return f'<div class="page-head"><div class="wrap">{b}<h1>{esc(h1)}</h1><p>{esc(p)}</p></div></div>'
has = lambda d: (ROOT / "assets" / "blog" / (d["slug"].removesuffix("-avukat") + ".jpg")).exists()
def img(d, w=1920, h=1080):
    alt = d["name"] + " Avukatlık: Hukuki Danışmanlık ve Dava Takibi"
    if has(d): return f'<img alt="{alt}" class="cimg" decoding="async" height="{h}" loading="lazy" src="/assets/blog/{d["slug"].removesuffix("-avukat")}.jpg" width="{w}">'
    return ico(d["icon"], "cimg", alt)
def chips(skip=None): return '<ul class="chips">' + "".join(f'<li><a href="/blog/{d["slug"]}/">{d["name"]} Avukat</a></li>' for d in DISTRICTS if d["slug"] != skip) + "</ul>"

PORTRAIT = '<img alt="Av. Fatma Babayiğit" height="800" loading="lazy" src="/assets/team/fatma-babayigit.jpg" width="600">' if (ROOT / "assets" / "team" / "fatma-babayigit.jpg").exists() else '<div aria-hidden="true" class="mono">FB</div>'
ABS_FIG = '<figure class="absf"><div class="portrait">' + PORTRAIT + '</div><figcaption><b>Av. Fatma Babayiğit</b><span>Kurucu Avukat</span></figcaption></figure>'
aimg = lambda s, n, lz="lazy": f'<img class="cimg" src="/assets/areas/{s}.jpg" width="1600" height="800" alt="{esc(n)}" loading="{lz}">'
def area_cards(): return '<div class="cards c3">' + "".join(f'<a class="card" href="/calisma-alanlari/{s}/">{aimg(s, n)}<div class="cb"><h3>{n}</h3><p>{esc(k)}</p><span class="go">Detaylar →</span></div></a>' for s, n, i, k, *_ in AREAS) + "</div>"

def marquee():
    def card(d, dup):
        n = d["name"]; slug = d["slug"]
        im = f'<img alt="" height="315" loading="lazy" src="/assets/blog/thumb/{slug.removesuffix("-avukat")}.jpg" width="560">' if has(d) else ico(d["icon"], "cimg", "")
        extra = ' tabindex="-1" aria-hidden="true"' if dup else ""
        return f'<a class="mcard" href="/blog/{slug}/"{extra}>{im}<span class="mt"><b>{n} Avukat</b><small>Hukuki danışmanlık ve dava takibi</small></span></a>'
    one = lambda dup: "".join(card(d, dup) for d in DISTRICTS)
    return f'<div class="marq" role="region" aria-label="Blog yazıları"><div class="mtrack">{one(False)}{one(True)}</div></div>'

# Anasayfa
page("/", "Kartal ve Pendik Avukat | " + NAME, "Babayiğit Hukuk ve Danışmanlık: Pendik ve Kartal’da sigorta, ceza, aile, iş ve gayrimenkul hukuku alanlarında hukuki danışmanlık ve dava takibi.",
 f'''<div class="hero"><div class="wrap"><div class="txt"><h1>Hakkınızı bilen, sizi dinleyen bir hukuk ofisi.</h1>
<p>Babayiğit Hukuk ve Danışmanlık; dava takibinden sözleşme danışmanlığına kadar her aşamada açık, ölçülü ve sonuç odaklı hukuki destek sunar.</p>
<div class="btns"><a class="btn fill" href="/iletisim/">Randevu talep edin</a><a class="btn line" href="/calisma-alanlari/">Çalışma alanlarımız</a></div></div></div></div>
<section class="light"><div class="wrap"><h2>Çalışma alanlarımız</h2><p class="lead">Bireylere ve işletmelere, uyuşmazlık çıkmadan önce ve çıktıktan sonra yanlarında olacak bir hukuki ortak.</p>
{area_cards()}
<p style="margin-top:2rem"><a class="more" href="/calisma-alanlari/">Tüm çalışma alanlarını gör →</a></p></div></section>
<section class="alt light"><div class="wrap"><div class="abs"><div><h2>Hakkımızda</h2><p>Babayiğit Hukuk ve Danışmanlık, Kartal’da sigorta, ceza, aile, iş, gayrimenkul ve ticaret hukuku alanlarında hukuki danışmanlık ve dava takibi hizmeti verir.</p><p>Her dosyayı ayrı bir hikâye olarak ele alır, süreci baştan sona şeffaf biçimde paylaşırız. Müvekkilimiz neyin, ne zaman ve neden yapıldığını her aşamada bilir.</p><p style="margin-top:1.6rem"><a class="more" href="/hakkimizda/">Hakkımızda daha fazlası →</a></p></div>{ABS_FIG}</div></div></section>
<section class="light"><div class="wrap"><h2>Blog</h2><p class="lead">İstanbul Anadolu Yakası’nın ilçelerinde hukuki süreçler hakkında kısa rehberler.</p></div>{marquee()}<div class="wrap"><p style="margin-top:1.8rem"><a class="more" href="/blog/">Tüm yazıları gör →</a></p></div></section>
<section class="cta-band"><div class="wrap"><h2>Hukuki sorununuzu<br><span>konuşalım.</span></h2>
<p>Durumunuzu WhatsApp’tan kısaca anlatın. Ön görüşmede ilk adımı birlikte belirleyelim.</p>
<a class="pill" href="https://wa.me/{WA}" rel="noopener" target="_blank">{WA_SVG.replace('fill="#fff"','fill="currentColor"').replace('width="32"','width="22"').replace('height="32"','height="22"')}<span>WhatsApp’tan ön görüşmeye başla</span><span aria-hidden="true">→</span></a>
<p class="alt-c">Ya da arayın: <a href="tel:{TEL_INTL}">{TEL}</a> · {HOURS}</p></div></section>''', active="anasayfa")

# Hakkımızda
page("/hakkimizda/", "Hakkımızda | " + NAME, "Babayiğit Hukuk ve Danışmanlık; açık iletişim, titiz hazırlık ve gizlilik ilkeleriyle Kartal’da hukuki danışmanlık ve dava takibi sunar. Çalışma sürecimizi öğrenin.",
 f'''<section class="alt light"><div class="wrap about"><div><h1 class="h2">Hakkımızda</h1>
<p>Babayiğit Hukuk ve Danışmanlık Bürosu, 202X yılından beri Kartal’da Sigorta Hukuku, Ceza Hukuku, Aile Hukuku, İş Hukuku, Gayrimenkul ve Miras Hukuku ile Ticaret ve Sözleşmeler Hukuku alanlarında hukuki danışmanlık ve dava takibi hizmeti vermektedir.</p>
<p>Büromuz Cevizli Mahallesi’nde, Kartal Adliyesi’ne ve Anadolu Yakası’nın tüm ilçelerine yakın bir konumda hizmet verir. Bireylerin ve işletmelerin hukuki sorunlarında, uyuşmazlık çıkmadan önce danışmanlık, uyuşmazlık çıktıktan sonra ise dava ve takip süreçlerinde yanlarında yer alırız.</p>
<p>Çalışmalarımızı en sık başvurulan alanlarda yoğunlaştırıyoruz: trafik ve kasko sigortası kaynaklı tazminat uyuşmazlıkları, soruşturma ve kovuşturma süreçlerinde ceza savunması, boşanma ve velayet davaları, işçi ve işveren uyuşmazlıkları, tapu, kira ve miras işleri ile şirket ve sözleşme hukuku.</p>
<p>Her dosyayı ayrı bir hikâye olarak ele alır, süreci baştan sona şeffaf biçimde paylaşırız. Müvekkilimiz neyin, ne zaman ve neden yapıldığını her aşamada bilir. İlk görüşmede durumu dinler, olası hukuki yolları ve riskleri açıkça anlatır, ücret çerçevesini yazılı olarak netleştiririz.</p>
<p>Hukuki sorunlar çoğu zaman kişinin hayatının en zor dönemlerinde ortaya çıkar. Bu yüzden anlaşılır bir dille konuşmayı, verdiğimiz sözü tutmayı ve müvekkilimizin bilgilerini avukatlık sırrı kapsamında korumayı çalışma ilkemiz olarak görürüz.</p></div>

<section class="light"><div class="wrap"><div class="member"><div class="portrait">{PORTRAIT}</div><div class="mi"><h3>Av. Fatma Babayiğit</h3><p class="role">Kurucu Avukat</p><p>Babayiğit Hukuk ve Danışmanlık’ın kurucusu olarak dosyaları baştan sona takip eder ve müvekkillerini sürecin her aşamasında bilgilendirir.</p></div></div></div></section>
<section class="alt light"><div class="wrap"><h2>Süreç nasıl işler?</h2><p class="lead">İlk görüşmeden dosyanın sonuçlanmasına kadar izleyeceğimiz yol.</p>
<ol class="steps"><li><h3>Ön görüşme</h3><p>Durumunuzu dinler, olası hukuki yolları ve beklentileri birlikte değerlendiririz.</p></li><li><h3>Strateji ve vekâlet</h3><p>Yol haritasını, süreyi ve ücret çerçevesini yazılı olarak netleştiririz.</p></li><li><h3>Takip ve bilgilendirme</h3><p>Dosyanın her gelişmesini sizinle düzenli olarak paylaşırız.</p></li></ol></div></section>''',
 active="hakkimizda", trail=[("Anasayfa", "/"), ("Hakkımızda", "/hakkimizda/")])

# Çalışma alanları
page("/calisma-alanlari/", "Çalışma Alanları: Sigorta, Ceza, Aile, İş | " + NAME, "Ceza hukuku, aile hukuku, iş hukuku, gayrimenkul ve miras hukuku, ticaret ve sözleşmeler ile sigorta hukuku alanlarında Kartal’da hukuki danışmanlık ve dava takibi.",
 phead("Çalışma alanları", "Bireylere ve işletmelere, uyuşmazlık çıkmadan önce ve çıktıktan sonra yanlarında olacak bir hukuki ortak.") +
 '<section class="light"><div class="wrap">' + area_cards() + '</div></section>',
 active="calisma", trail=[("Anasayfa", "/"), ("Çalışma alanları", "/calisma-alanlari/")])
for s, n, i, k, t, desc, blocks in AREAS:
    p = f"/calisma-alanlari/{s}/"
    page(p, f"{t} | Babayiğit Hukuk", desc, phead(t, desc, ("Çalışma alanları", "/calisma-alanlari/")) +
     '<section><div class="wrap art">' + aimg(s, t, "eager") + "".join(f"<h2>{esc(h)}</h2><p>{esc(b)}</p>" for h, b in blocks) + CTA + NOTE +
     '<div class="related"><h2>İlçenize özel bilgiler</h2>' + chips() + '</div></div></section>', active="calisma",
     trail=[("Anasayfa", "/"), ("Çalışma alanları", "/calisma-alanlari/"), (t, p)])

# Blog
page("/blog/", "Blog: Anadolu Yakası Avukat Rehberi | " + NAME, "Pendik, Kartal ve İstanbul Anadolu Yakası’nın tüm ilçelerinde hukuki süreçler hakkında kısa ve anlaşılır rehberler.",
 phead("Blog", "Pendik ve İstanbul Anadolu Yakası’nın ilçelerinde hukuki süreçler hakkında kısa ve anlaşılır rehberler.") +
 '<section class="light"><div class="wrap"><div class="cards">' + "".join(f'<a class="card" href="/blog/{d["slug"]}/">{img(d)}<div class="cb"><h3>{d["name"]} Avukatlık: Hukuki Danışmanlık ve Dava Takibi</h3><p>{esc(d["desc"])}</p></div></a>' for d in DISTRICTS) +
 '</div><p class="note" style="margin-top:2rem">Bu yazılar genel bilgilendirme amaçlıdır; hukuki görüş niteliği taşımaz.</p></div></section>',
 active="blog", trail=[("Anasayfa", "/"), ("Blog", "/blog/")])
for d in DISTRICTS:
    p = f"/blog/{d['slug']}/"; n = d["name"]; t = f"{n} Avukatlık: Hukuki Danışmanlık ve Dava Takibi"
    body = (f"<p>{esc(d['intro'])}</p>" if d["intro"] else "") + "".join(f"<h2>{esc(h)}</h2><p>{esc(b)}</p>" for h, b in d["blocks"])
    if d["close"]: body += f"<p>{n} ve çevresindeki müvekkillerimize Kartal’daki büromuzdan hizmet veriyoruz; ilk görüşme için bizi arayabilirsiniz.</p>"
    art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": t, "description": d["desc"], "datePublished": DATE, "dateModified": DATE, "inLanguage": "tr",
           "mainEntityOfPage": SITE + p, "author": {"@id": SITE + "/#firma"}, "publisher": {"@id": SITE + "/#firma"}, "image": SITE + (f"/assets/blog/{d['slug'].removesuffix('-avukat')}.jpg" if has(d) else "/assets/og.png")}
    page(p, f"{n} Avukat | Babayiğit Hukuk ve Danışmanlık", d["desc"], phead(t, d["desc"], ("Tüm yazılar", "/blog/")) +
     f'<section class="light"><div class="wrap art">{img(d).replace("lazy", "eager") if has(d) else ""}{body}{CTA}{NOTE}<div class="related"><h2>Diğer ilçeler</h2>{chips(d["slug"])}</div></div></section>',
     active="blog", trail=[("Anasayfa", "/"), ("Blog", "/blog/"), (t, p)], schema=[art])

# İletişim
FORM_JS = '''<script>
document.getElementById('f').addEventListener('submit',function(e){e.preventDefault();var f=this,t='Merhaba, adım '+f.ad.value.trim()+'. Hukuki konu: '+f.konu.value.trim()+'. Konu: '+f.msg.value.trim();var a=document.createElement('a');a.href='https://wa.me/%s?text='+encodeURIComponent(t);a.target='_blank';a.rel='noopener';document.body.appendChild(a);a.click();a.remove()});
</script>''' % WA
page("/iletisim/", "İletişim | " + NAME, f"Babayiğit Hukuk ve Danışmanlık iletişim: {ADDR}. Telefon {TEL}. Randevu için arayın veya WhatsApp’tan yazın.",
 f'''<section class="alt"><div class="wrap"><div class="chead"><h1 class="h2">İletişim</h1>
<p class="lead">Formu doldurun, mesajınız WhatsApp üzerinden bize iletilsin ve size en kısa sürede dönüş yapalım.</p></div><div class="contact"><div class="info"><dl><div><dt>Telefon</dt><dd><a href="tel:{TEL_INTL}">{TEL}</a></dd></div><div><dt>E-posta</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div>
<div><dt>Çalışma saatleri</dt><dd>{HOURS}</dd></div><div><dt>Adres</dt><dd>Cevizli Mah. Nursanlar Plaza-3<br>No: 52, Kartal / İstanbul</dd></div></dl>
<iframe class="map" width="100%" height="340" title="Babayiğit Hukuk ve Danışmanlık konumu" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3250.7020780946523!2d29.17479621185054!3d40.91258937124438!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x14cac5007ba2e967%3A0xeb783ee8cc6e5874!2sNursanlar%20Plaza%203!5e1!3m2!1str!2str!4v1797895257526!5m2!1str!2str"></iframe></div>
<form class="wa" id="f"><label>Adınız soyadınız<input autocomplete="name" name="ad" required></label>
<label>Hukuki konu<input name="konu" placeholder="Örneğin: kira, boşanma, iş kazası" required></label>
<label class="grow">Konunuz<textarea name="msg" required></textarea></label>
<label class="chk"><input name="onay" required type="checkbox"><span>Yazdığım bilgilerin WhatsApp üzerinden iletilmesini ve işlenmesini kabul ediyorum.</span></label>
<button class="btn fill" type="submit">WhatsApp’ta devam et <span aria-hidden="true">→</span></button></form></div></div></section>''',
 active="iletisim", trail=[("Anasayfa", "/"), ("İletişim", "/iletisim/")], script=FORM_JS,
 schema=[{"@context": "https://schema.org", "@type": "ContactPage", "url": SITE + "/iletisim/", "mainEntity": {"@id": SITE + "/#firma"}}])

# Hesaplamalar
KIDEM_JS = r"""<script>
(function(){
var f=document.getElementById('kidem'),r=document.getElementById('kres');
function dim(y,m){return new Date(Date.UTC(y,m+1,0)).getUTCDate()}
function span(a,b){var y=b.getUTCFullYear()-a.getUTCFullYear(),m=b.getUTCMonth()-a.getUTCMonth(),d=b.getUTCDate()-a.getUTCDate();
 if(d<0){m--;d+=dim(b.getUTCFullYear(),b.getUTCMonth()-1)}if(m<0){y--;m+=12}return[y,m,d]}
var tl=function(n){return n.toLocaleString('tr-TR',{minimumFractionDigits:2,maximumFractionDigits:2})+' TL'};
if(f)f.addEventListener('submit',function(e){e.preventDefault();
 var a=new Date(f.giris.value),b=new Date(f.cikis.value),brut=parseFloat(f.brut.value),tavan=parseFloat(f.tavan.value);
 if(!(b>a)){r.hidden=false;r.innerHTML='<p>Çıkış tarihi, giriş tarihinden sonra olmalıdır.</p>';return}
 var s=span(a,b),yil=s[0]+s[1]/12+s[2]/365,esas=brut,not='';
 if(tavan>0&&brut>tavan){esas=tavan;not='Ücretiniz tavanı aştığı için tavan tutarı esas alındı.'}else if(!(tavan>0)){not='Tavan girilmediği için tavan uygulanmadı; gerçek tutar daha düşük olabilir.'}
 var brt=esas*yil,dv=brt*0.00759,net=brt-dv;
 if(s[0]<1)not+=' Bir yıldan az çalışma süresinde kıdem tazminatı doğmaz.';
 r.hidden=false;r.innerHTML='<dl><div><dt>Çalışma süresi</dt><dd>'+s[0]+' yıl '+s[1]+' ay '+s[2]+' gün</dd></div><div><dt>Esas alınan aylık brüt ücret</dt><dd>'+tl(esas)+'</dd></div><div><dt>Brüt kıdem tazminatı</dt><dd>'+tl(brt)+'</dd></div><div><dt>Damga vergisi (binde 7,59)</dt><dd>-'+tl(dv)+'</dd></div><div class="tot"><dt>Net kıdem tazminatı</dt><dd>'+tl(net)+'</dd></div></dl><p>'+not+' Bu hesaplama bilgilendirme amaçlıdır, hukuki görüş niteliği taşımaz.</p>'});
document.querySelectorAll('form.wf[data-t]').forEach(function(g){g.addEventListener('submit',function(e){e.preventDefault();
 var t='Merhaba, '+g.dataset.t+' hakkında bilgi vermek istiyorum.\n';
 g.querySelectorAll('input:not([type=checkbox]),textarea').forEach(function(i){if(i.value.trim())t+=i.name+': '+i.value.trim()+'\n'});
 window.open('https://wa.me/__WA__?text='+encodeURIComponent(t),'_blank','noopener')})});
})();
</script>""".replace('__WA__', WA)
CHK = '<label class="chk"><input name="onay" required type="checkbox"><span>Yazdığım bilgilerin WhatsApp üzerinden iletilmesini ve işlenmesini kabul ediyorum.</span></label>'
BTN = '<button class="btn fill" type="submit">WhatsApp’ta devam et <span aria-hidden="true">→</span></button>'
TOOLS = {
"kidem-tazminati": ('<div class="tool"><p class="lead">1475 sayılı İş Kanunu m.14’e göre, her tam çalışma yılı için 30 günlük ücret esas alınarak hesaplanır; artan süre orantılı eklenir.</p>'
 '<form class="wa wf" id="kidem"><div class="g2"><label>İşe giriş tarihi<input type="date" name="giris" required></label><label>İşten çıkış tarihi<input type="date" name="cikis" required></label></div>'
 '<div class="g2"><label>Aylık brüt ücret (TL)<input type="number" name="brut" min="0" step="0.01" required><span class="hint">Yol, yemek, prim gibi düzenli yan haklar dahil (giydirilmiş brüt).</span></label>'
 '<label>Kıdem tazminatı tavanı (TL)<input type="number" name="tavan" min="0" step="0.01"><span class="hint">Çıkış tarihinin ait olduğu dönemin resmî tavanı. Boş bırakırsanız tavan uygulanmaz.</span></label></div>'
 '<button class="btn fill" type="submit">Hesapla</button></form><div class="res" id="kres" hidden></div>'
 '<p class="note" style="margin-top:1rem">Kıdem tazminatı; işyerinde en az bir yıl çalışmış olmak ve fesih sebebinin kanunda sayılan hâllerden biri olması şartına bağlıdır. İhbar tazminatı, fazla mesai ve yıllık izin ücreti bu hesaba dahil değildir.</p></div>'),
"arac-deger-kaybi-ve-hasar-tazminati": ('<div class="tool"><p class="lead">Değer kaybı ve hasar bedeli; aracın rayiç değeri, kilometresi, hasarın büyüklüğü ve kusur oranına göre bilirkişi tarafından belirlenir. Bilgilerinizi gönderin, dosyanızı ücretsiz ön değerlendirmeyle inceleyelim.</p>'
 '<form class="wa wf" data-t="araç değer kaybı ve hasar tazminatı"><div class="g2"><label>Adınız soyadınız<input name="Ad soyad" autocomplete="name" required></label><label>Kaza tarihi<input type="date" name="Kaza tarihi" required></label></div>'
 '<div class="g2"><label>Araç marka / model / yıl<input name="Araç" required></label><label>Kilometre<input name="Kilometre" inputmode="numeric"></label></div>'
 '<div class="g2"><label>Hasar bedeli (TL, biliyorsanız)<input name="Hasar bedeli" inputmode="decimal"></label><label>Karşı tarafın sigorta şirketi<input name="Karşı taraf sigortası"></label></div>'
 '<label>Kaza ve hasar hakkında kısa bilgi<textarea name="Açıklama"></textarea></label>' + CHK + BTN + '</form></div>'),
"trafik-kazasi-tazminati": ('<div class="tool"><p class="lead">Yaralanma ve ölümlü kazalarda tazminat; kusur oranı, maluliyet durumu, gelir ve yaş gibi unsurlara göre aktüerya hesabıyla belirlenir. Bilgilerinizi gönderin, avukatlarımız size dönüş yapsın.</p>'
 '<form class="wa wf" data-t="trafik kazası tazminatı"><div class="g2"><label>Adınız soyadınız<input name="Ad soyad" autocomplete="name" required></label><label>Kaza tarihi<input type="date" name="Kaza tarihi" required></label></div>'
 '<div class="g2"><label>Kazazedenin yaşı<input name="Kazazedenin yaşı" inputmode="numeric"></label><label>Meslek ve aylık gelir<input name="Meslek ve gelir"></label></div>'
 '<div class="g2"><label>Durum<input name="Durum" placeholder="Yaralanma / ölüm / maluliyet raporu"></label><label>Kusur durumu<input name="Kusur durumu" placeholder="Tutanakta kusur oranı varsa"></label></div>'
 '<label>Kaza hakkında kısa bilgi<textarea name="Açıklama"></textarea></label>' + CHK + BTN + '</form>'
 '<p class="note" style="margin-top:1rem">Bu bölümdeki bilgiler genel bilgilendirme amaçlıdır; hukuki görüş niteliği taşımaz.</p></div>'),
}
page("/hesaplamalar/", "Hesaplamalar: Kıdem ve Trafik Kazası Tazminatı | " + NAME,
 "Kıdem tazminatı hesaplama aracı; trafik kazası tazminatı ile araç değer kaybı ve hasar tazminatı için ön değerlendirme formları. Kartal / İstanbul.",
 phead("Hesaplamalar", "Kıdem tazminatınızı hesaplayın; trafik kazası ve araç değer kaybı dosyanızı avukatlarımıza iletin.") +
 '<section class="light"><div class="wrap"><div class="cards c3">' + "".join(f'<a class="card" href="/hesaplamalar/{sl}/">{ico(ic, "cimg", n + " illüstrasyonu")}<div class="cb"><h3>{n}</h3><p>{d}</p><span class="go">Aracı aç →</span></div></a>' for sl, n, ic, d in CALCS) + '</div></div></section>',
 active="hesaplama", trail=[("Anasayfa", "/"), ("Hesaplamalar", "/hesaplamalar/")])
for sl, n, ic, d in CALCS:
    page(f"/hesaplamalar/{sl}/", f"{n} | " + NAME, d, phead(n, d, ("Hesaplamalar", "/hesaplamalar/")) + '<section class="light"><div class="wrap">' + TOOLS[sl] + '</div></section>',
     active="hesaplama", script=KIDEM_JS, trail=[("Anasayfa", "/"), ("Hesaplamalar", "/hesaplamalar/"), (n, f"/hesaplamalar/{sl}/")])

# Kurumsal sayfalar (içerik hazır olana kadar noindex taslak)
for sl, ti in [("kvkk", "KVKK"), ("sss", "Sıkça sorulan sorular"), ("gizlilik", "Gizlilik"), ("cerezler", "Çerezler")]:
    page(f"/{sl}/", f"{ti} | " + NAME, ti, phead(ti, "Bu sayfanın içeriği hazırlanmaktadır.") + '<section><div class="wrap art"><p>Bu sayfa yakında yayınlanacaktır. Sorularınız için <a class="more" href="/iletisim/">bize ulaşın</a>.</p></div></section>', noindex=True)

page("/404.html", "Sayfa bulunamadı | " + NAME, "Aradığınız sayfa bulunamadı.",
 '<section><div class="wrap art"><h1>Sayfa bulunamadı</h1><p>Aradığınız sayfa taşınmış veya silinmiş olabilir.</p><div class="btns"><a class="btn fill" href="/">Anasayfa</a><a class="btn fill" href="/calisma-alanlari/">Çalışma alanları</a></div></div></section>', noindex=True)

pr = lambda u: "1.0" if u == "/" else ("0.8" if u.count("/") <= 2 else "0.7")
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{DATE}</lastmod><priority>{pr(u)}</priority></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
(ROOT / "CNAME").write_text("babayigithukuk.com.tr\n") if not BASE else None; (ROOT / ".nojekyll").write_text("")
(ROOT / "assets" / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="6" fill="#111b2e"/><text x="20" y="29" text-anchor="middle" font-family="Georgia,serif" font-size="24" font-weight="700" fill="#b38b4a">B</text></svg>')
print(len(urls), "indexed pages")

# -*- coding: utf-8 -*-
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from data import *
from articles import ARTICLES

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
NAV = [("anasayfa", "Anasayfa", "/"), ("hakkimizda", "Hakkımızda", "/hakkimizda/"), ("calisma", "Hizmetlerimiz", "/calisma-alanlari/"), ("hesaplama", "Hesaplamalar", "/hesaplamalar/"), ("baglantilar", "Bağlantılar", "/baglantilar/"), ("blog", "Blog", "/blog/"), ("iletisim", "İletişim", "/iletisim/")]
CALCS = [("kidem-tazminati", "Kıdem tazminatı", "i-is", "İşe giriş ve çıkış tarihinizle kıdem tazminatınızı hesaplayın."),
         ("trafik-kazasi-tazminati", "Trafik kazası tazminatı", "i-sigorta", "Yaralanma ve ölümlü kazalarda bilgilerinizi avukatlarımıza iletin."),
         ("arac-deger-kaybi-ve-hasar-tazminati", "Araç değer kaybı ve hasar tazminatı", "i-sozlesme", "Aracınızın hasar ve değer kaybı dosyası için ön değerlendirme isteyin.")]
LINK_GROUPS = [
 ("Yargı ve Adalet Kurumları", [("T.C. Adalet Bakanlığı", "https://www.adalet.gov.tr"), ("UYAP Vatandaş Portalı", "https://vatandas.uyap.gov.tr"), ("Anayasa Mahkemesi", "https://www.anayasa.gov.tr"), ("Yargıtay Başkanlığı", "https://www.yargitay.gov.tr"), ("Danıştay Başkanlığı", "https://www.danistay.gov.tr"), ("Uyuşmazlık Mahkemesi", "https://www.uyusmazlik.gov.tr")]),
 ("Meslek Örgütleri", [("Türkiye Barolar Birliği (TBB)", "https://www.barobirlik.org.tr"), ("İstanbul Barosu", "https://www.istanbulbarosu.org.tr")]),
 ("Mevzuat ve Resmî Yayınlar", [("Mevzuat Bilgi Sistemi", "https://www.mevzuat.gov.tr"), ("T.C. Resmî Gazete", "https://www.resmigazete.gov.tr"), ("e-Devlet Kapısı", "https://www.turkiye.gov.tr")]),
 ("Alternatif Çözüm ve Tahkim", [("Sigorta Tahkim Komisyonu", "https://www.sigortatahkim.org"), ("Tüketici Hakem Heyeti Başvurusu", "https://ticaret.gov.tr/tuketici/tuketici-hakem-heyetleri"), ("Arabuluculuk Daire Başkanlığı", "https://adb.adalet.gov.tr"), ("Kişisel Verileri Koruma Kurumu (KVKK)", "https://www.kvkk.gov.tr"), ("Kamu Denetçiliği Kurumu (Ombudsmanlık)", "https://www.ombudsman.gov.tr")]),
]
SUB = {"calisma": [(n, f"/calisma-alanlari/{x[0]}/") for x in AREAS for n in [x[1]]], "hesaplama": [(n, f"/hesaplamalar/{sl}/") for sl, n, _, _ in CALCS], "baglantilar": []}
SUBG = {"calisma": [("Hizmetlerimiz", SUB["calisma"][:3]), ("", SUB["calisma"][3:])], "hesaplama": [("Hesaplama araçları", SUB["hesaplama"][:1]), ("", SUB["hesaplama"][1:2]), ("", SUB["hesaplama"][2:])], "baglantilar": LINK_GROUPS}
NOTE = '<p class="note" style="margin-top:1.5rem">Bu yazı genel bilgilendirme amaçlıdır; hukuki görüş niteliği taşımaz.</p>'
CTA = f'<div class="cta"><p><b>Hukuki destek için bizi arayın:</b> <a class="more" href="tel:{TEL_INTL}">{TEL}</a></p><a class="btn fill" href="/iletisim/">Randevu talep edin</a></div>'

import hashlib
CSSV = hashlib.md5((ROOT / "assets" / "style.css").read_bytes()).hexdigest()[:8]  # önbellek aşımı
NAV_JS = r'''<script>(function(){var h=document.querySelector('header.top'),b=h.querySelector('.nb');function t(el,o){el.setAttribute('aria-expanded',o)}
b.addEventListener('click',function(){var o=!h.classList.contains('open');h.classList.toggle('open',o);t(b,o);b.setAttribute('aria-label',o?'Menüyü kapat':'Menüyü aç')});
h.querySelectorAll('.st,.dl').forEach(function(x){x.addEventListener('click',function(){var d=x.parentNode,o=!d.classList.contains('open');d.classList.toggle('open',o);t(x,o)})});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&h.classList.contains('open')){h.classList.remove('open');t(b,false);b.focus()}})})();</script>'''
fcta = '<div class="f-cta"><div><span class="eyebrow">İLETİŞİM</span><h2>Hemen görüşmeye başlayalım.</h2><p>Görüşme talebinizi iletin veya ofisimizi arayın.</p></div><a class="btn fill" href="/iletisim/">Randevu talep edin <span aria-hidden="true">→</span></a></div>'

_ic = lambda p: f'<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20">{p}</svg>'
_so = lambda u, n, p: f'<a aria-label="{n}" class="so" href="{u}" rel="noopener" target="_blank" title="{n}">{_ic(p)}</a>'
SOC = (
 _so("https://x.com/babayigithukuk", "X (Twitter)", '<path fill="currentColor" d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>')
 + _so("https://www.linkedin.com/company/babayigithukuk/", "LinkedIn", '<path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 11-.02 5 2.5 2.5 0 01.02-5zM3 9.75h4V21H3zM9.75 9.75h3.8v1.6h.06c.53-1 1.82-2.05 3.75-2.05 4 0 4.74 2.64 4.74 6.07V21h-4v-5.07c0-1.2-.02-2.76-1.68-2.76-1.68 0-1.94 1.31-1.94 2.67V21h-4z"/>')
 + _so("https://www.instagram.com/babayigithukuk/", "Instagram", '<g fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/></g><circle cx="17.2" cy="6.8" r="1.1" fill="currentColor"/>')
 + _so(f"https://wa.me/{WA}", "WhatsApp", '<path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M12 3.5a8.5 8.5 0 00-7.3 12.8L3.5 20.5l4.3-1.1A8.5 8.5 0 1012 3.5z"/><path fill="currentColor" d="M9.2 8.4c.2-.4.4-.4.6-.4h.4c.1 0 .3 0 .4.3l.6 1.4c.1.2 0 .3 0 .4l-.3.4c-.1.1-.2.3-.1.4.4.7 1 1.3 1.8 1.7.2.1.3.1.4-.1l.5-.6c.1-.2.3-.2.5-.1l1.3.6c.2.1.3.2.3.3 0 .3-.1.8-.5 1.1-.4.3-.9.5-1.5.4-1.2-.2-2.3-.8-3.2-1.7-.9-.9-1.5-1.9-1.7-3-.1-.6.1-1.1.5-1.5z"/>')
)

def page(path, title, desc, body, active="", trail=None, schema=None, script="", noindex=False):
    if len(title) > 65 and title.endswith(" | " + NAME): title = title[:-len(NAME)] + "Babayiğit Hukuk"  # arama sonucunda kesilmesin
    if not noindex: urls.append(path)
    def _a(k, n, u): return f'<a href="{u}"{" aria-current=page" if k == active else ""}>{n}</a>'
    sublink = lambda sn, su: f'<a href="{su}"' + (' target="_blank" rel="noopener"' if su.startswith("http") else "") + f'>{sn}</a>'
    head = lambda k, n, u: f'<button type="button" class="dl" aria-haspopup="true" aria-expanded="false">{n}</button>' if u is None else _a(k, n, u) + f'<button type="button" class="st" aria-expanded="false" aria-label="{n} alt menüsü"></button>'
    subs = lambda k: "".join(f'<div class="sg"><b>{g}</b>' + "".join(sublink(sn, su) for sn, su in it) + '</div>' for g, it in SUBG[k])
    nav = "".join(f'<div class="dd">{head(k, n, u)}<div class="sub mega">' + subs(k) + '</div></div>' if k in SUB else _a(k, n, u) for k, n, u in NAV)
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
<footer><div class="wrap">{"" if path == "/iletisim/" else fcta}<div class="f-top"><div class="f-brand"><a aria-label="{NAME}, anasayfa" class="brand lg" href="/">{emb(108, 96)}<span class="bt"><b>BABAYİĞİT</b><small>HUKUK VE DANIŞMANLIK</small></span></a>
<p>Bireylere ve işletmelere sigorta, ceza, aile, iş ve gayrimenkul<br>hukukunda dava takibi ve hukuki danışmanlık.</p><p class="f-addr"><svg aria-hidden="true" fill="none" height="18" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.7" viewBox="0 0 24 24" width="18"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0114 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg><span>Cevizli Mah. Nursanlar Plaza-3<br>No: 52, Kartal / İstanbul</span></p></div>
<div class="f-cols"><div class="f-col"><h4>Hizmetlerimiz</h4>{fa}</div><div class="f-col"><h4>Kurumsal</h4><a href="/cerezler/">Çerez politikamız</a><a href="/gizlilik/">Gizlilik politikamız</a><a href="/sss/">Sıkça Sorulan Sorular</a><a href="/hesaplamalar/">Hesaplamalar</a><a href="/baglantilar/">Bağlantılar</a><a href="/kvkk/">KVKK</a></div><div class="f-col soc">{SOC}</div></div></div>
<div class="f-bottom"><span><b>© 2026</b> {NAME} - Tüm hakları saklıdır.</span><div class="f-tel"><span>İletişim</span><a href="mailto:{MAIL}">{MAIL}</a></div></div></div></footer>
<div class="fab"><a aria-label="WhatsApp ile yazın" class="fab-wa" href="https://wa.me/{WA}" rel="noopener" target="_blank" title="WhatsApp">{WA_SVG}</a></div>{script}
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

PORTRAIT = '<img alt="Av. Fatma Babayiğit" height="800" loading="lazy" src="/assets/team/fatma-babayigit.jpg" width="600">' if (ROOT / "assets" / "team" / "fatma-babayigit.jpg").exists() else '<svg aria-hidden="true" class="anon" viewBox="0 0 300 400"><circle cx="150" cy="150" r="62"/><path d="M40 400c0-85 49-145 110-145s110 60 110 145z"/></svg>'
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
RV_JS = """<script>(function(){if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion:reduce)').matches)return;var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');o.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});document.querySelectorAll('.rv').forEach(function(x){x.classList.add('wait');o.observe(x)})})()</script>"""
def sidebox(title, links):
    return f'<nav class="svc-other" aria-label="{title}"><h2>{title}</h2>' + "".join(f'<a href="{u}">{n}<span aria-hidden="true">→</span></a>' for n, u in links) + '</nav>'
def head_row(h, lead, url, more):
    return f'<div class="shead rv"><div><h2>{h}</h2><p class="lead">{lead}</p></div><a class="more" href="{url}">{more} →</a></div>'
STEPS = [("Ön görüşme", "Durumunuzu dinler, olası hukuki yolları ve riskleri açıkça anlatırız."), ("Yol haritası", "İzlenecek adımları, süreyi ve ücret çerçevesini yazılı olarak netleştiririz."), ("Takip ve bilgilendirme", "Dosyanızdaki her gelişmeyi düzenli olarak sizinle paylaşırız.")]
steps_row = '<ol class="srow">' + "".join(f'<li class="rv"><h3>{h}</h3><p>{b}</p></li>' for h, b in STEPS) + '</ol>'

page("/", "Kartal ve Pendik Avukat | " + NAME, "Babayiğit Hukuk ve Danışmanlık: Pendik ve Kartal’da sigorta, ceza, aile, iş ve gayrimenkul hukuku alanlarında hukuki danışmanlık ve dava takibi.",
 f'''<div class="hero"><div class="wrap"><div class="txt"><h1>Hakkınızı bilen, sizi dinleyen bir hukuk ofisi.</h1>
<p>Babayiğit Hukuk ve Danışmanlık; dava takibinden sözleşme danışmanlığına kadar her aşamada açık, ölçülü ve sonuç odaklı hukuki destek sunar.</p>
<div class="btns"><a class="btn fill" href="/iletisim/">Randevu talep edin</a></div></div></div></div>
<section class="light"><div class="wrap">{head_row("Hizmetlerimiz", "Bireylere ve işletmelere, uyuşmazlık çıkmadan önce ve çıktıktan sonra yanlarında olacak bir hukuki ortak.", "/calisma-alanlari/", "Tüm hizmetler")}
<div class="rv">{area_cards()}</div></div></section>
<section><div class="wrap"><h2 class="rv">Nasıl çalışıyoruz?</h2>{steps_row}</div></section>
<section class="alt light"><div class="wrap"><div class="abs rv"><div><h2>Hakkımızda</h2><p>Kartal’daki büromuzda sigorta, ceza, aile, iş, gayrimenkul ve ticaret hukuku alanlarında danışmanlık veriyor ve dava takibi yapıyoruz.</p>
<ul class="ticks"><li>Anlaşılır dil, açık bilgilendirme</li><li>Ücret ve süreç baştan yazılı</li><li>Bilgileriniz avukatlık sırrı kapsamında</li></ul>
<a class="more" href="/hakkimizda/">Bizi tanıyın →</a></div>{ABS_FIG}</div></div></section>
<section><div class="wrap">{head_row("Blog ve Makaleler", "Anadolu Yakası’nın ilçelerine özel kısa hukuk rehberleri.", "/blog/", "Tüm yazılar")}</div>{marquee()}</section>
''', script=RV_JS, active="anasayfa")

# Hakkımızda
DEGERLER = [("Açıklık", "Hukuki durumunuzu, olasılıkları ve riskleri sade bir dille anlatırız."), ("Hazırlık", "Her dosyada belge ve süreleri baştan kontrol eder, yol haritasını ona göre kurarız."), ("Ulaşılabilirlik", "Sorularınızı yanıtsız bırakmaz, gelişmeleri zamanında bildiririz."), ("Gizlilik", "Paylaştığınız her bilgi avukatlık sırrı kapsamında korunur.")]
page("/hakkimizda/", "Hakkımızda | " + NAME, "Babayiğit Hukuk ve Danışmanlık; açık iletişim, titiz hazırlık ve gizlilik ilkeleriyle Kartal’da hukuki danışmanlık ve dava takibi sunar. Çalışma sürecimizi öğrenin.",
 phead("Hakkımızda", "Kartal’da bireylere ve işletmelere hukuki danışmanlık ve dava takibi.") +
 f'''<section><div class="wrap"><div class="abs rv"><div><p class="svc-lead">Hukuki sorunlar çoğu zaman hayatın en zor dönemlerinde ortaya çıkar. Sizi dinliyor, seçenekleri açıkça anlatıyor ve süreci birlikte yürütüyoruz.</p>
<p>Babayiğit Hukuk ve Danışmanlık; sigorta, ceza, aile, iş, gayrimenkul ve miras ile ticaret hukuku alanlarında çalışır. Uyuşmazlık çıkmadan önce danışmanlık verir, çıktıktan sonra dava ve takip süreçlerini yürütür.</p>
<p>Büromuz Kartal, Cevizli’dedir; Anadolu Yakası’nın tüm ilçelerinden başvuru kabul eder.</p></div>{ABS_FIG}</div></div></section>
<section class="light"><div class="wrap"><h2 class="rv">İlkelerimiz</h2><div class="vals">''' + "".join(f'<div class="svc-card rv"><h3>{h}</h3><p>{b}</p></div>' for h, b in DEGERLER) +
 f'''</div></div></section><section><div class="wrap"><h2 class="rv">Süreç nasıl işler?</h2>{steps_row}</div></section>''',
 active="hakkimizda", trail=[("Anasayfa", "/"), ("Hakkımızda", "/hakkimizda/")], script=RV_JS)

# Hizmetlerimiz
page("/calisma-alanlari/", "Çalışma Alanları: Sigorta, Ceza, Aile, İş | " + NAME, "Ceza hukuku, aile hukuku, iş hukuku, gayrimenkul ve miras hukuku, ticaret ve sözleşmeler ile sigorta hukuku alanlarında Kartal’da hukuki danışmanlık ve dava takibi.",
 phead("Hizmetlerimiz", "Bireylere ve işletmelere, uyuşmazlık çıkmadan önce ve çıktıktan sonra yanlarında olacak bir hukuki ortak.") +
 '<section class="light"><div class="wrap">' + area_cards() + '</div></section>',
 active="calisma", trail=[("Anasayfa", "/"), ("Hizmetlerimiz", "/calisma-alanlari/")])

def service_page(p, s, t, desc, konular):
    lead, adimlar, belgeler = SVC[s]
    digerleri = "".join(f'<a href="/calisma-alanlari/{a[0]}/">{a[1]}<span aria-hidden="true">→</span></a>' for a in AREAS if a[0] != s)
    body = ('<section><div class="wrap svc"><div class="svc-main">'
     f'<p class="svc-lead rv">{lead}</p>'
     + '<div class="rv">' + aimg(s, t, "eager") + '</div>'
     + '<h2 class="rv">Hangi konularda yardımcı oluyoruz?</h2><div class="svc-cards">' + "".join(f'<div class="svc-card rv"><h3>{h}</h3><p>{b}</p></div>' for h, b in konular) + '</div>'
     + '<h2 class="rv">Süreç nasıl işler?</h2><ol class="svc-steps">' + "".join(f'<li class="rv"><h3>{h}</h3><p>{b}</p></li>' for h, b in adimlar) + '</ol>'
     + '<div class="svc-docs rv"><h2>Görüşmeye neler getirmelisiniz?</h2><ul>' + "".join(f'<li>{x}</li>' for x in belgeler) + '</ul><p>Başvuru süreleri sınırlıdır. Belgeleriniz eksik olsa da beklemeden bize ulaşın.</p></div>'
     + NOTE + '</div><aside class="svc-side">'
     + f'<nav class="svc-other" aria-label="Diğer hizmetler"><h2>Diğer hizmetler</h2>{digerleri}</nav>'
     + '<nav class="svc-other" aria-label="Blog ve Makaleler"><h2>Blog ve Makaleler</h2>' + "".join(f'<a href="/blog/{d["slug"]}/">{d["name"]} Avukat<span aria-hidden="true">→</span></a>' for d in DISTRICTS[:5])
     + '<a href="/blog/">Tüm yazılar<span aria-hidden="true">→</span></a></nav></aside></div></section>')
    page(p, f"{t} | Babayiğit Hukuk", desc, phead(t, desc, ("Hizmetlerimiz", "/calisma-alanlari/")) + body, active="calisma",
         trail=[("Anasayfa", "/"), ("Hizmetlerimiz", "/calisma-alanlari/"), (t, p)], script=RV_JS)

for s, n, i, k, t, desc, blocks in AREAS:
    service_page(f"/calisma-alanlari/{s}/", s, t, desc, blocks)

# Blog
def mimg(slug, area, alt, lz):
    if not (ROOT / "assets" / "makale" / f"{slug}.jpg").exists(): return aimg(area, alt, lz)
    return f'<img alt="{alt}" class="cimg" decoding="async" width="1200" height="600" loading="{lz}" src="/assets/makale/{slug}.jpg">'
page("/blog/", "Blog: Anadolu Yakası Avukat Rehberi | " + NAME, "Pendik, Kartal ve İstanbul Anadolu Yakası’nın tüm ilçelerinde hukuki süreçler hakkında kısa ve anlaşılır rehberler.",
 phead("Blog ve Makaleler", "Sık karşılaşılan hukuki konularda kısa makaleler ve ilçe rehberleri.") +
 '<section><div class="wrap"><h2 class="rv">Makaleler</h2><div class="bgrid" style="margin-top:1.6rem">' + "".join(f'<a class="card rv" href="/blog/{x[0]}/">{mimg(x[0], x[1], x[2], "lazy")}<div class="cb"><h3>{x[2]}</h3><p>{x[3]}</p><span class="go">Yazıyı oku →</span></div></a>' for x in ARTICLES) +
 '</div></div></section><section class="light"><div class="wrap"><h2 class="rv">İlçe rehberleri</h2><div class="bgrid" style="margin-top:1.6rem">' + "".join(f'<a class="card rv" href="/blog/{d["slug"]}/">{img(d)}<div class="cb"><h3>{d["name"]} Avukat</h3><p>{esc(d["desc"])}</p><span class="go">Yazıyı oku →</span></div></a>' for d in DISTRICTS) +
 '</div><p class="note" style="margin-top:2rem">Bu yazılar genel bilgilendirme amaçlıdır; hukuki görüş niteliği taşımaz.</p></div></section>',
 active="blog", trail=[("Anasayfa", "/"), ("Blog", "/blog/")], script=RV_JS)
for d in DISTRICTS:
    p = f"/blog/{d['slug']}/"; n = d["name"]; t = f"{n} Avukatlık: Hukuki Danışmanlık ve Dava Takibi"
    body = (f"<p>{esc(d['intro'])}</p>" if d["intro"] else "") + "".join(f"<h2>{esc(h)}</h2><p>{esc(b)}</p>" for h, b in d["blocks"])
    if d["close"]: body += f"<p>{n} ve çevresindeki müvekkillerimize Kartal’daki büromuzdan hizmet veriyoruz; ilk görüşme için bizi arayabilirsiniz.</p>"
    art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": t, "description": d["desc"], "datePublished": DATE, "dateModified": DATE, "inLanguage": "tr",
           "mainEntityOfPage": SITE + p, "author": {"@id": SITE + "/#firma"}, "publisher": {"@id": SITE + "/#firma"}, "image": SITE + (f"/assets/blog/{d['slug'].removesuffix('-avukat')}.jpg" if has(d) else "/assets/og.png")}
    page(p, f"{n} Avukat | Babayiğit Hukuk ve Danışmanlık", d["desc"], phead(t, d["desc"], ("Tüm yazılar", "/blog/")) +
     '<section><div class="wrap svc"><div class="svc-main art-body">' + (f'<div class="rv">{img(d).replace("lazy", "eager")}</div>' if has(d) else "") + body + NOTE + '</div><aside class="svc-side">'
     + sidebox("Diğer ilçeler", [(f'{x["name"]} Avukat', f'/blog/{x["slug"]}/') for x in DISTRICTS if x is not d][:5] + [("Tüm yazılar", "/blog/")])
     + sidebox("Hizmetlerimiz", [(x[1], f"/calisma-alanlari/{x[0]}/") for x in AREAS]) + '</aside></div></section>',
     active="blog", trail=[("Anasayfa", "/"), ("Blog", "/blog/"), (t, p)], script=RV_JS, schema=[art])

for slug, area, t, desc, lead, blocks in ARTICLES:
    p = f"/blog/{slug}/"; aname = next(x[1] for x in AREAS if x[0] == area)
    toc = '<nav class="toc" aria-label="İçindekiler"><strong>İçindekiler</strong><ol>' + "".join(f'<li><a href="#b{i}">{h}</a></li>' for i, (h, _) in enumerate(blocks, 1)) + '</ol></nav>'
    para = lambda x: "<ul>" + "".join(f"<li>{v}</li>" for v in x) + "</ul>" if isinstance(x, list) else "".join(f"<p>{v}</p>" for v in x.split("\n\n"))
    body = f'<p class="svc-lead">{lead}</p>' + toc.replace('class="toc"', 'class="toc toc-m"') + "".join(f'<h2 id="b{i}">{h}</h2>{para(x)}' for i, (h, x) in enumerate(blocks, 1))
    art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": t, "description": desc, "datePublished": DATE, "dateModified": DATE, "inLanguage": "tr",
           "mainEntityOfPage": SITE + p, "author": {"@id": SITE + "/#firma"}, "publisher": {"@id": SITE + "/#firma"}, "image": SITE + (f"/assets/makale/{slug}.jpg" if (ROOT / "assets" / "makale" / f"{slug}.jpg").exists() else "/assets/og.png")}
    page(p, f"{t} | Babayiğit Hukuk", desc, phead(t, desc, ("Tüm yazılar", "/blog/")) +
     '<section><div class="wrap svc"><div class="svc-main art-body"><div class="rv">' + mimg(slug, area, t, "eager") + "</div>" + body + NOTE + '</div><aside class="svc-side art-side">' + toc
     + sidebox("Benzer yazılar", [(x[2], f"/blog/{x[0]}/") for x in ARTICLES if x[1] == area and x[0] != slug] + [("Tüm yazılar", "/blog/")])
     + sidebox("İlgili hizmet", [(aname, f"/calisma-alanlari/{area}/")]) + '</aside></div></section>',
     active="blog", trail=[("Anasayfa", "/"), ("Blog", "/blog/"), (t, p)], script=RV_JS, schema=[art])

# İletişim
FORM_JS = '''<script>
document.getElementById('f').addEventListener('submit',function(e){e.preventDefault();var f=this,t='Merhaba, adım '+f.ad.value.trim()+'. Hukuki konu: '+f.konu.value.trim()+'. Konu: '+f.msg.value.trim();var a=document.createElement('a');a.href='https://wa.me/%s?text='+encodeURIComponent(t);a.target='_blank';a.rel='noopener';document.body.appendChild(a);a.click();a.remove()});
</script>''' % WA
page("/iletisim/", "İletişim | " + NAME, f"Babayiğit Hukuk ve Danışmanlık iletişim: {ADDR}. Telefon {TEL}. Randevu için arayın veya WhatsApp’tan yazın.",
 phead("İletişim", "Randevu için arayın, e-posta gönderin ya da formu doldurup WhatsApp’tan yazın.") +
 f'''<section class="light"><div class="wrap"><div class="icards">
<a class="svc-card rv" href="tel:{TEL_INTL}"><h2>Telefon</h2><p>{TEL}</p></a><a class="svc-card rv" href="mailto:{MAIL}"><h2>E-posta</h2><p>{MAIL}</p></a>
<div class="svc-card rv"><h2>Çalışma saatleri</h2><p>{HOURS}</p></div><div class="svc-card rv"><h2>Adres</h2><p>Cevizli Mah. Nursanlar Plaza-3 No: 52, Kartal / İstanbul</p></div></div></div></section>
<section><div class="wrap contact"><div class="rv"><h2>Bize yazın</h2><p class="lead">Konunuzu kısaca anlatın; mesajınız WhatsApp üzerinden bize iletilsin, size dönüş yapalım.</p>
<ul class="ticks"><li>Kimlik ve sağlık bilgisi gibi hassas verileri forma yazmayın</li><li>Süreli işlerde (tebligat, icra, fesih) tarihi belirtin</li><li>Belgelerinizi görüşmeye getirin</li></ul></div>
<form class="wa" id="f"><label>Adınız soyadınız<input autocomplete="name" name="ad" required></label>
<label>Hukuki konu<input name="konu" placeholder="Örneğin: kira, boşanma, iş kazası" required></label>
<label class="grow">Konunuz<textarea name="msg" required></textarea></label>
<label class="chk"><input name="onay" required type="checkbox"><span>Yazdığım bilgilerin WhatsApp üzerinden iletilmesini ve işlenmesini kabul ediyorum.</span></label>
<button class="btn fill" type="submit">WhatsApp’ta devam et <span aria-hidden="true">→</span></button></form></div></div></section><div class="mapw"><iframe class="map" width="100%" height="450" title="Babayiğit Hukuk ve Danışmanlık konumu" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3250.7020780946523!2d29.17479621185054!3d40.91258937124438!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x14cac5007ba2e967%3A0xeb783ee8cc6e5874!2sNursanlar%20Plaza%203!5e0!3m2!1str!2str!4v1797895257526!5m2!1str!2str"></iframe></div>''',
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

# Kurumsal sayfalar
def _sec(h, *ps, ul=None):
    return f"<h2>{h}</h2>" + "".join(f"<p>{p}</p>" for p in ps) + (("<ul>" + "".join(f"<li>{x}</li>" for x in ul) + "</ul>") if ul else "")
def _legal(sl, ti, desc, lead, body):
    page(f"/{sl}/", f"{ti} | " + NAME, desc, phead(ti, lead) + '<section><div class="wrap art">' + body + f'<p class="note">Son güncelleme: 22 Aralık 2026. Sorularınız için <a class="more" href="/iletisim/">bize ulaşın</a> veya <a class="more" href="mailto:{MAIL}">{MAIL}</a> adresine yazın.</p></div></section>', trail=[("Anasayfa", "/"), (ti, f"/{sl}/")])

_legal("cerezler", "Çerez Politikası", f"{NAME} internet sitesinde çerez kullanımı, üçüncü taraf içerikler ve çerez tercihlerinizi nasıl yönetebileceğiniz.", "Bu internet sitesinde çerez kullanımı ve tercihlerinizi yönetme yolları.",
 _sec("Çerez nedir?", "Çerezler, ziyaret ettiğiniz internet sitesinin tarayıcınıza veya cihazınıza yerleştirdiği küçük metin dosyalarıdır. Siteyi hatırlamak, tercihlerinizi korumak veya ziyaret istatistiği toplamak için kullanılabilir.")
 + _sec("Sitemizin kullandığı çerezler", "Bu internet sitesi kendi adına çerez yerleştirmez. Oturum açma, üyelik, reklam veya ziyaretçi takibi (analitik) amaçlı bir çerez kullanılmamaktadır. İleride bu tür bir araç kullanılırsa bu sayfa güncellenir ve gerekli olduğu yerde onayınız istenir.")
 + _sec("Üçüncü taraf içerikler", "Sitemizde aşağıdaki üçüncü taraf hizmetlerden içerik yüklenir. Bu sağlayıcılar kendi politikalarına göre çerez veya benzeri teknolojiler kullanabilir:", ul=["<b>Google Haritalar:</b> İletişim sayfasındaki harita Google tarafından sunulur. Harita yüklendiğinde Google çerez yerleştirebilir ve IP adresinizi işleyebilir.", "<b>Google Fonts:</b> Sitenin yazı tipleri Google sunucularından yüklenir. Bu sırada IP adresiniz Google’a iletilir.", "<b>WhatsApp:</b> “WhatsApp’tan yazın” bağlantılarına tıkladığınızda WhatsApp’a yönlendirilirsiniz. Bundan sonrası WhatsApp’ın kendi politikalarına tabidir."])
 + _sec("Çerezleri nasıl yönetebilirsiniz?", "Tarayıcınızın ayarlarından çerezleri silebilir, engelleyebilir veya her çerez için uyarı almayı seçebilirsiniz. Üçüncü taraf çerezleri engellediğinizde haritanın görünümü etkilenebilir; sitenin diğer bölümleri çalışmaya devam eder.")
 + _sec("Daha fazla bilgi", 'Kişisel verilerinizin işlenmesi hakkında <a class="more" href="/kvkk/">KVKK Aydınlatma Metni</a> ve <a class="more" href="/gizlilik/">Gizlilik Politikası</a> sayfalarına bakabilirsiniz.'))

_legal("gizlilik", "Gizlilik Politikası", f"{NAME} gizlilik politikası: hangi bilgilerin işlendiği, nasıl korunduğu ve kimlerle paylaşılabileceği.", "Bilgilerinizi nasıl işlediğimiz, koruduğumuz ve kimlerle paylaşabileceğimiz.",
 _sec("Kapsam", f"Bu politika, {NAME} internet sitesini kullanırken paylaştığınız bilgilerin nasıl ele alındığını açıklar. Büroyla kurulacak avukat–müvekkil ilişkisi ayrıca avukatlık mevzuatına ve vekâlet sözleşmesine tabidir.")
 + _sec("Hangi bilgileri işliyoruz?", "", ul=["<b>İletişim bilgileriniz:</b> Bizi arattığınızda, e-posta gönderdiğinizde veya WhatsApp’tan yazdığınızda paylaştığınız ad, telefon numarası ve e-posta adresi.", "<b>Talebinizin içeriği:</b> Mesajınızda veya formlarda yazdığınız hukuki konu, tarih ve benzeri bilgiler.", "<b>Teknik kayıtlar:</b> Sitenin barındırıldığı sunucuda, güvenlik ve işleyiş için IP adresi ve tarayıcı bilgisi gibi standart erişim kayıtları tutulabilir."])
 + _sec("Sitedeki formlar nasıl çalışır?", "İletişim ve hesaplama sayfalarındaki formlar, yazdığınız bilgileri sitemizin sunucusuna kaydetmez. “WhatsApp’tan gönder” düğmesine bastığınızda bu bilgiler, hazır bir mesaj olarak WhatsApp’a aktarılır ve siz göndermeden bize ulaşmaz. Hassas bilgileri (kimlik numarası, banka bilgisi gibi) ilk mesajda paylaşmanızı önermeyiz.")
 + _sec("Bilgilerinizi ne için kullanırız?", "", ul=["Talebinize dönüş yapmak ve randevu planlamak.", "Hukuki danışmanlık ve dava takibi hizmetini yürütmek.", "Hukuki yükümlülüklerimizi yerine getirmek.", "Sitenin güvenliğini ve işleyişini sağlamak."])
 + _sec("Kimlerle paylaşırız?", "Bilgilerinizi satmayız. Yalnızca hizmetin gerektirdiği ölçüde ve yasal sınırlar içinde; mahkemeler ve diğer yetkili kurumlarla, yasal bir zorunluluk olduğunda kamu makamlarıyla, WhatsApp gibi iletişim hizmeti sağlayıcılarıyla ve internet sitesinin barındırıldığı altyapı sağlayıcısıyla paylaşılabilir.")
 + _sec("Gizlilik ve güvenlik", "Avukatlık Kanunu uyarınca müvekkillerimizin bize emanet ettiği bilgilerde sır saklama yükümlülüğü altındayız. Bilgilerinizi yetkisiz erişime karşı korumak için makul teknik ve idari önlemler alırız. Ancak internet üzerinden yapılan hiçbir iletişimin tamamen güvenli olduğu garanti edilemez.")
 + _sec("Saklama süresi", "Bilgileriniz, işlenme amacının gerektirdiği süre ve ilgili mevzuatta öngörülen saklama süreleri boyunca tutulur; sürenin dolmasının ardından silinir, yok edilir veya anonim hâle getirilir.")
 + _sec("Başka sitelere bağlantılar", "Sitemizdeki bazı bağlantılar (ör. “Bağlantılar” menüsündeki kurumlar) başka internet sitelerine gider. Bu sitelerin içeriğinden ve gizlilik uygulamalarından sorumlu değiliz.")
 + _sec("Haklarınız", 'Kişisel verilerinize ilişkin haklarınız ve başvuru yolları <a class="more" href="/kvkk/">KVKK Aydınlatma Metni</a> sayfasında açıklanmıştır.')
 + _sec("Değişiklikler", "Bu politikayı gerektiğinde güncelleyebiliriz. Güncel sürüm her zaman bu sayfada yayımlanır."))

page("/baglantilar/", "Faydalı Bağlantılar | " + NAME, "Yargı kurumları, meslek örgütleri, mevzuat ve alternatif çözüm kurumlarının resmî internet sitelerine bağlantılar.", phead("Bağlantılar", "Hukuki işlemlerinizde sık başvurulan resmî kurumların internet siteleri.") + '<section class="light"><div class="wrap"><div class="lkg">' + "".join(f'<div class="sg"><b>{g}</b>' + "".join(f'<a href="{u}" rel="noopener" target="_blank">{n}</a>' for n, u in it) + '</div>' for g, it in LINK_GROUPS) + '</div><p class="note">Bu siteler ilgili kurumlara aittir; içeriklerinden büromuz sorumlu değildir.</p></div></section>', active="baglantilar", trail=[("Anasayfa", "/"), ("Bağlantılar", "/baglantilar/")])

_FAQ = [
 ("Randevuyu nasıl alabilirim?", f"Bizi {TEL} numaralı telefondan arayabilir, WhatsApp’tan yazabilir, {MAIL} adresine e-posta gönderebilir veya İletişim sayfasındaki formu kullanabilirsiniz. Çalışma saatlerimiz: {HOURS}."),
 ("Hangi alanlarda hizmet veriyorsunuz?", "Sigorta hukuku, ceza hukuku, aile hukuku, iş hukuku, gayrimenkul ve miras hukuku ile ticaret ve sözleşmeler hukuku alanlarında hukuki danışmanlık ve dava takibi hizmeti veriyoruz."),
 ("Hangi bölgelerde hizmet veriyorsunuz?", "Büromuz Kartal’dadır. Başta Kartal, Pendik, Maltepe, Kadıköy, Ataşehir, Ümraniye, Üsküdar ve Tuzla olmak üzere İstanbul Anadolu Yakası’ndaki müvekkillere hizmet veriyoruz."),
 ("İlk görüşmeye hangi belgelerle gelmeliyim?", "Kimliğiniz, konuyla ilgili sözleşme, yazışma, tebligat, dilekçe, karar veya rapor gibi elinizdeki tüm belgelerin birer kopyası yeterlidir. Belgeleriniz eksikse de görüşmeye gelebilirsiniz; hangi belgelerin temin edileceğini birlikte belirleriz."),
 ("Hukuki süreç nasıl işler?", "Önce durumunuzu dinler ve belgeleri inceleriz. Ardından olası yolları, riskleri ve tahmini süreci açıkça anlatır, birlikte karar veririz. Karar verildikten sonra gerekli başvuru, dava veya savunma hazırlanır ve süreç boyunca sizi bilgilendiririz."),
 ("Avukatlık ücreti nasıl belirlenir?", "Ücret, işin türüne ve kapsamına göre avukat ile müvekkil arasında yapılan vekâlet sözleşmesiyle belirlenir. Ücret konusunda ilk görüşmede net bilgi verilir."),
 ("Dava ne kadar sürer?", "Süre; davanın türüne, mahkemenin iş yüküne, bilirkişi ve delil süreçlerine göre değişir. Bu nedenle kesin bir süre veya sonuç vaadinde bulunmayız; dosyanızı inceledikten sonra gerçekçi bir tahmin paylaşırız."),
 ("Paylaştığım bilgiler gizli kalır mı?", 'Evet. Avukatlar, Avukatlık Kanunu gereği müvekkillerinin sırlarını saklamakla yükümlüdür. Kişisel verilerinizin işlenmesi hakkında ayrıntılı bilgi için <a class="more" href="/kvkk/">KVKK Aydınlatma Metni</a> sayfasına bakabilirsiniz.'),
 ("Sitedeki hesaplama araçları kesin sonuç verir mi?", 'Hayır. Hesaplama araçları yalnızca genel bilgi ve tahmini sonuç içindir; somut dosyanızdaki hak ve tutarlar farklı olabilir. Kesin değerlendirme için <a class="more" href="/iletisim/">bizimle görüşün</a>.'),
 ("Bu sitedeki bilgiler hukuki tavsiye yerine geçer mi?", "Hayır. Sitedeki yazılar genel bilgilendirme amaçlıdır ve avukat–müvekkil ilişkisi kurmaz. Durumunuza özel görüş için bir avukata danışmanız gerekir."),
]
_strip = lambda t: re.sub(r"<[^>]+>", "", t)
page("/sss/", "Sıkça Sorulan Sorular | " + NAME, f"{NAME} hakkında sıkça sorulan sorular: randevu, ücret, süreç, belgeler ve gizlilik.", phead("Sıkça Sorulan Sorular", "Randevu, süreç, ücret ve gizlilik hakkında merak edilenler.") + '<section><div class="wrap art">' + "".join(f"<h2>{q}</h2><p>{a}</p>" for q, a in _FAQ) + '<p class="note">Aradığınız yanıtı bulamadıysanız <a class="more" href="/iletisim/">bize yazın</a>.</p></div></section>',
     trail=[("Anasayfa", "/"), ("Sıkça Sorulan Sorular", "/sss/")],
     schema=[{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": _strip(a)}} for q, a in _FAQ]}])

_legal("kvkk", "KVKK Aydınlatma Metni", f"{NAME} KVKK aydınlatma metni: veri sorumlusu, işlenen veriler, amaçlar, hukuki sebepler, aktarım ve haklarınız.", "6698 sayılı Kişisel Verilerin Korunması Kanunu kapsamında aydınlatma metni.",
 _sec("Veri sorumlusu", f"6698 sayılı Kişisel Verilerin Korunması Kanunu (“KVKK”) uyarınca kişisel verileriniz, veri sorumlusu sıfatıyla <b>{NAME}</b> (“Büro”) tarafından işlenmektedir. Adres: {ADDR}. E-posta: {MAIL}. Telefon: {TEL}.")
 + _sec("İşlenen kişisel veriler", "", ul=["<b>Kimlik ve iletişim verileri:</b> ad, soyad, telefon numarası, e-posta adresi.", "<b>Talep ve işlem verileri:</b> iletişim kanallarıyla ilettiğiniz mesajlar, randevu talepleri ve hukuki konuya ilişkin paylaştığınız bilgi ve belgeler.", "<b>İşlem güvenliği verileri:</b> internet sitesi erişimine ilişkin IP adresi ve tarayıcı bilgisi gibi teknik kayıtlar."])
 + _sec("İşleme amaçları", "", ul=["Taleplerinize yanıt vermek ve randevu planlamak.", "Hukuki danışmanlık ve dava takibi hizmetlerini yürütmek.", "Avukatlık ve ilgili mevzuattan doğan yükümlülükleri yerine getirmek.", "Bilgi güvenliğini ve internet sitesinin işleyişini sağlamak.", "Hakkın tesisi, kullanılması veya korunması için gerekli süreçleri yürütmek."])
 + _sec("Hukuki sebepler", "Kişisel verileriniz KVKK’nın 5. maddesindeki şu sebeplere dayanılarak işlenir: bir sözleşmenin kurulması veya ifasıyla doğrudan ilgili olması, hukuki yükümlülüğün yerine getirilmesi, bir hakkın tesisi, kullanılması veya korunması için zorunlu olması ve ilgili kişinin temel hak ve özgürlüklerine zarar vermemek kaydıyla meşru menfaat. Bu sebeplerin bulunmadığı hâllerde açık rızanız aranır.")
 + _sec("Verilerin toplanma yöntemi", "Verileriniz; telefon, e-posta, WhatsApp, yüz yüze görüşme ve internet sitesindeki iletişim bağlantıları aracılığıyla, kısmen otomatik yollarla toplanır. İnternet sitemizdeki formlar girdiğiniz bilgileri sunucumuza kaydetmez; bu bilgiler yalnızca siz gönderdiğinizde WhatsApp mesajı olarak bize ulaşır.")
 + _sec("Verilerin aktarılması", "Kişisel verileriniz, yukarıdaki amaçlarla sınırlı olarak; yetkili kamu kurum ve kuruluşlarına, mahkemelere ve icra daireleri gibi yargı mercilerine, hizmetin gerektirdiği ölçüde karşı taraf vekillerine ve bilirkişilere, ayrıca iletişim ve barındırma hizmeti sağlayıcılarına aktarılabilir. WhatsApp üzerinden yazışmanız hâlinde verileriniz, hizmet sağlayıcının altyapısı nedeniyle yurt dışında işlenebilir; bunu tercih etmiyorsanız bizi telefonla arayabilir veya e-posta gönderebilirsiniz.")
 + _sec("Saklama süresi", "Verileriniz, işlenme amacının gerektirdiği süre ve ilgili mevzuatta öngörülen saklama süreleri boyunca muhafaza edilir; sürenin sonunda silinir, yok edilir veya anonim hâle getirilir.")
 + _sec("KVKK madde 11 kapsamındaki haklarınız", "Veri sorumlusuna başvurarak aşağıdaki haklarınızı kullanabilirsiniz:", ul=["Kişisel verilerinizin işlenip işlenmediğini öğrenme ve işlenmişse buna ilişkin bilgi talep etme.", "İşlenme amacını ve amacına uygun kullanılıp kullanılmadığını öğrenme.", "Yurt içinde veya yurt dışında verilerin aktarıldığı üçüncü kişileri bilme.", "Eksik veya yanlış işlenmiş verilerin düzeltilmesini isteme.", "KVKK’nın 7. maddesindeki şartlar çerçevesinde verilerin silinmesini veya yok edilmesini isteme.", "Düzeltme, silme ve yok etme işlemlerinin verilerin aktarıldığı üçüncü kişilere bildirilmesini isteme.", "İşlenen verilerin otomatik sistemlerle analiz edilmesi sonucu aleyhinize bir sonucun ortaya çıkmasına itiraz etme.", "Kanuna aykırı işleme nedeniyle zarara uğramanız hâlinde zararın giderilmesini talep etme."])
 + _sec("Başvuru yöntemi", f"Taleplerinizi, kimliğinizi tespit edecek bilgilerle birlikte yazılı olarak {ADDR} adresine iletebilir veya {MAIL} adresine e-posta ile gönderebilirsiniz. Başvurular, talebin niteliğine göre en geç otuz gün içinde sonuçlandırılır."))

page("/404.html", "Sayfa bulunamadı | " + NAME, "Aradığınız sayfa bulunamadı.",
 '<section class="e404"><div class="wrap"><p class="code" aria-hidden="true">404</p><h1>Sayfa bulunamadı.</h1><p>Adres yanlış yazılmış ya da sayfa taşınmış olabilir.<br>Ana sayfadan devam edebilirsiniz.</p><div class="btns"><a class="btn fill" href="/">Ana sayfaya dön</a><a class="btn line" href="https://wa.me/' + WA + '" rel="noopener" target="_blank">WhatsApp\'tan yazın</a></div><div class="ln"><a href="/calisma-alanlari/">Hizmetlerimiz</a><a href="/hakkimizda/">Hakkımızda</a><a href="/blog/">Blog</a><a href="/iletisim/">İletişim</a></div></div></section>', noindex=True)

pr = lambda u: "1.0" if u == "/" else ("0.8" if u.count("/") <= 2 else "0.7")
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{DATE}</lastmod><priority>{pr(u)}</priority></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
(ROOT / "CNAME").write_text("babayigithukuk.com.tr\n") if not BASE else None; (ROOT / ".nojekyll").write_text("")
(ROOT / "assets" / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="6" fill="#111b2e"/><text x="20" y="29" text-anchor="middle" font-family="Georgia,serif" font-size="24" font-weight="700" fill="#b38b4a">B</text></svg>')
print(len(urls), "indexed pages")

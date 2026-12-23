# Hesaplama araçları. Oran/tutar değişince: TAVAN, faiz dönemleri (ORAN) ve harç sabitleri güncellenir.
def _n(name, label, hint="", req=True, step="0.01", val=""):
    h = f'<span class="hint">{hint}</span>' if hint else ""
    kind = 'type="text" data-tl autocomplete="off"' if name in ("brut", "tavan", "ana", "deger", "rayic", "km") else f'type="number" min="0" step="{step}"'
    return f'<label>{label}<input {kind} name="{name}" inputmode="decimal"{" required" if req else ""}{f" value={val!r}" if val else ""}>{h}</label>'
def _d(name, label, req=True):
    return f'<label>{label}<input type="date" name="{name}"{" required" if req else ""}></label>'
def _s(name, label, opts):
    return f'<label>{label}<select name="{name}">' + "".join(f'<option value="{v}">{t}</option>' for v, t in opts) + '</select></label>'
_brut = _n("brut", "Aylık brüt ücret (TL)")
def _g(*f): return "".join(f'<div class="g2">{"".join(f[i:i+2])}</div>' for i in range(0, len(f), 2))

# Parça yüzdeleri (değişen, boyalı, lokal boyalı): koptay.av.tr hesaplayıcısındaki değerler, resmî tablo değildir.
PARCA = [("sase", "Şasi / podye / direk", "12", "7.5", "4.5"), ("tavan", "Tavan", "11", "6.5", "3.5"), ("kaput", "Motor kaputu", "6.5", "3.8", "2"),
 ("bagaj", "Bagaj kapağı", "5", "2.8", "1.5")] + [(k, ad, *o) for o, l in (
 (("5", "2.8", "1.5"), [("arka_sag", "Sağ arka çamurluk"), ("arka_sol", "Sol arka çamurluk")]),
 (("3.6", "2", "1.1"), [("kapi_on_sag", "Sağ ön kapı"), ("kapi_on_sol", "Sol ön kapı"), ("kapi_arka_sag", "Sağ arka kapı"), ("kapi_arka_sol", "Sol arka kapı")]),
 (("3.4", "1.9", "1"), [("on_sag", "Sağ ön çamurluk"), ("on_sol", "Sol ön çamurluk")]),
 (("0.8", "0.4", "0.2"), [("tampon_on", "Ön tampon"), ("tampon_arka", "Arka tampon")])) for k, ad in l]

# slug, ad, ikon, kısa açıklama, yöntem, alanlar, not
CALC = [
 ("kidem-tazminati", "Kıdem ve ihbar tazminatı", "i-is", "Giriş ve çıkış tarihinizle kıdem ve ihbar tazminatınızı hesaplayın.",
  "Kıdem tazminatında her tam yıl için 30 günlük brüt ücret esas alınır, artan süre orantılı eklenir (1475 sayılı Kanun m.14). İhbar süresi kıdeme göre 2, 4, 6 veya 8 haftadır (4857 sayılı İş Kanunu m.17).",
  _g(_d("giris", "İşe giriş tarihi"), _d("cikis", "İşten çıkış tarihi"),
     _n("brut", "Aylık giydirilmiş brüt ücret (TL)", "Yol, yemek, prim gibi düzenli yan haklar dahil."),
     _n("tavan", "Kıdem tavanı (TL)", "2026 çıkışları için boş bırakın, otomatik uygulanır.", False),
     _s("gv", "İhbar tazminatında gelir vergisi dilimi", [(v, f"%{v}") for v in (15, 20, 27, 35, 40)])),
  "Kıdem tazminatı için en az bir yıl çalışma ve kanunda sayılan fesih sebeplerinden biri gerekir. İhbar tazminatı, bildirim süresine uymayan tarafça ödenir."),
 ("fazla-mesai-ucreti", "Fazla mesai ücreti", "i-is", "Haftalık 45 saati aşan çalışmanızın ücretini hesaplayın.",
  "Saatlik ücret, aylık brüt ücretin 225’e bölünmesiyle bulunur. Fazla çalışmanın her saati %50 zamlı ödenir; haftalık süre sözleşmede 45 saatin altındaysa 45 saate kadarki fazla sürelerle çalışma %25 zamlıdır (4857 m.41).",
  _g(_brut, _n("saat", "Toplam fazla çalışma saati (45 saati aşan)"), _n("fsc", "Fazla sürelerle çalışma saati (varsa)", "", False)),
  "Yıllık 270 saat sınırı, serbest zaman kullanımı, zamanaşımı ve mahkemelerin uyguladığı hakkaniyet indirimi hesaba katılmamıştır."),
 ("yillik-izin-ucreti", "Yıllık izin ücreti", "i-is", "Kullanmadığınız yıllık izinlerin brüt karşılığını hesaplayın.",
  "Sözleşme sona erdiğinde kullanılmayan izin, son brüt ücretin 30’da biri üzerinden gün başına ödenir (4857 m.59). Yıllık izin süresi 1–5 yıl kıdemde en az 14, 5–15 yılda 20, 15 yıl ve üzerinde 26 gündür (m.53).",
  _g(_brut, _n("gun", "Kullanılmayan izin günü", "", True, "1")),
  "18 ve daha küçük, 50 ve daha büyük yaştaki işçilerde izin 20 günden az olamaz. Sözleşmeyle daha uzun izin verilebilir."),
 ("hafta-tatili-ucreti", "Hafta tatili ücreti", "i-is", "Hafta tatilinde çalıştığınız günlerin ek ücretini hesaplayın.",
  "Hafta tatilinde çalışılan gün için, aylık ücret içindeki tatil ücretine ek olarak bir günlük ücret %50 zamlı (1,5 yevmiye) hesaplanır (4857 m.46 ve Yargıtay uygulaması).",
  _g(_brut, _n("gun", "Çalışılan hafta tatili günü", "", True, "1")),
  "Zamanaşımı ve hakkaniyet indirimi hesaba katılmamıştır."),
 ("genel-tatil-ucreti", "Bayram ve genel tatil ücreti", "i-is", "Resmî tatilde çalışmanızın ek ücretini hesaplayın.",
  "Ulusal bayram ve genel tatil günlerinde çalışan işçiye, o günün ücretine ek olarak çalışılan her gün için bir günlük ücret ödenir (4857 m.47).",
  _g(_brut, _n("gun", "Çalışılan resmî tatil günü", "Yarım gün için 0,5 yazın.", True, "0.5")),
  "Zamanaşımı ve hakkaniyet indirimi hesaba katılmamıştır."),
 ("faiz", "Yasal faiz", "i-sozlesme", "Alacağınıza iki tarih arasında işleyen basit faizi hesaplayın.",
  "Kanuni faiz 31.05.2024’e kadar yıllık %9, 01.06.2024’ten itibaren %24, 31.07.2026’dan itibaren %31 uygulanır (3095 sayılı Kanun). Basit faiz, 365 gün esasıyla dönem dönem hesaplanır. Sözleşme veya ticari faiz için oranı kendiniz girebilirsiniz.",
  _g(_n("ana", "Ana para (TL)"), _n("oran", "Özel yıllık faiz oranı (%)", "Boş bırakırsanız kanuni faiz uygulanır.", False),
     _d("bas", "Faiz başlangıç tarihi"), _d("bit", "Faiz bitiş tarihi")),
  "Kanuni faiz hesabı 01.01.2006 ve sonrası içindir. Faize faiz yürütülmez."),
 ("dava-harci", "Dava harcı", "i-sozlesme", "Para alacağı davasında dava açarken ödenecek harçları hesaplayın (2026).",
  "Konusu para olan davalarda karar ve ilam harcı dava değerinin binde 68,31’idir; bunun dörtte biri dava açılırken peşin ödenir (492 sayılı Harçlar Kanunu). Başvurma harcı 2026 yılında asliye mahkemelerinde 732,00 TL, sulh hukuk mahkemelerinde 335,20 TL’dir.",
  _g(_n("deger", "Dava değeri (TL)"), _s("mah", "Mahkeme", [("732", "Asliye, iş, aile, tüketici, ticaret"), ("335.2", "Sulh hukuk")])),
  "Gider avansı, vekâlet harcı ve vekâlet ücreti dahil değildir. Harçtan muafiyet hâlleri olabilir. Tutarlar her yıl değişir."),
 ("arac-deger-kaybi", "Araç değer kaybı", "i-sigorta", "Kaza sonrası aracınızın tahmini değer kaybını hesaplayın.",
  "Her hasarlı parça için rayiç değer, parçanın ve işlemin yüzde katsayısıyla çarpılır; toplam, kilometre katsayısıyla çarpılır. Kilometre katsayısı: 0–14.999 km 0,90; 15.000–29.999 km 0,80; 30.000–44.999 km 0,60; 45.000–59.999 km 0,40; 60.000–74.999 km 0,30; 75.000–149.999 km 0,20; 150.000 km ve üzeri 0,10.",
  _g(_n("rayic", "Aracın rayiç değeri (TL)"), _n("km", "Kaza tarihindeki kilometre"),
     _s("gecmis", "Kaza öncesi hasar durumu", [("1", "Hasarsız"), ("0.75", "Küçük hasar veya boya geçmişi"), ("0.35", "Değişen parça veya ağır hasar geçmişi")]),
     _s("kusur", "Sizin kusur oranınız", [(v, f"%{v}") for v in (0, 25, 50, 75)]))
  + '<p class="note">Hasarlı parçaları ve yapılan işlemi ekspertiz raporunuza göre seçin.</p>'
  + _g(*[_s("p_" + k, ad, [("0", "İşlem yok"), (d, "Değişen"), (b, "Boyalı"), (l, "Lokal boyalı")]) for k, ad, d, b, l in PARCA]),
  "Sonuç tahminidir ve rayiç değerin %35’i ile sınırlıdır; sigorta şirketi, eksper veya mahkeme farklı bir tutar belirleyebilir."),
]

CALC.insert(0, CALC.pop(next(i for i, c in enumerate(CALC) if c[0] == "arac-deger-kaybi")))

def tool(c):
    slug, n, _, _, yontem, alan, not_ = c
    return (f'<div class="tool"><p class="lead">{yontem}</p><form class="wa wf" data-calc="{slug}">{alan}<button class="btn fill" type="submit">Hesapla</button></form>'
            f'<div class="res" hidden aria-live="polite"></div><p class="note" style="margin-top:1rem">{not_}</p><p class="note">Bu hesaplama genel bilgilendirme amaçlıdır; hukuki görüş niteliği taşımaz.</p></div>')

JS = r"""<script>
(function(){
var f=document.querySelector('form[data-calc]');if(!f)return;var r=f.nextElementSibling;
var TAVAN=[['2026-01-01','2026-06-30',64948.77],['2026-07-01','2026-12-31',73729.87]];
var ORAN=[['2006-01-01',9],['2024-06-01',24],['2026-07-31',31]],DV=0.00759,GUN=864e5;
var tl=function(n){return n.toLocaleString('tr-TR',{minimumFractionDigits:2,maximumFractionDigits:2})+' TL'};
function span(a,b){var y=b.getUTCFullYear()-a.getUTCFullYear(),m=b.getUTCMonth()-a.getUTCMonth(),d=b.getUTCDate()-a.getUTCDate();
 if(d<0){m--;d+=new Date(Date.UTC(b.getUTCFullYear(),b.getUTCMonth(),0)).getUTCDate()}if(m<0){y--;m+=12}return[y,m,Math.max(d,0)]}
function tek(label,tutar){return[[['Brüt '+label,tl(tutar)],['Damga vergisi (binde 7,59)','-'+tl(tutar*DV)],['Gelir vergisi ve SGK primi öncesi tutar',tl(tutar*(1-DV))]],'Gelir vergisi ve SGK primi ayrıca kesilir.']}
var C={
'kidem-tazminati':function(v){var a=new Date(v.giris),b=new Date(v.cikis),brut=+v.brut;if(!(b>a))return'Çıkış tarihi, giriş tarihinden sonra olmalıdır.';
 var s=span(a,b),yil=s[0]+s[1]/12+s[2]/365,ay=s[0]*12+s[1],not='',tavan=+v.tavan;
 if(!(tavan>0))TAVAN.forEach(function(t){if(v.cikis>=t[0]&&v.cikis<=t[1])tavan=t[2]});
 if(!(tavan>0))not='Bu çıkış tarihi için tavan girilmediğinden tavan uygulanmadı.';
 var esas=tavan>0?Math.min(brut,tavan):brut,k=s[0]<1?0:esas*yil,gun=ay<6?14:ay<18?28:ay<36?42:56,ih=brut/30*gun,kn=k*(1-DV),in_=ih*(1-v.gv/100-DV);
 if(s[0]<1)not+=' Bir yıldan az çalışmada kıdem tazminatı doğmaz.';
 return[[['Çalışma süresi',s[0]+' yıl '+s[1]+' ay '+s[2]+' gün'],['Kıdeme esas aylık ücret',tl(esas)],['Brüt kıdem tazminatı',tl(k)],['Net kıdem tazminatı',tl(kn)],['İhbar süresi',gun/7+' hafta ('+gun+' gün)'],['Brüt ihbar tazminatı',tl(ih)],['Net ihbar tazminatı',tl(in_)],['Net toplam',tl(kn+in_)]],not]},
'fazla-mesai-ucreti':function(v){var s=v.brut/225;return tek('fazla mesai ücreti',s*1.5*v.saat+s*1.25*(+v.fsc||0))},
'yillik-izin-ucreti':function(v){return tek('izin ücreti',v.brut/30*v.gun)},
'hafta-tatili-ucreti':function(v){return tek('hafta tatili ücreti',v.brut/30*1.5*v.gun)},
'genel-tatil-ucreti':function(v){return tek('genel tatil ücreti',v.brut/30*v.gun)},
'faiz':function(v){var a=Date.parse(v.bas),b=Date.parse(v.bit),ana=+v.ana,oz=v.oran!=='',top=0,rows=[];if(!(b>a))return'Bitiş tarihi, başlangıç tarihinden sonra olmalıdır.';
 if(!oz&&v.bas<ORAN[0][0])return'Kanuni faiz hesabı 01.01.2006 ve sonrası içindir.';
 (oz?[[v.bas,+v.oran]]:ORAN).forEach(function(o,i,l){var x=Math.max(a,Date.parse(o[0])),y=Math.min(b,l[i+1]?Date.parse(l[i+1][0]):b);if(y>x){var g=Math.round((y-x)/GUN),t=ana*o[1]/100*g/365;top+=t;rows.push(['%'+o[1]+' ('+g+' gün)',tl(t)])}});
 return[rows.concat([['Toplam faiz',tl(top)],['Ana para + faiz',tl(ana+top)]]),'']},
'arac-deger-kaybi':function(v){var km=+v.km,r=+v.rayic,k=[[15e3,.9],[3e4,.8],[45e3,.6],[6e4,.4],[75e3,.3],[15e4,.2],[1/0,.1]].filter(function(x){return km<x[0]})[0][1],rows=[],top=0,s=function(n){return n.toLocaleString('tr-TR',{minimumFractionDigits:2})};
 Object.keys(v).forEach(function(n){var o=+v[n];if(n.indexOf('p_')||!o)return;var t=r*o/100;top+=t;var e=f.elements[n];rows.push([e.parentNode.firstChild.textContent+' – '+e.options[e.selectedIndex].text+' (%'+o.toLocaleString('tr-TR')+')',tl(t)])});
 if(!top)return'En az bir parça için yapılan işlemi seçin.';
 var son=Math.min(top*k*v.gecmis,r*.35)*(1-v.kusur/100);
 return[rows.concat([['Parça toplamı',tl(top)],['Kilometre katsayısı',s(k)],['Geçmiş hasar katsayısı',s(+v.gecmis)],['Karşı tarafın kusur oranı','%'+(100-v.kusur)],['Tahmini değer kaybı',tl(son)]]),'']},
'dava-harci':function(v){var d=+v.deger,bv=+v.mah,karar=Math.max(d*0.06831,732),pesin=d*0.06831/4;
 return[[['Başvurma harcı',tl(bv)],['Peşin nispi harç (1/4)',tl(pesin)],['Toplam nispi karar harcı',tl(karar)],['Karar sonunda kalan harç',tl(karar-pesin)],['Dava açarken ödenecek harç',tl(bv+pesin)]],'']}};
// tutarlar yazılırken 1.234.567,89 biçiminde ayrılır
var bicim=function(s){var p=s.replace(/[^\d,]/g,'').split(','),t=p[0].replace(/\B(?=(\d{3})+(?!\d))/g,'.');return p.length>1?t+','+p.slice(1).join('').slice(0,2):t};
f.addEventListener('input',function(e){var i=e.target;if(!i.hasAttribute('data-tl'))return;var v=i.value,c=i.selectionStart;
 if(e.data==='.')v=v.slice(0,c-1)+','+v.slice(c);else if(/^\d+\.\d{1,2}$/.test(v)&&e.inputType==='insertFromPaste')v=v.replace('.',',');
 var n=v.slice(0,c).replace(/[^\d,]/g,'').length;i.value=bicim(v);
 for(c=0;n>0&&c<i.value.length;c++)if(i.value[c]!=='.')n--;i.setSelectionRange(c,c)});
f.addEventListener('submit',function(e){e.preventDefault();var d=Object.fromEntries(new FormData(f));
 f.querySelectorAll('[data-tl]').forEach(function(i){d[i.name]=i.value.replace(/\./g,'').replace(',','.')});var o=C[f.dataset.calc](d);r.hidden=false;
 if(typeof o==='string'){r.innerHTML='<p>'+o+'</p>';return}
 r.innerHTML='<dl>'+o[0].map(function(x,i){return'<div'+(i===o[0].length-1?' class="tot"':'')+'><dt>'+x[0]+'</dt><dd>'+x[1]+'</dd></div>'}).join('')+'</dl><p>'+o[1]+'</p>'});
})();
</script>"""

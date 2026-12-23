# -*- coding: utf-8 -*-
SITE = "https://babayigithukuk.com.tr"
NAME = "Babayiğit Hukuk ve Danışmanlık"
TEL, TEL_INTL, WA = "0551 244 34 35", "+905512443435", "905512443435"
MAIL = "info@babayigithukuk.com.tr"
ADDR = "Cevizli Mah. Nursanlar Plaza-3 No: 52, Kartal / İstanbul"
HOURS = "Hafta içi 09.00 – 18.00, Cumartesi 10.00 – 17.00, Pazar kapalı"
DATE = "2026-12-23"

# slug, ad, ikon, kart/özet, meta title, bloklar [(h2, p)]
AREAS = [
 ("sigorta-hukuku","Sigorta hukuku","i-sigorta","Trafik ve kasko tazminatları, DASK ve hayat sigortası uyuşmazlıkları, itiraz ve tahkim başvuruları.",
  "Sigorta Hukuku Avukatlığı","Trafik ve kasko tazminatı, DASK, hayat ve sağlık sigortası uyuşmazlıkları ile sigorta tahkim başvurularında hukuki destek ve dava takibi.",
  [('Trafik kazası tazminatı', 'Yaralanma, ölüm ve araç hasarında doğan zararlarınızı karşı tarafın trafik sigortasından isteyebilirsiniz. Tedavi gideri, iş gücü kaybı, destekten yoksun kalma ve değer kaybı bunların başında gelir.'), ('Kasko uyuşmazlıkları', 'Hasarınız reddedildiyse ya da eksik ödendiyse poliçe şartlarını ve ekspertiz raporunu birlikte inceleriz.'), ('DASK ve konut sigortası', 'Deprem, yangın veya su hasarında belirlenen bedel gerçek zararı karşılamıyorsa itiraz yolunu planlarız.'), ('Hayat, sağlık ve ferdi kaza', 'Sigorta şirketi ödemeyi reddettiğinde ret gerekçesinin poliçeye ve beyan yükümlülüğüne uygun olup olmadığına bakarız.')]),
 ("ceza-hukuku","Ceza hukuku","i-ceza","Soruşturma ve kovuşturma süreçlerinde savunma, müşteki vekilliği ve tutuklama itirazları.",
  "Ceza Hukuku Avukatlığı","Soruşturma, kovuşturma, tutuklamaya itiraz ve müşteki vekilliği alanlarında ceza hukuku danışmanlığı ve dava takibi.",
  [('Gözaltı ve ifade', 'Gözaltındaki kişinin susma ve avukat yardımından yararlanma hakkı vardır. İfade vermeden önce bir avukatla görüşmek savunmayı sağlam kurar.'), ('Soruşturma ve dava', 'Dosyayı ve delilleri inceler, savunmayı hazırlar, tanık ve delil taleplerini sunar, duruşmalarda sizi temsil ederiz.'), ('Tutuklamaya itiraz ve kanun yolları', 'Tutuklama kararına karşı süresi içinde itiraz eder, hükümden sonra istinaf ve temyiz yollarını takip ederiz.'), ('Mağdur ve müşteki vekilliği', 'Suçtan zarar gördüyseniz haklarınızı takip ederiz. Şikâyete bağlı suçlarda süre, öğrenme tarihinden itibaren altı aydır.')]),
 ("aile-hukuku","Aile ve miras hukuku","i-aile","Boşanma, velayet, nafaka ve mal rejimi uyuşmazlıklarında hassas ve çözüm odaklı takip.",
  "Aile ve Miras Hukuku Avukatlığı","Boşanma, velayet, nafaka, mal paylaşımı ve aile içi şiddete karşı koruma tedbirleri konusunda aile ve miras hukuku danışmanlığı ve dava takibi.",
  [('Boşanma', 'Evlilik en az bir yıl sürmüş ve eşler sonuçlarda anlaşmışsa anlaşmalı boşanma mümkündür. Anlaşma yoksa çekişmeli davayı delilleriyle yürütürüz.'), ('Velayet ve nafaka', 'Velayette ölçüt çocuğun üstün yararıdır. Tedbir, iştirak ve yoksulluk nafakası ayrı şartlara bağlıdır.'), ('Mal paylaşımı', 'Evlilik içinde edinilen mallar için katılma alacağı ve değer artış payı taleplerini belgelere dayanarak hazırlarız.'), ('Şiddete karşı koruma', 'Şiddet ya da tehdit varsa koruma ve uzaklaştırma tedbiri için hızla başvururuz.')]),
 ("is-hukuku","İş ve sosyal güvenlik hukuku","i-is","İşe iade, kıdem ve ihbar tazminatı, iş sözleşmeleri ile işveren tarafı danışmanlığı.",
  "İş ve Sosyal Güvenlik Hukuku Avukatlığı","İşe iade, kıdem ve ihbar tazminatı, iş kazası ve işveren danışmanlığı alanlarında iş ve sosyal güvenlik hukuku desteği ve dava takibi.",
  [('İşe iade', 'Koşulları oluşan işçi geçersiz fesihte işe iade isteyebilir. Fesih bildiriminden itibaren bir ay içinde arabulucuya başvurulmalıdır.'), ('Tazminat ve alacaklar', 'Kıdem ve ihbar tazminatı, fazla mesai ve yıllık izin ücreti gibi alacakları hesaplar ve talep ederiz.'), ('İş kazası ve meslek hastalığı', 'Bildirim, kusur tespiti ile maddi ve manevi tazminat süreçlerini takip ederiz.'), ('İşveren danışmanlığı', 'Sözleşme, disiplin ve fesih süreçlerini hukuka uygun yürüterek dava riskini azaltırız.')]),
 ("gayrimenkul-ve-miras-hukuku","Gayrimenkul ve miras hukuku","i-ev","Tapu, kira, ortaklığın giderilmesi, tahliye ile miras paylaşımı ve tenkis davaları.",
  "Gayrimenkul ve Miras Hukuku Avukatlığı","Tapu, kira ve tahliye, ortaklığın giderilmesi, kentsel dönüşüm ve miras paylaşımı davalarında hukuki danışmanlık ve dava takibi.",
  [('Tapu uyuşmazlıkları', 'Tapu iptali ve tescil ile satış vaadinden doğan davalarda kayıtları, imar durumunu ve ödemeleri inceleriz.'), ('Kira ve tahliye', 'Kira tespiti, artış ve tahliye taleplerinde sözleşme maddelerini ve süreleri değerlendiririz.'), ('Ortaklığın giderilmesi ve dönüşüm', 'Paydaşlar anlaşamadığında paylaşım ya da satış yolunu, kentsel dönüşümde sözleşme koşullarını ele alırız.'), ('Miras', 'Mirasçılık belgesi, paylaşım, tenkis ve mirasın reddi işlemlerini yürütürüz. Ret süresi kural olarak üç aydır.')]),
 ("ticaret-ve-sozlesmeler-hukuku","Ticaret ve sözleşme hukuku","i-sozlesme","Şirket kuruluşu, ticari sözleşmelerin hazırlanması, alacak takibi ve icra işlemleri.",
  "Ticaret ve Sözleşme Hukuku Avukatlığı","Şirket kuruluşu, ticari sözleşmeler, alacak takibi, icra ve çek senet uyuşmazlıklarında hukuki danışmanlık ve dava takibi.",
  [('Şirket kuruluşu ve ortaklık', 'Şirket türünü seçer, esas sözleşmeyi ve ortaklık ilişkilerini uyuşmazlık çıkmayacak biçimde kurarız.'), ('Ticari sözleşmeler', 'Satış, hizmet, bayilik ve kira sözleşmelerini hazırlar, karşı taraftan gelen taslakları inceleriz.'), ('Alacak ve icra takibi', 'İlamlı ve ilamsız icra yollarını yürütürüz. Ödeme emrine itiraz süresi kural olarak yedi gündür.'), ('Çek ve senet', 'Şekil şartlarını ve süreleri kontrol eder, takip ile davayı birlikte yürütürüz.')]),
]

# slug, ad, ikon, özet, giriş, [(h2,p)], kapanış cümlesi eklensin mi
D = lambda s,n,i,d,intro,b,close=True: dict(slug=s,name=n,icon=i,desc=d,intro=intro,blocks=b,close=close)
DISTRICTS = [
 D("pendik-avukat","Pendik","i-sehir","Pendik ve çevresinde ceza, aile, iş ve gayrimenkul hukuku alanlarında hukuki danışmanlık ve dava takibi hizmeti.",
   None,[("Pendik’te avukat desteği neden önemli?","Hukuki sorunlar çoğu zaman bir sözleşmeyi imzalamadan, bir ifadeye gitmeden ya da bir dava açmadan önce başlar. Erken aşamada alınan hukuki destek, haklarınızın korunmasını sağlar ve gereksiz zaman ile maliyet kaybını önler."),
   ("Hukuki danışmanlık","Büromuz; kira ve satış sözleşmeleri, iş sözleşmeleri, ticari sözleşmeler ve miras planlaması gibi konularda önleyici hukuki danışmanlık verir. Amaç, uyuşmazlık çıkmadan riskleri görmek ve doğru adımı birlikte belirlemektir."),
   ("Dava takibi","Uyuşmazlık kaçınılmaz olduğunda dava ve icra süreçlerini baştan sona takip ederiz: dilekçelerin hazırlanması, delillerin toplanması, duruşmalara katılım ve karar sonrası işlemler. Her aşamada sizi açık ve düzenli biçimde bilgilendiririz."),
   ("Hizmet verdiğimiz alanlar","Ceza hukuku, aile ve miras hukuku, iş ve sosyal güvenlik hukuku, gayrimenkul ve miras hukuku ile ticaret ve sözleşme hukuku alanlarında Pendik ve Kartal başta olmak üzere İstanbul’un Anadolu Yakası’ndaki müvekkillerimize hizmet veriyoruz."),
   ("İlk görüşmede neler olur?","Durumunuzu dinler, elinizdeki belgeleri inceler, olası hukuki yolları ve tahmini süreci anlatırız. Ücret ve çalışma çerçevesi yazılı olarak netleştirilir.")],False),
 D("kartal-avukat","Kartal","i-sehir","Kartal’da ceza, aile ve gayrimenkul hukuku alanlarında hukuki danışmanlık ve dava takibi.",
   "Büromuz Kartal Cevizli’de hizmet veriyor. İlçede ceza, aile ve gayrimenkul davaları en sık takip ettiğimiz dosyalar arasında.",
   [("Ceza, aile ve miras hukuku","Gözaltı ve ifade aşamasında avukat desteği, boşanma ve velayet davalarında süreç yönetimi."),("Gayrimenkul hukuku","Tapu işlemleri, kira ve kentsel dönüşüm sözleşmelerinde danışmanlık ve dava takibi.")]),
 D("kadikoy-avukat","Kadıköy","i-ev","Kadıköy’de kira, tahliye, aile ve miras hukuku başta olmak üzere hukuki danışmanlık ve dava takibi.",
   "Kadıköy, kiracı ve ev sahibi sayısının çok yüksek olduğu bir ilçe. Bu yüzden kira uyuşmazlıkları en sık karşılaşılan hukuki konulardan biridir.",
   [("Kira ve tahliye uyuşmazlıkları","Kira artışı, kira bedelinin tespiti ve tahliye davalarında sözleşme maddelerinin ve sürelerin doğru okunması sonucu belirler. İhtar ve ihtarname sürelerine dikkat etmek gerekir."),("Aile ve miras hukuku","Boşanma, velayet ve nafaka davalarında da müvekkillerimize destek veriyoruz.")]),
 D("uskudar-avukat","Üsküdar","i-ev","Üsküdar’da miras, tapu ve kat mülkiyeti uyuşmazlıklarında hukuki danışmanlık ve dava takibi.",
   "Üsküdar’da eski yapılar ve köklü aile mülkleri nedeniyle miras ve tapu konuları sık gündeme gelir.",
   [("Miras ve tapu","Mirasçılık belgesinin alınması, paylaşım ve tenkis davaları ile tapu iptal ve tescil davaları için belgelerin eksiksiz toplanması gerekir."),("Kat mülkiyeti","Apartman yönetimi, aidat ve ortak alan uyuşmazlıklarında kat malikleri kuruluna ve yönetime hukuki destek veriyoruz.")]),
 D("atasehir-avukat","Ataşehir","i-is","Ataşehir’de şirketler ve çalışanlar için ticaret hukuku ile iş ve sosyal güvenlik hukuku danışmanlığı ile dava takibi.",
   "Ataşehir, çok sayıda şirketin ve çalışanın bulunduğu bir iş merkezi. Bu yüzden ticaret hukuku ile iş ve sosyal güvenlik hukuku öne çıkıyor.",
   [("Şirketler için","Şirket kuruluşu, ortaklık sözleşmeleri ve ticari sözleşmelerin hazırlanması konusunda önleyici danışmanlık veriyoruz."),("Çalışanlar için","İşe iade, kıdem ve ihbar tazminatı davalarında süreler çok kısadır; fesihten sonra gecikmeden hukuki destek almak önemlidir.")]),
 D("maltepe-avukat","Maltepe","i-ev","Maltepe’de kentsel dönüşüm ve kat karşılığı inşaat sözleşmelerinde hukuki danışmanlık ve dava takibi.",
   "Maltepe’de kentsel dönüşüm projeleri çok sayıda ev sahibini ilgilendiriyor.",
   [("Kat karşılığı sözleşmeler","Bu sözleşmeler gayrimenkul devri içerdiği için resmi şekilde yapılmalıdır. İmzadan önce teslim tarihi, ceza maddeleri ve daire dağılımı hukuki olarak incelenmelidir."),("Gecikme ve ayıp","Teslim gecikmesi veya ayıplı teslimde müteahhitten tazminat talep edilebilir; delillerin korunması bu süreçte önemlidir.")]),
 D("tuzla-avukat","Tuzla","i-is","Tuzla’da iş kazası, işçilik alacakları ve işveren danışmanlığı alanlarında hukuki destek ve dava takibi.",
   "Tuzla’da sanayi ve tersane gibi alanlarda çok sayıda kişi çalışıyor, bu yüzden iş ve sosyal güvenlik hukuku önem kazanıyor.",
   [("İş kazası ve meslek hastalığı","İş kazası sonrası SGK bildirimi, işverenin kusuru ve maddi ve manevi tazminat konularında hukuki yol haritası çıkarıyoruz."),("İşveren danışmanlığı","İş sözleşmeleri, disiplin ve fesih süreçlerinin hukuka uygun yürütülmesi konusunda destek veriyoruz.")]),
 D("umraniye-avukat","Ümraniye","i-sozlesme","Ümraniye’de alacak, icra takibi ve ticari uyuşmazlıklarda hukuki danışmanlık ve dava takibi.",
   "Ümraniye’de esnaf ve şirketlerin yoğun olduğu bir ticari hayat var. Alacak tahsili ve icra konuları öne çıkıyor.",
   [("İcra takibi","Ödeme emrine itiraz süresi çok kısadır (yedi gün). Bu süre kaçırılırsa borç kesinleşebilir."),("Alacak ve sözleşme","Çek, senet ve ticari sözleşmelerden doğan alacaklarda delillerin düzenli tutulması dava sürecini hızlandırır.")]),
 D("cekmekoy-avukat","Çekmeköy","i-ev","Çekmeköy’de konut alım satımı, tapu işlemleri ve proje gecikmeleri için hukuki danışmanlık ve dava takibi.",
   "Çekmeköy’de yeni konut projeleri nedeniyle alım satım ve tapu konuları çok gündemde.",
   [("Satın almadan önce","Tapu kaydının, imar durumunun ve satış vaadi sözleşmesinin kontrol edilmesi sonradan çıkabilecek sorunları önler."),("Gecikme ve ayıp","Konutun geç teslim edilmesi ya da ayıplı çıkması hâlinde tazminat ve bedel iadesi talep edilebilir.")]),
 D("sancaktepe-avukat","Sancaktepe","i-ev","Sancaktepe’de hisseli tapu, ortaklığın giderilmesi ve miras uyuşmazlıklarında hukuki danışmanlık ve dava takibi.",
   "Hisseli tapular birden fazla kişiyi ilgilendirir ve uyuşmazlık çıkması kolaydır.",
   [("Ortaklığın giderilmesi","Paydaşlar mülkün satışı veya paylaşımı üzerinde anlaşamazsa mahkemeden ortaklığın giderilmesi talep edilebilir."),("Miras","Mirasçılık belgesi ve miras paylaşımı sırasında belgelerin hazırlanması süreci hızlandırır.")]),
 D("sultanbeyli-avukat","Sultanbeyli","i-aile","Sultanbeyli’de aile ve miras hukuku, alacak ve tüketici uyuşmazlıklarında hukuki danışmanlık ve dava takibi.",
   "Sultanbeyli’de hukuki konular çoğunlukla ailevi ve günlük hayatla ilgilidir.",
   [("Aile ve miras hukuku","Boşanma, velayet ve nafaka davalarında çocuğun üstün yararı gözetilir. Süreç ve haklar hakkında açık bilgi veriyoruz."),("Tüketici ve alacak","Ayıplı ürün, hizmet sözleşmeleri ve borç alacak uyuşmazlıklarında başvuru yolları ve süreler anlatılır.")]),
 D("beykoz-avukat","Beykoz","i-ev","Beykoz’da imar, kamulaştırma ve gayrimenkul uyuşmazlıklarında hukuki danışmanlık ve dava takibi.",
   "Beykoz’un orman ve Boğaz çevresindeki arazileri imar ve kamulaştırma konularını gündeme getirir.",
   [("Kamulaştırma","Kamulaştırma kararında bedelin düşük belirlendiğini düşünenler bedel tespiti ve artırım davası açabilir."),("İmar ve tapu","Arsa alımı öncesinde imar durumunun ve tapu kaydının kontrol edilmesi önemlidir.")]),
 D("sile-avukat","Şile","i-ev","Şile’de tarla, arsa, yazlık ve kadastro uyuşmazlıklarında hukuki danışmanlık ve dava takibi.",
   "Şile’de tarla, arsa ve yazlık alım satımı sık yapılır, bu yüzden sınır ve tapu uyuşmazlıkları görülür.",
   [("Kadastro ve sınır","Komşu parsel sınırı ve kadastro tespiti itirazlarında süre ve delil önemlidir."),("Yazlık alım satımı","Satıştan önce tapu, imar ve iskân durumunu kontrol etmek sonradan doğabilecek uyuşmazlıkları önler.")]),
 D("adalar-avukat","Adalar","i-sehir","Adalar’da yazlık mülkiyeti, kira ve miras konularında vekâletname ile uzaktan hukuki danışmanlık ve dava takibi.",
   "Adalar’da yazlık ev sahipleri ve kiracılar için mülkiyet ve kira konuları önemlidir.",
   [("Vekâletname ile takip","Adaya gidip gelmek zor olduğunda noterden verilecek vekâletname ile dava ve işlemler müvekkil adına yürütülebilir."),("Miras ve kira","Ada evlerinin paylaşımı ve kiralanmasında sözleşme ve tapu belgelerinin düzgün hazırlanması gerekir.")]),
 D("istanbul-avrupa-avukat","İstanbul Avrupa","i-sehir","İstanbul Avrupa Yakası’nın tüm ilçelerinde sigorta, ceza, aile, iş, gayrimenkul ve ticaret hukuku alanlarında danışmanlık ve dava takibi.",
   None,[])
]

# Hizmet sayfası: giriş cümlesi, süreç adımları, görüşmeye getirilecek belgeler
SVC = {
 'sigorta-hukuku': ('Sigorta şirketi ödemeyi reddettiğinde ya da eksik ödediğinde haklarınızı belirler, süreci başvurudan sonuca kadar takip ederiz.', [('Belgeleri inceleriz', 'Poliçenizi, raporları ve şirketle yazışmalarınızı okur, talep edilebilecek kalemleri belirleriz.'), ('Şirkete yazılı başvururuz', 'Uyuşmazlığın ilk adımı sigorta şirketine yapılan yazılı başvurudur.'), ('Tahkim veya dava', 'Ret, eksik ödeme ya da cevapsızlık hâlinde Sigorta Tahkim Komisyonu’na veya mahkemeye başvururuz.')], ['Sigorta poliçesi', 'Kaza tespit tutanağı veya olay raporu', 'Ekspertiz raporu ve hasar fotoğrafları', 'Sağlık raporları ve tedavi belgeleri', 'Sigorta şirketine başvurunuz ve gelen cevap']),
 'ceza-hukuku': ('Hakkınızda soruşturma açıldığında ya da bir suçtan zarar gördüğünüzde, ilk ifadeden kararın kesinleşmesine kadar yanınızda oluruz.', [('Durumu dinleriz', 'Olayı ve dosyanın aşamasını konuşur, acil yapılması gerekenleri belirleriz.'), ('Dosyayı inceleriz', 'Tutanakları ve delilleri değerlendirip savunma ya da şikâyet yolunu planlarız.'), ('Süreci takip ederiz', 'İfade, duruşma ve kanun yolu aşamalarında sizi bilgilendirerek temsil ederiz.')], ['Kimlik belgesi', 'Çağrı kâğıdı, tebligat veya iddianame', 'Tutanak ve raporlar', 'Mesaj, fotoğraf, kayıt gibi deliller', 'Olayı tarih sırasıyla anlatan kısa bir not']),
 'aile-hukuku': ('Boşanma ve velayet gibi hassas konularda sizi ve çocuklarınızı koruyan, açık ve sakin bir yol izleriz.', [('Gizlilik içinde dinleriz', 'Durumunuzu ve beklentinizi konuşur, seçenekleri açıkça anlatırız.'), ('Protokol veya dava', 'Anlaşma mümkünse protokolü hazırlar, değilse davayı açar veya savunmayı kurarız.'), ('Kararı uygularız', 'Nafaka, velayet ve mal paylaşımı kararlarının uygulanmasını takip ederiz.')], ['Kimlik ve nüfus kayıt örneği', 'Evlilik tarihi ve çocuklara ilişkin bilgiler', 'Gelir ve gider belgeleri', 'Tapu, araç ruhsatı ve banka kayıtları', 'Varsa mesaj, fotoğraf ve sağlık raporu']),
 'is-hukuku': ('İşten çıkarma, ödenmeyen alacak ya da iş kazası sonrasında işçinin de işverenin de haklarını netleştiririz.', [('Kayıtları inceleriz', 'Çalışma süresini, ücreti ve fesih şeklini belgelerden değerlendiririz.'), ('Arabuluculuk', 'İşçilik alacağı ve işe iade taleplerinde dava öncesi arabuluculuk zorunludur; görüşmede sizi temsil ederiz.'), ('Dava', 'Anlaşma sağlanamazsa iş mahkemesinde davayı açar ve takip ederiz.')], ['İş sözleşmesi', 'Ücret bordroları ve banka kayıtları', 'SGK hizmet dökümü', 'Fesih bildirimi ve yazışmalar', 'İş kazasında rapor ve tutanaklar']),
 'gayrimenkul-ve-miras-hukuku': ('Tapu, kira ve miras uyuşmazlıklarında kayıtları inceleyip mülkünüzü ve payınızı koruyacak yolu belirleriz.', [('Kayıtları toplarız', 'Tapu, nüfus ve sözleşme kayıtlarını inceleyip süreleri kontrol ederiz.'), ('Uzlaşma yolunu deneriz', 'Uyuşmazlığın türüne göre ihtar ve arabuluculuk aşamalarını yürütürüz.'), ('Dava ve tescil', 'Gerekirse davayı açar, kararın tapuya işlenmesine kadar takip ederiz.')], ['Tapu senedi veya tapu kaydı', 'Kira ya da satış sözleşmesi', 'Ödeme dekontları', 'İhtarname ve tebligatlar', 'Mirasta veraset ilamı ve ölüm belgesi']),
 'ticaret-ve-sozlesmeler-hukuku': ('Sözleşmeyi imzalamadan önce riskleri gösterir, alacağınız ödenmediğinde tahsil sürecini yürütürüz.', [('İhtiyacı belirleriz', 'İşinizi, sözleşmeyi ve alacağın dayanağını inceleriz.'), ('Hazırlık ve müzakere', 'Sözleşmeyi ya da ihtarı hazırlar; birçok ticari davada zorunlu olan arabuluculuğu yürütürüz.'), ('Takip ve dava', 'Anlaşma olmazsa icra takibi veya davayla süreci sürdürürüz.')], ['Sözleşmeler ve sipariş yazışmaları', 'Fatura, irsaliye ve cari hesap dökümü', 'Çek veya senet', 'Ticaret sicil gazetesi ve imza sirküleri', 'Gönderilen ihtarlar']),
}

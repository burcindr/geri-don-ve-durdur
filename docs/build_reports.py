# -*- coding: utf-8 -*-
"""Bitirme raporları. Siyah, beyaz, limon yeşili."""

from pathlib import Path

from reportlab.lib.colors import Color, black, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import HRFlowable, Image, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

pdfmetrics.registerFont(TTFont("Arial", r"C:\Windows\Fonts\arial.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Bold", r"C:\Windows\Fonts\arialbd.ttf"))

LEMON = Color(0.78, 0.90, 0.05)
DOCS = Path(__file__).resolve().parent

TITLE = ParagraphStyle("T", fontName="Arial-Bold", fontSize=15, leading=18, textColor=black, spaceAfter=2)
SUB = ParagraphStyle("S", fontName="Arial", fontSize=9, leading=12, textColor=black, spaceAfter=6)
H = ParagraphStyle("H", fontName="Arial-Bold", fontSize=11, leading=14, textColor=black, spaceBefore=8, spaceAfter=3)
B = ParagraphStyle("B", fontName="Arial", fontSize=9.5, leading=12.6, textColor=black, spaceAfter=6)
C = ParagraphStyle("C", fontName="Arial", fontSize=8, leading=10.4, textColor=black)
CH = ParagraphStyle("CH", fontName="Arial-Bold", fontSize=8, leading=10.4, textColor=black)


def P(text, style=B):
    return Paragraph(text, style)


def rule():
    return HRFlowable(width="100%", thickness=3, color=LEMON, spaceAfter=8)


def table(rows, widths):
    data = [[Paragraph(cell, CH if i == 0 else C) for cell in row] for i, row in enumerate(rows)]
    item = Table(data, colWidths=widths, repeatRows=1)
    item.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), LEMON),
        ("GRID", (0, 0), (-1, -1), 0.4, black),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("BACKGROUND", (0, 1), (-1, -1), white),
    ]))
    return item


def build(name, title, story):
    path = DOCS / name
    doc = SimpleDocTemplate(
        str(path), pagesize=A4,
        leftMargin=18 * mm, rightMargin=18 * mm, topMargin=15 * mm, bottomMargin=15 * mm,
        title=title, author="Bitirme projesi",
    )
    doc.build(story)
    print(path)


def gun1():
    build("Gun1_Olay_Analiz_Raporu.pdf", "Gün 1 Olay Analizi", [
        P("Gün 1 — Olay analiz raporu", TITLE),
        P("Geri Dön ve Durdur · Colonial Pipeline · Mayıs 2021", SUB),
        rule(),
        P("1. Künye", H),
        table([
            ["Alan", "Kayıt"],
            ["Ad soyad", "Burçin DURMUŞOĞLU"],
            ["Seçilen olay", "Colonial Pipeline fidye yazılımı olayı. ABD, 2021."],
            ["İlgili zafiyet", "Tek bir CVE yok. Eski VPN hesabı ve çok faktörlü doğrulama eksikliği."],
        ], [52 * mm, 122 * mm]),
        P("2. Olay zaman çizelgesi", H),
        P("<b>İlk erişim.</b> Mandiant, en erken izi 29 Nisan 2021 olarak yazdı. Saldırgan, eski bir VPN profiline bir çalışanın kullanıcı adı ve parolasıyla girdi. Bu profil tek kullanımlık kod istemiyordu. Şirket CEO’su Joseph Blount, 8 Haziran 2021’de Senato’da bu VPN’in tek faktörlü olduğunu söyledi. Parolanın nasıl ele geçtiği o gün hâlâ araştırılıyordu. Parolanın basit olduğu söylenmedi. Blount, parolanın karmaşık olduğunu belirtti."),
        P("<b>Sistemde ne oldu.</b> DarkSide grubu şirketin BT sistemlerini şifreledi. Boru hattının kontrol ağına yayılma riski nedeniyle şirket işletmeyi durdurdu. Fidye yazılımının kendisi bu projede çalıştırılmadı. Yönerge bu aşamanın yalnızca senaryo olarak anlatılmasını istiyor."),
        P("<b>Nasıl fark edildi.</b> 7 Mayıs 2021’de saat 05:00’ten hemen önce bir çalışan fidye notunu gördü. 05:55 civarında kapatma başladı. 06:10’da 5.500 millik hattın tamamının durduğu doğrulandı. Hatlar 12 Mayıs akşamı yeniden devreye alınmaya başlandı. Şirket olayı kendi ekipleriyle ve sonra Mandiant ile inceledi."),
        P("3. ATT&amp;CK haritası", H),
        table([
            ["Taktik", "Teknik", "Bu olaydaki karşılığı"],
            ["Initial Access", "T1133 External Remote Services", "Eski VPN üzerinden uzaktan giriş. İkinci doğrulama yoktu."],
            ["Initial Access", "T1078 Valid Accounts", "Giriş, geçerli bir kullanıcı adı ve parolayla yapıldı. Yeni bir hesap açıldığı kamuya yazılmadı."],
            ["Credential Access", "T1110 Brute Force", "Parolanın deneme yanılma ile mi alındığı kamuya net yazılmadı. Laboratuvar bu ihtimali ayrıca denedi."],
            ["Impact", "T1486 Data Encrypted for Impact", "BT sistemleri şifrelendi. Bu adım laboratuvarda çalıştırılmadı."],
            ["Impact", "T1489 Service Stop", "Şirket, yayılmayı kesmek için boru hattını durdurdu. Bu karar şirketin kendi kararıydı."],
        ], [32 * mm, 52 * mm, 90 * mm]),
        Spacer(1, 6),
        P("4. Tespit fırsatları", H),
        P("İz, uzaktan giriş kaydındadır. Başarısız denemeler, başarılı giriş, kaynak adres, saat ve hesabın son kullanımı bu kayıtta durur. Colonial’ın kendi VPN kaydı yayımlanmadı. Araç, laboratuvardaki SSH kaydına bakacak. SSH burada eski VPN’in yerine geçer: parola var, ikinci adım yok."),
        P("Araç tek bir kurala yaslanmayacak. Yalnızca peş peşe hatalı girişe bakılırsa, çalıntı parolayla tek seferde giren kişi kaçabilir. Bu yüzden yeni kaynak adres, alışılmadık saat ve uzun süredir kullanılmayan hesap da ayrı kural olacak."),
        P("Kaynaklar: Mandiant, Colonial Pipeline incelemesi, Haziran 2021. Joseph Blount, Senato ve Temsilciler Meclisi ifadeleri, 8-9 Haziran 2021. MITRE ATT&amp;CK T1133, T1078, T1110, T1486, T1489."),
    ])


def tasarim():
    build("Tasarim.pdf", "Araç tasarımı", [
        P("Araç tasarımı", TITLE),
        P("Gün 3 · Colonial Pipeline laboratuvarı", SUB),
        rule(),
        P("Araç neye bakıyor", H),
        P("Girdi bir SSH giriş kaydı. Canlı paket yakalama yok. Colonial olayındaki VPN kaydı elimizde olmadığı için laboratuvar SSH kaydı kullanıldı. İkisi de aynı soruyu taşır: kim, nereden, saat kaçta, başarılı mı."),
        P("Akış", H),
        P("detector.py dosyayı okur. Her satırdan zaman, kullanıcı, kaynak adres ve sonuç çıkar. Uymayan satır sayılır ve atlanır. rules.py kuralları çalıştırır. Sonuç JSON dosyasına yazılır."),
        P("log dosyası → satır okuma → kural → JSON alarm", B),
        Image(str(DOCS / "mimari.png"), width=174 * mm, height=57 * mm),
        Spacer(1, 6),
        P("Kurallar", H),
        table([
            ["Kural", "Tür", "Gerekçe"],
            ["RULE-FAIL-BURST", "eşik", "Kısa sürede çok hata, deneme yanılmaya benzer."],
            ["RULE-SLOW-BURST", "eşik", "Denemeler yavaşlatılırsa kısa pencere kaçar. v2 bunu kapatır."],
            ["RULE-FAIL-THEN-SUCCESS", "davranış", "Hatalardan sonra gelen başarı, parolanın bulunduğu ana benzer."],
            ["RULE-NEW-SOURCE", "imza", "Hesap daha önce bu adresten girmediyse kayıt düşülür."],
            ["RULE-ODD-HOUR", "davranış", "Gece girişi, normal mesai kaydından ayrılır."],
            ["RULE-DORMANT", "davranış", "Uzun süredir duran hesabın açılması ayrıca bakılır."],
        ], [48 * mm, 24 * mm, 102 * mm]),
        Spacer(1, 6),
        P("Çıktı alanları: timestamp, source, rule, attack_id, severity, evidence."),
        P("Sınır", H),
        P("Tanıdık adresten, mesai saatinde, doğru parolayla yapılan tek giriş bu kayıtta normal görünür. Araç bunu kesin ayıramaz. Bu yüzden laboratuvarın asıl eksiği ikinci doğrulamanın olmamasıdır."),
    ])


def final():
    build("Final_Rapor.pdf", "Final raporu", [
        P("Final raporu", TITLE),
        P("Geri Dön ve Durdur · Colonial Pipeline", SUB),
        rule(),
        P("Yönetici özeti", H),
        P("Mayıs 2021’de Colonial Pipeline’ın BT sistemleri fidye yazılımıyla şifrelendi. Şirket, saldırının kontrol sistemine geçmesinden çekindiği için boru hattını durdurdu. ABD’nin doğu yakasında yakıt dağıtımı aksadı. Kamuya yansıyan ilk giriş, ikinci doğrulaması olmayan eski bir VPN hesabıydı. Bu projede aynı tür giriş, kapalı bir laboratuvarda SSH ile tekrarlandı. Yazılan araç, giriş kaydındaki hatalı denemeyi, yeni adresi, gece girişini ve uzun süredir duran hesabı işaretliyor. Araç tek başına yetmez. İkinci doğrulama gerekir."),
        P("Olay analizi", H),
        P("29 Nisan 2021’de saldırgan eski VPN profiline bir çalışanın hesabıyla girdi. Profil tek kullanımlık kod istemiyordu. 7 Mayıs sabahı fidye notu görüldü. Hat yaklaşık 15 dakikada kapatıldı. 12 Mayıs akşamı yeniden başlatma başladı. Parolanın nasıl alındığı, CEO ifadesinin verildiği gün hâlâ araştırılıyordu. Bu rapor o boşluğu tahminle doldurmuyor."),
        P("Kamuya açık kayıt üç parçaya ayrılıyor. Birincisi giriş. Mandiant, saldırganın eski VPN profilini ve bir çalışanın kullanıcı adı ile parolasını kullandığını yazdı. İkincisi yayılma ve şifreleme. DarkSide BT tarafını şifreledi. Üçüncüsü iş etkisi. Şirket, kontrol ağına geçiş riski yüzünden boru hattını kendi kararıyla durdurdu. Bu üç parça birbirine karıştırılmamalı. Giriş kaydı birinci parçayı gösterir. Fidye notu ikinci parçanın sonucudur. Hattın durması üçüncü parçadır."),
        P("Joseph Blount ifadesinde iki noktayı ayırdı. VPN tek faktörlüydü. Parola ise basit değildi. Yani olay, “Colonial123” gibi bir parolanın tahmin edilmesi diye anlatılmadı. Yine de parola tek başına yetti. İkinci adım olmadığı için çalınmış bir parola, uzaktan girişi açtı. Bu ayrım tespit tarafında da önemli. Yalnızca kaba kuvvet arayan bir kural, tek başarılı girişi kaçırabilir."),
        table([
            ["Taktik", "Teknik", "Olaydaki karşılık"],
            ["Initial Access", "T1133", "Eski VPN. İkinci doğrulama yok."],
            ["Initial Access", "T1078", "Geçerli kullanıcı adı ve parola."],
            ["Credential Access", "T1110", "Parolanın nasıl alındığı kamuya net değil. Lab bu ihtimali denedi."],
            ["Impact", "T1486", "BT sistemleri şifrelendi. Labda çalıştırılmadı."],
            ["Impact", "T1489", "Şirket hattı kendi kararıyla durdurdu."],
        ], [40 * mm, 32 * mm, 102 * mm]),
        Spacer(1, 6),
        P("Laboratuvar", H),
        P("Hedef, Docker içindeki bir SSH sunucusu. Port yalnızca 127.0.0.1:22022 adresine bağlı. İkinci doğrulama yok. Kullanıcı labuser. Parola yalnızca bu laboratuvar için. lab/replay.py beş kez yanlış parola denedi, sonra doğru parolayla girdi. Betik başka bir adresi reddediyor. Gerçek fidye yazılımı kullanılmadı. Makinedeki diğer laboratuvar kaplarına dokunulmadı."),
        P("Kurulum lab/docker-compose.yml ile yapılıyor. İmaj Debian bookworm üzerine OpenSSH kuruyor. Parola ile giriş açık, root girişi kapalı. Konteyner adı colonial-lab-ssh. Bu bilgisayarda 2222 portu başka bir laboratuvar tarafından kullanıldığı için dış port 22022 seçildi. Böylece mevcut kaplar durdurulmadı."),
        P("Saldırı adımları kısa. Önce labuser ile bir kez doğru giriş yapıldı. Bu satır baseline oldu. Sonra replay beş yanlış parola ve bir doğru parola denedi. docker logs -t ile kayıt alındı. Kayıtta hatalı satırlar ve başarılı satır duruyor. Kaynak adres 172.18.0.1. Bu adres Docker’ın iç ağ geçidi. Dışarıdan bağlanan adres 127.0.0.1 idi. Rapor bunu saklamıyor, çünkü logda görünen adres budur."),
        P("Tespit aracı", H),
        P("Komut: python detector.py --input KAYIT --baseline ESKI_KAYIT --output alarm.json. Altı kural var. FAIL-BURST ve SLOW-BURST eşik kuralı. NEW-SOURCE imza kuralı. Diğerleri davranış kuralı. Alarm JSON içinde zaman, kaynak, kural, ATT&amp;CK kimliği, önem ve kanıt taşır."),
        P("Okuma şöyle işliyor. detector.py satırda bir zaman damgası, Failed veya Accepted sözcüğü, kullanıcı adı ve IPv4 adres arıyor. Damga yoksa satır atlanıyor. Bu yüzden “Connection closed” satırları alarma dönüşmüyor. Sayılan olay yalnızca parola sonucu olan satır."),
        P("FAIL-BURST, aynı kullanıcı ve aynı kaynaktan 10 dakika içinde 5 başarısız giriş görünce alarm yazar. SLOW-BURST aynı işi 120 dakikada 4 deneme için yapar. FAIL-THEN-SUCCESS, başarılı girişten önceki pencerede en az 3 hata varsa çalışır. NEW-SOURCE, baseline’da o kullanıcı için görünmeyen bir adresi işaretler. ODD-HOUR, 07:00’den önce veya 20:00’den sonra gelen başarıyı yazar. DORMANT, baseline’daki son girişin üzerinden 30 gün geçmişse çalışır."),
        P("Eşik değerleri laboratuvar için seçildi. Gerçek bir kurumda 5 deneme düşük kalabilir, ya da mesai tanımı vardiyaya göre değişir. Bu yüzden sayılar kodun başında duruyor ve README’de yazıyor. Kuralın gerekçesi, sayının kendisinden daha önemli."),
        P("Örnek alarm, canlı kayıttan:"),
        P("timestamp 2026-12-26T15:53:00Z, source 172.18.0.1, rule RULE-FAIL-THEN-SUCCESS, attack_id T1078, severity high. Kanıt: 5 failed logins for labuser from 172.18.0.1 were followed by a successful login."),
        P("Sonuçlar", H),
        table([
            ["Kayıt", "Profil", "Olay", "Alarm"],
            ["samples/attack.log", "v2", "7", "8"],
            ["samples/benign.log", "v2", "5", "0"],
            ["samples/evasion_slow.log", "v1", "5", "2"],
            ["samples/evasion_slow.log", "v2", "5", "4"],
            ["canlı laboratuvar kaydı", "v2", "7", "3"],
        ], [62 * mm, 28 * mm, 28 * mm, 28 * mm]),
        Spacer(1, 6),
        P("Örnek saldırı kaydında araç ilk hatalı denemelerin ardından alarm üretti. Canlı laboratuvarda 5 hatalı giriş ve ardından gelen başarı yakalandı. Normal kayıtta alarm çıkmadı. Canlı kayıtta kaynak adres 172.18.0.1 göründü. Bu Docker ağ geçidi. Bağlantı yine yalnızca bu bilgisayardan yapıldı."),
        P("Canlı denemede NEW-SOURCE çıkmadı. Baseline aynı laboratuvar adresinden alınmıştı. ODD-HOUR da çıkmadı. Giriş 15:53 UTC idi, kuralın baktığı aralığın içindeydi. Bu iki kural örnek saldırı kaydında ayrıca doğrulandı."),
        P("Atlatma", H),
        P("Sınıf eşleşmesi yapılmadı. Atlatma denemeleri tek başıma, kendi aracıma karşı yapıldı. Log silinmedi, araç kapatılmadı. Saldırının hedefi aynı kaldı: giriş başarılı olsun, alarm çıkmasın."),
        P("Yavaş deneme ilk sürümü geçti. Denemeler 20 dakikaya yayılınca FAIL-BURST ve FAIL-THEN-SUCCESS çıkmadı. Yamadan sonra pencere 120 dakikaya alındı ve SLOW-BURST eklendi. Aynı kayıt yakalandı."),
        P("Yeni bir adresten gece yapılan tek başarılı giriş yakalandı. NEW-SOURCE ve ODD-HOUR alarm verdi."),
        P("Hatalar iki ayrı adrese bölündü, başarı ise hesabın her zamanki adresinden geldi. İlk kontrolde alarm çıkmadı. Kural aynı adrese bakıyordu. Yamadan sonra RULE-SPLIT-SOURCE eklendi. Aynı kayıt yakalandı."),
        P("Bir deneme hâlâ alarm üretmiyor. Doğru parola, hesabın her zamanki adresi ve mesai saati birlikte olursa kayıt normal bir giriş gibi duruyor. Colonial’da kamuya yansıyan giriş buna daha yakındı. Bu log tek başına yetmez. Asıl önlem ikinci doğrulamadır."),
        P("Yanlış pozitif", H),
        P("samples/benign.log içinde operator aynı adresten, mesai saatinde giriyor. Bir kez yanlış yazıp hemen düzeltiyor. Araç bu kayıtta alarm üretmedi. Tek bir hatalı deneme, eşik olan 5’in altında kaldı. Kaynak adres baseline’da vardı. Saat aralığın içindeydi. Bu, kuralın her hatalı satıra alarm yazmadığını gösteriyor."),
        P("Yanlış negatif tarafı da ölçüldü. Yavaş kayıtta ilk sürüm asıl iki kuralı üretmedi. Canlı kayıtta yeni adres kuralı çalışmadı, çünkü baseline aynı adrestendi. Bu bir kaçırma değil, ölçümün koşulu. Örnek saldırı kaydında yeni adres ayrıca yakalandı."),
        P("O gün orada olsaydım", H),
        P("İlk bakılacak yer VPN giriş kaydı olurdu. Eski profilin ikinci adım istemediği biliniyorsa, o profile gelen her başarılı giriş ayrıca incelenirdi. Yeni bir kaynak adres veya mesai dışı saat, parolanın doğru olmasına bakılmadan sorulurdu. Kalıcı önlem, eski VPN profilini kapatmak ve uzaktan girişte ikinci doğrulamayı zorunlu tutmaktır. Tespit aracı bu önlemin yerine geçmez. Önlem alınana kadar kaydı görünür tutar."),
        P("Kuruma bırakılacak iş listesi kısa. Eski VPN profili kapatılmalı. Uzaktan girişte ikinci doğrulama zorunlu olmalı. Giriş kayıtları tek yerde toplanmalı ve yeni kaynak adres için alarm üretilmeli. Kullanılmayan hesaplar kapatılmalı. Fidye notu görüldükten sonra değil, ilk şüpheli girişte bakılmalı."),
        P("Bu projede araç o kaydın yerine geçmiyor. Yaptığı iş, laboratuvarda üretilen SSH kaydını okumak ve yukarıdaki altı duruma bakmak. Colonial’ın kendi VPN kaydı yayımlanmadığı için araç o dosya üzerinde denenmedi. Bu sınır raporda duruyor."),
        P("Gün gün yapılan iş", H),
        P("Gün 1’de olayın kamuya açık zaman çizelgesi ve ATT&amp;CK eşlemesi yazıldı. Gün 2’de SSH laboratuvarı kuruldu ve giriş kaydı alındı. Gün 3’te kurallar ve akış yazıldı. Gün 4’te detector.py, rules.py ve testler eklendi. Gün 5’te örnek kayıt ve canlı laboratuvar kaydı ayrı ayrı çalıştırıldı. Gün 6’da yavaş deneme ilk sürümü geçti, pencere uzatıldı. Gün 7’de bu rapor ve sunum notu toplandı."),
        P("Çalıştırma sırası", H),
        P("python -m pip install -r requirements.txt"),
        P("docker compose -f lab/docker-compose.yml up -d --build"),
        P("python lab/replay.py"),
        P("docker logs -t colonial-lab-ssh"),
        P("python detector.py --input evidence/lab-auth.log --baseline evidence/lab-baseline.log --output evidence/lab-alerts.json"),
        P("python -m unittest discover -s tests -v"),
        P("Testlerin son koşusunda 6 test geçti. Saldırı kaydı alarm üretti. Normal kayıt üretmedi. Yavaş kayıt ilk sürümü geçti, ikinci sürüm yakaladı. Uzak adrese replay reddedildi."),
        P("Kural bazında ölçüm", H),
        table([
            ["Kural", "Saldırı kaydı", "Normal kayıt", "Canlı lab"],
            ["RULE-FAIL-BURST", "var", "yok", "var"],
            ["RULE-SLOW-BURST", "var", "yok", "var"],
            ["RULE-FAIL-THEN-SUCCESS", "var", "yok", "var"],
            ["RULE-NEW-SOURCE", "var", "yok", "yok, baseline aynı adres"],
            ["RULE-ODD-HOUR", "var", "yok", "yok, saat 15:53 UTC"],
            ["RULE-DORMANT", "var", "yok", "yok, lab hesabı yeni"],
        ], [52 * mm, 36 * mm, 32 * mm, 54 * mm]),
        Spacer(1, 6),
        P("Bu tablo evidence/sonuclar.txt ve JSON alarm dosyalarıyla aynı sonucu gösterir. Sayılar son çalıştırmadan alındı. Sonradan değiştirilmedi."),
        P("Ek. Canlı kayıt", H),
        P("Aşağıdaki satırlar laboratuvar kaydından alındı. “Connection closed” satırları araç tarafından atlandı. Sayılan satırlar Failed ve Accepted satırlarıdır."),
        P("2026-12-26T15:52:58Z Accepted password for labuser from 172.18.0.1. Bu satır baseline oldu."),
        P("2026-12-26T15:52:59Z ile 15:53:00Z arasında beş Failed password satırı var. Hepsi labuser ve 172.18.0.1."),
        P("2026-12-26T15:53:00Z Accepted password for labuser from 172.18.0.1. Araç bu satırdan sonra FAIL-THEN-SUCCESS yazdı."),
        P("Konteyner içinde SSH 22 portunu dinliyor. Dışarıya açılan adres yalnızca 127.0.0.1:22022. netstat çıktısında da bu bağ görüldü."),
        P("Ek. Örnek saldırı alarmları", H),
        P("samples/attack.log üzerinde v2 sekiz alarm üretti. Adresler belge aralığından. Colonial Pipeline’ın gerçek adresleri değildir."),
        P("02:12:02Z, 198.51.100.24, RULE-FAIL-BURST, T1110. Beş hatalı giriş 10 dakika içinde."),
        P("02:12:02Z, 198.51.100.24, RULE-SLOW-BURST, T1110. Aynı beş deneme 120 dakikalık pencerede de görüldü."),
        P("02:12:40Z, 198.51.100.24, RULE-FAIL-THEN-SUCCESS, T1078. Hatalardan sonra başarılı giriş."),
        P("02:12:40Z, 198.51.100.24, RULE-NEW-SOURCE, T1078. operator bu adresten baseline’da girmemişti."),
        P("02:12:40Z, 198.51.100.24, RULE-ODD-HOUR, T1078. Giriş 02:12, yani 07:00 öncesi."),
        P("02:18:11Z, archive hesabı için NEW-SOURCE, ODD-HOUR ve DORMANT. Baseline’daki son archive girişi 1 Mart 2021. Aradaki süre 30 günden uzun."),
        P("Bu ek, aracın yalnızca “çok hata var” demediğini gösteriyor. Aynı olayda saat, kaynak ve hesabın sessiz kalması da ayrı yazılıyor."),
        P("Kaynakça", H),
        P("Mandiant, Colonial Pipeline inceleme notu, Haziran 2021. Joseph Blount, ABD Senatosu ifadesi, 8 Haziran 2021. Joseph Blount, Temsilciler Meclisi ifadesi, 9 Haziran 2021. MITRE ATT&amp;CK: T1133, T1078, T1110, T1486, T1489. Yönerge: Geri Dön ve Durdur, v1.0, Aralık 2026."),
        P("Ad soyad: Burçin DURMUŞOĞLU. Depo: https://github.com/burcindr/geri-don-ve-durdur"),
    ])


def sunum():
    build("Sunum.pdf", "Sunum notu", [
        P("Sunum notu", TITLE),
        P("Canlı sunum yok. Bu dosya GitHub kontrolü için kısa akış.", SUB),
        rule(),
        P("1. Olay", H),
        P("Mayıs 2021. Colonial Pipeline. Eski VPN, tek parola, ikinci doğrulama yok. 7 Mayıs sabahı fidye notu görüldü. Hat durduruldu."),
        P("2. Laboratuvar", H),
        P("SSH, yalnızca 127.0.0.1:22022. Beş hatalı giriş, ardından başarılı giriş. Fidye yazılımı çalıştırılmadı."),
        P("3. Araç", H),
        P("python detector.py --input evidence/lab-auth.log --baseline evidence/lab-baseline.log --output evidence/lab-alerts.json"),
        P("Canlı kayıtta 3 alarm: FAIL-BURST, FAIL-THEN-SUCCESS, SLOW-BURST."),
        P("4. Atlatma", H),
        P("Atlatma tek başıma yapıldı. Yavaş deneme ve iki adrese bölünen deneme önce kaçtı, yamadan sonra yakalandı. Tanıdık adres ve mesai saatindeki tek doğru giriş hâlâ alarm üretmiyor."),
        P("5. Sonuç", H),
        P("Kayıt izlenmeli. Asıl önlem uzaktan girişte ikinci doğrulama."),
    ])


if __name__ == "__main__":
    gun1()
    tasarim()
    final()
    sunum()

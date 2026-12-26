# -*- coding: utf-8 -*-
"""Bitirme raporları. Siyah zemin, beyaz yazı, neon limon yeşili."""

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

LEMON = Color(0.80, 1.0, 0.0)
DOCS = Path(__file__).resolve().parent

TITLE = ParagraphStyle("T", fontName="Arial-Bold", fontSize=15, leading=18, textColor=LEMON, spaceAfter=2)
SUB = ParagraphStyle("S", fontName="Arial", fontSize=9, leading=12, textColor=white, spaceAfter=6)
H = ParagraphStyle("H", fontName="Arial-Bold", fontSize=11, leading=14, textColor=LEMON, spaceBefore=8, spaceAfter=3)
B = ParagraphStyle("B", fontName="Arial", fontSize=9.5, leading=12.6, textColor=white, spaceAfter=6)
C = ParagraphStyle("C", fontName="Arial", fontSize=8, leading=10.4, textColor=white)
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
        ("GRID", (0, 0), (-1, -1), 0.6, LEMON),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("BACKGROUND", (0, 1), (-1, -1), black),
    ]))
    return item


def paint(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(black)
    canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
    canvas.restoreState()


def build(name, title, story):
    path = DOCS / name
    doc = SimpleDocTemplate(
        str(path), pagesize=A4,
        leftMargin=18 * mm, rightMargin=18 * mm, topMargin=15 * mm, bottomMargin=15 * mm,
        title=title, author="Bitirme projesi",
    )
    doc.build(story, onFirstPage=paint, onLaterPages=paint)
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
        P("<b>İlk erişim.</b> Mandiant’ın yazdığına göre ilk iz 29 Nisan 2021. Saldırgan eski VPN profiline bir çalışanın kullanıcı adı ve parolasıyla girmiş. Bu profil telefon kodu istemiyordu. Joseph Blount 8 Haziran 2021’de Senato’da VPN’in tek faktörlü olduğunu söyledi. Parolanın nasıl alındığı o gün belli değildi. Blount parolanın basit olmadığını da söyledi."),
        P("<b>Sistemde ne oldu.</b> DarkSide şirketin BT sistemlerini şifreledi. Şirket, saldırı kontrol ağına geçer diye boru hattını durdurdu. Bu projede fidye yazılımı çalıştırılmadı. Yönerge bu kısmın sadece anlatılmasını istiyor."),
        P("<b>Nasıl fark edildi.</b> 7 Mayıs 2021 sabahı 05:00’ten biraz önce bir çalışan fidye notunu gördü. 05:55 civarında kapatma başladı. 06:10’da 5.500 millik hattın durduğu doğrulandı. Hatlar 12 Mayıs akşamı yeniden açılmaya başlandı. İncelemeye sonra Mandiant da katıldı."),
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
        P("İz, uzaktan giriş kaydında duruyor. Başarısız deneme, başarılı giriş, adres, saat ve hesabın son kullanımı burada görünür. Colonial’ın VPN kaydı yayımlanmadı. Bu yüzden araç laboratuvardaki SSH kaydına bakıyor. SSH’yi eski VPN yerine koydum. İkisinde de parola var, ikinci adım yok."),
        P("Sadece peş peşe hatalı girişe bakarsam, çalıntı parolayla bir kez giren kişi kaçar. O yüzden yeni adres, gece girişi ve uzun süredir açılmayan hesap için de ayrı kural yazdım."),
        P("Kaynaklar: Mandiant, Colonial Pipeline incelemesi, Haziran 2021. Joseph Blount, Senato ve Temsilciler Meclisi ifadeleri, 8-9 Haziran 2021. MITRE ATT&amp;CK T1133, T1078, T1110, T1486, T1489."),
    ])


def tasarim():
    build("Tasarim.pdf", "Araç tasarımı", [
        P("Araç tasarımı", TITLE),
        P("Gün 3 · Colonial Pipeline laboratuvarı", SUB),
        rule(),
        P("Araç neye bakıyor", H),
        P("Araç SSH giriş kaydını okuyor. Paket yakalamadım. Colonial’ın VPN kaydı yok. Laboratuvarda SSH kaydı kullandım. Bakılan şey aynı: kim girdi, nereden girdi, saat kaçtı, giriş oldu mu."),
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
            ["RULE-SPLIT-SOURCE", "davranış", "Hatalar başka adreslerden gelir, başarı tanıdık adresten olur."],
            ["RULE-NEW-SOURCE", "imza", "Hesap daha önce bu adresten girmediyse kayıt düşülür."],
            ["RULE-ODD-HOUR", "davranış", "Gece girişi, normal mesai kaydından ayrılır."],
            ["RULE-DORMANT", "davranış", "Uzun süredir duran hesabın açılması ayrıca bakılır."],
        ], [48 * mm, 24 * mm, 102 * mm]),
        Spacer(1, 6),
        P("Çıktı alanları: timestamp, source, rule, attack_id, severity, evidence."),
        P("Sınır", H),
        P("Tanıdık adresten, mesai saatinde, doğru parolayla bir kez girilirse kayıt normal görünür. Araç bunu ayıramıyor. Laboratuvarda da ikinci doğrulama yok."),
    ])


def final():
    build("Final_Rapor.pdf", "Final raporu", [
        P("Final raporu", TITLE),
        P("Geri Dön ve Durdur · Colonial Pipeline", SUB),
        rule(),
        P("Yönetici özeti", H),
        P("Mayıs 2021’de Colonial Pipeline’ın BT sistemleri fidye yazılımıyla şifrelendi. Şirket saldırı kontrol sistemine geçer diye boru hattını durdurdu. Doğu yakasında yakıt dağıtımı aksadı. İlk giriş, ikinci doğrulaması olmayan eski bir VPN hesabından olmuş. Benzer girişi laboratuvarda SSH ile tekrarladım. Araç hatalı denemeyi, yeni adresi, gece girişini ve uzun süredir duran hesabı işaretliyor. Araç tek başına yetmiyor. İkinci doğrulama lazım."),
        P("Olay analizi", H),
        P("29 Nisan 2021’de saldırgan eski VPN profiline bir çalışanın hesabıyla girdi. Profil telefon kodu istemiyordu. 7 Mayıs sabahı fidye notu görüldü. Hat yaklaşık 15 dakikada kapatıldı. 12 Mayıs akşamı yeniden başlatma başladı. Parolanın nasıl alındığı, CEO konuştuğu gün hâlâ araştırılıyordu. Bilmediğim kısmı yazmadım."),
        P("Olayda üç ayrı şey var. İlki giriş. Mandiant, eski VPN profili ve bir çalışanın parolası kullanıldığını yazdı. İkincisi şifreleme. DarkSide BT tarafını şifreledi. Üçüncüsü hattın durması. Şirket bunu kendi kararıyla yaptı. Giriş kaydı sadece ilk kısmı gösterir."),
        P("Blount iki şeyi ayrı söyledi. VPN tek faktörlüydü. Parola basit değildi. Olay “Colonial123” gibi bir parolanın denenmesi diye anlatılmadı. Yine de parola yetti, çünkü ikinci adım yoktu. Sadece hatalı deneme sayan bir kural, tek seferde giren kişiyi kaçırır."),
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
        P("Önce labuser ile bir kez doğru giriş yaptım. Bu satır baseline oldu. Sonra replay beş yanlış parola ve bir doğru parola denedi. Kaydı docker logs -t ile aldım. Logda görünen adres 172.18.0.1. Bu Docker’ın iç adresi. Ben 127.0.0.1 üzerinden bağlandım."),
        P("Tespit aracı", H),
        P("Komut: python detector.py --input KAYIT --baseline ESKI_KAYIT --output alarm.json. Yedi kural var. FAIL-BURST ve SLOW-BURST eşik kuralı. NEW-SOURCE imza kuralı. Diğerleri davranış kuralı. Alarm JSON içinde zaman, kaynak, kural, ATT&amp;CK kimliği, önem ve kanıt taşır."),
        P("Okuma şöyle işliyor. detector.py satırda bir zaman damgası, Failed veya Accepted sözcüğü, kullanıcı adı ve IPv4 adres arıyor. Damga yoksa satır atlanıyor. Bu yüzden “Connection closed” satırları alarma dönüşmüyor. Sayılan olay yalnızca parola sonucu olan satır."),
        P("FAIL-BURST, aynı kullanıcı ve aynı kaynaktan 10 dakika içinde 5 başarısız giriş görünce alarm yazar. SLOW-BURST aynı işi 120 dakikada 4 deneme için yapar. FAIL-THEN-SUCCESS, başarılı girişten önceki pencerede en az 3 hata varsa çalışır. NEW-SOURCE, baseline’da o kullanıcı için görünmeyen bir adresi işaretler. ODD-HOUR, 07:00’den önce veya 20:00’den sonra gelen başarıyı yazar. DORMANT, baseline’daki son girişin üzerinden 30 gün geçmişse çalışır."),
        P("Eşikleri laboratuvara göre seçtim. Gerçek bir yerde 5 deneme az kalabilir. Mesai saati de vardiyaya göre değişir. Sayılar rules.py dosyasının başında duruyor."),
        P("Canlı kayıttan bir alarm:"),
        P("2026-12-26T17:00:13Z, 172.18.0.1, RULE-FAIL-THEN-SUCCESS, T1078, high. Beş hatalı girişten sonra labuser girişi başarılı oldu."),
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
        P("Örnek saldırı kaydında araç hatalı denemelerden sonra alarm verdi. Canlı laboratuvarda 5 hatalı giriş ve ardından gelen başarı yakalandı. Normal kayıtta alarm çıkmadı. Canlı kayıtta adres 172.18.0.1 göründü. Bağlantı yine sadece bu bilgisayardan yapıldı."),
        P("Canlı denemede NEW-SOURCE çıkmadı. Baseline aynı laboratuvar adresinden alınmıştı. ODD-HOUR da çıkmadı. Giriş 17:00 UTC idi. Bu iki kural örnek saldırı kaydında ayrıca çalıştı."),
        P("Atlatma", H),
        P("Sınıf eşleşmesi yapılmadı. Atlatma denemeleri tek başıma, kendi aracıma karşı yapıldı. Log silinmedi, araç kapatılmadı. Saldırının hedefi aynı kaldı: giriş başarılı olsun, alarm çıkmasın."),
        P("Yavaş deneme ilk sürümü geçti. Denemeler 20 dakikaya yayılınca FAIL-BURST ve FAIL-THEN-SUCCESS çıkmadı. Yamadan sonra pencere 120 dakikaya alındı ve SLOW-BURST eklendi. Aynı kayıt yakalandı."),
        P("Yeni bir adresten gece yapılan tek başarılı giriş yakalandı. NEW-SOURCE ve ODD-HOUR alarm verdi."),
        P("Hatalar iki ayrı adrese bölündü, başarı ise hesabın her zamanki adresinden geldi. İlk kontrolde alarm çıkmadı. Kural aynı adrese bakıyordu. Yamadan sonra RULE-SPLIT-SOURCE eklendi. Aynı kayıt yakalandı."),
        P("Bir deneme hâlâ alarm üretmiyor. Doğru parola, her zamanki adres ve mesai saati birlikte olunca kayıt normal giriş gibi duruyor. Colonial’da anlatılan giriş buna daha yakındı. Bu log tek başına yetmiyor. İkinci doğrulama lazım."),
        P("Yanlış pozitif", H),
        P("samples/benign.log içinde operator aynı adresten, mesai saatinde giriyor. Bir kez yanlış yazıp düzeltiyor. Araç alarm vermedi. Tek hata, eşik olan 5’in altında kaldı. Adres baseline’da vardı. Saat de uygundu."),
        P("Yavaş kayıtta ilk sürüm iki kuralı üretmedi. Canlı kayıtta yeni adres kuralı çalışmadı, çünkü baseline aynı adrestendi. Örnek saldırı kaydında yeni adres ayrıca yakalandı."),
        P("O gün orada olsaydım", H),
        P("O gün orada olsam önce VPN giriş kaydına bakardım. Eski profil kod istemiyorsa, oradan gelen başarılı girişi ayrıca kontrol ederdim. Yeni adres veya gece saati varsa, parola doğru olsa bile sorardım. Kalıcı iş, eski VPN profilini kapatmak ve ikinci doğrulamayı zorunlu tutmak. Araç bunun yerine geçmiyor."),
        P("Kurum için yapılacaklar: eski VPN profili kapatılsın, uzaktan girişte ikinci doğrulama olsun, giriş kayıtları toplansın, yeni adres alarm üretsin, kullanılmayan hesap kapansın. Fidye notundan önce, şüpheli girişte bakılsın."),
        P("Araç laboratuvar SSH kaydını okuyor. Colonial’ın VPN kaydı yayımlanmadığı için o dosyada denenmedi."),
        P("Gün gün yapılan iş", H),
        P("Gün 1’de olayın kamuya açık zaman çizelgesi ve ATT&amp;CK eşlemesi yazıldı. Gün 2’de SSH laboratuvarı kuruldu ve giriş kaydı alındı. Gün 3’te kurallar ve akış yazıldı. Gün 4’te detector.py, rules.py ve testler eklendi. Gün 5’te örnek kayıt ve canlı laboratuvar kaydı ayrı ayrı çalıştırıldı. Gün 6’da yavaş deneme ilk sürümü geçti, pencere uzatıldı. Gün 7’de bu rapor ve sunum notu toplandı."),
        P("Çalıştırma sırası", H),
        P("python -m pip install -r requirements.txt"),
        P("docker compose -f lab/docker-compose.yml up -d --build"),
        P("python lab/replay.py"),
        P("docker logs -t colonial-lab-ssh"),
        P("python detector.py --input evidence/lab-auth.log --baseline evidence/lab-baseline.log --output evidence/lab-alerts.json"),
        P("python -m unittest discover -s tests -v"),
        P("Son koşuda 7 test geçti. Saldırı kaydı alarm üretti. Normal kayıt üretmedi. Yavaş kayıt ilk sürümü geçti, ikinci sürüm yakaladı. İki adrese bölünen deneme yamadan sonra yakalandı. Uzak adrese replay reddedildi."),
        P("Kural bazında ölçüm", H),
        table([
            ["Kural", "Saldırı kaydı", "Normal kayıt", "Canlı lab"],
            ["RULE-FAIL-BURST", "var", "yok", "var"],
            ["RULE-SLOW-BURST", "var", "yok", "var"],
            ["RULE-FAIL-THEN-SUCCESS", "var", "yok", "var"],
            ["RULE-SPLIT-SOURCE", "yok", "yok", "yok"],
            ["RULE-NEW-SOURCE", "var", "yok", "yok, baseline aynı adres"],
            ["RULE-ODD-HOUR", "var", "yok", "yok, saat 17:00 UTC"],
            ["RULE-DORMANT", "var", "yok", "yok, lab hesabı yeni"],
        ], [52 * mm, 36 * mm, 32 * mm, 54 * mm]),
        Spacer(1, 6),
        P("Sayılar evidence klasöründeki son çalıştırmadan alındı."),
        P("Ek. Canlı kayıt", H),
        P("Aşağıdaki satırlar laboratuvar kaydından alındı. “Connection closed” satırları araç tarafından atlandı. Sayılan satırlar Failed ve Accepted satırlarıdır."),
        P("2026-12-26T17:00:11Z Accepted password for labuser from 172.18.0.1. Bu satır baseline oldu."),
        P("Aynı dakikada beş Failed password satırı var. Hepsi labuser ve 172.18.0.1."),
        P("2026-12-26T17:00:13Z Accepted password for labuser from 172.18.0.1. Araç bu satırdan sonra FAIL-THEN-SUCCESS yazdı."),
        P("Konteyner içinde SSH 22 portunu dinliyor. Dışarıya açılan adres yalnızca 127.0.0.1:22022. netstat çıktısında da bu bağ görüldü."),
        P("Ek. Örnek saldırı alarmları", H),
        P("samples/attack.log üzerinde v2 sekiz alarm üretti. Adresler belge aralığından. Colonial Pipeline’ın gerçek adresleri değildir."),
        P("02:12:02Z, 198.51.100.24, RULE-FAIL-BURST, T1110. Beş hatalı giriş 10 dakika içinde."),
        P("02:12:02Z, 198.51.100.24, RULE-SLOW-BURST, T1110. Aynı beş deneme 120 dakikalık pencerede de görüldü."),
        P("02:12:40Z, 198.51.100.24, RULE-FAIL-THEN-SUCCESS, T1078. Hatalardan sonra başarılı giriş."),
        P("02:12:40Z, 198.51.100.24, RULE-NEW-SOURCE, T1078. operator bu adresten baseline’da girmemişti."),
        P("02:12:40Z, 198.51.100.24, RULE-ODD-HOUR, T1078. Giriş 02:12, yani 07:00 öncesi."),
        P("02:18:11Z, archive hesabı için NEW-SOURCE, ODD-HOUR ve DORMANT. Baseline’daki son archive girişi 1 Mart 2021. Aradaki süre 30 günden uzun."),
        P("Araç sadece hata sayısına bakmıyor. Saat, adres ve uzun süredir açılmayan hesap da ayrı alarm oluyor."),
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

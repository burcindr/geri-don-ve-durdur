# -*- coding: utf-8 -*-
"""Bitirme raporları. Siyah zemin, beyaz yazı, neon limon yeşili. Türkçe ve İngilizce."""

from pathlib import Path

from reportlab.lib.colors import Color, black, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import HRFlowable, Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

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


def diagram():
    return Image(str(DOCS / "mimari.png"), width=174 * mm, height=62 * mm)


def gun1():
    build("Gun1_Olay_Analiz_Raporu.pdf", "Gün 1 Olay Analizi / Day 1 Incident Analysis", [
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
        PageBreak(),
        P("Day 1 — Incident analysis report", TITLE),
        P("Go Back and Stop · Colonial Pipeline · May 2021", SUB),
        rule(),
        P("1. Cover", H),
        table([
            ["Field", "Record"],
            ["Name", "Burçin DURMUŞOĞLU"],
            ["Selected incident", "Colonial Pipeline ransomware incident. United States, 2021."],
            ["Related weakness", "There is no single CVE. An old VPN account and missing multi-factor authentication."],
        ], [52 * mm, 122 * mm]),
        P("2. Incident timeline", H),
        P("<b>First access.</b> Mandiant wrote that the first trace was on 29 April 2021. The attacker entered an old VPN profile with an employee username and password. This profile did not ask for a phone code. Joseph Blount told the Senate on 8 June 2021 that the VPN used one factor. How the password was taken was not known that day. Blount also said the password was not a simple one."),
        P("<b>What happened on the systems.</b> DarkSide encrypted the company IT systems. The company stopped the pipeline because the attack might reach the control network. Ransomware was not run in this project. The brief asks for this part to be described only."),
        P("<b>How it was noticed.</b> On the morning of 7 May 2021, a little before 05:00, an employee saw the ransom note. Shutdown started around 05:55. At 06:10 it was confirmed that the 5,500-mile line had stopped. The lines started to open again on the evening of 12 May. Mandiant later joined the investigation."),
        P("3. ATT&amp;CK map", H),
        table([
            ["Tactic", "Technique", "What it matches in this incident"],
            ["Initial Access", "T1133 External Remote Services", "Remote login over the old VPN. There was no second factor."],
            ["Initial Access", "T1078 Valid Accounts", "The login used a valid username and password. No public report says a new account was created."],
            ["Credential Access", "T1110 Brute Force", "Public reports do not clearly say the password was guessed. The lab tested this possibility separately."],
            ["Impact", "T1486 Data Encrypted for Impact", "IT systems were encrypted. This step was not run in the lab."],
            ["Impact", "T1489 Service Stop", "The company stopped the pipeline to limit spread. This was the company's own decision."],
        ], [32 * mm, 52 * mm, 90 * mm]),
        Spacer(1, 6),
        P("4. Detection chances", H),
        P("The trace sits in the remote login log. A failed try, a successful login, the address, the hour, and the last use of the account show up there. Colonial's VPN log was not published. So the tool reads the SSH log in the lab. I used SSH in place of the old VPN. Both use a password and have no second step."),
        P("If I only count failed logins in a row, a person who enters once with a stolen password gets through. That is why I also wrote separate rules for a new address, a night login, and an account that has not been opened for a long time."),
        P("Sources: Mandiant, Colonial Pipeline investigation, June 2021. Joseph Blount, Senate and House statements, 8-9 June 2021. MITRE ATT&amp;CK T1133, T1078, T1110, T1486, T1489."),
    ])


def tasarim():
    build("Tasarim.pdf", "Araç tasarımı / Tool design", [
        P("Araç tasarımı", TITLE),
        P("Gün 3 · Colonial Pipeline laboratuvarı", SUB),
        rule(),
        P("Araç neye bakıyor", H),
        P("Araç SSH giriş kaydını okuyor. Paket yakalamadım. Colonial’ın VPN kaydı yok. Laboratuvarda SSH kaydı kullandım. Bakılan şey aynı: kim girdi, nereden girdi, saat kaçtı, giriş oldu mu."),
        P("Akış", H),
        P("detector.py dosyayı okur. Her satırdan zaman, kullanıcı, kaynak adres ve sonuç çıkar. Uymayan satır sayılır ve atlanır. rules.py kuralları çalıştırır. Sonuç JSON dosyasına yazılır."),
        P("log dosyası → satır okuma → kural → JSON alarm", B),
        diagram(),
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
        PageBreak(),
        P("Tool design", TITLE),
        P("Day 3 · Colonial Pipeline lab", SUB),
        rule(),
        P("What the tool looks at", H),
        P("The tool reads the SSH login log. I did not capture packets. Colonial's VPN log is not available. I used the SSH log in the lab. The question is the same: who logged in, from where, at what hour, and did the login succeed."),
        P("Flow", H),
        P("detector.py reads the file. From each line it takes the time, user, source address, and result. A line that does not match is counted and skipped. rules.py runs the rules. The result is written to a JSON file."),
        P("log file → line read → rule → JSON alert", B),
        diagram(),
        Spacer(1, 6),
        P("Rules", H),
        table([
            ["Rule", "Type", "Reason"],
            ["RULE-FAIL-BURST", "threshold", "Many failures in a short time look like guessing."],
            ["RULE-SLOW-BURST", "threshold", "If the tries are slowed down, the short window misses them. v2 closes this."],
            ["RULE-FAIL-THEN-SUCCESS", "behaviour", "A success after failures looks like the moment the password was found."],
            ["RULE-SPLIT-SOURCE", "behaviour", "Failures come from other addresses, and success comes from the usual address."],
            ["RULE-NEW-SOURCE", "signature", "If the account has not logged in from this address before, a record is written."],
            ["RULE-ODD-HOUR", "behaviour", "A night login is separate from a normal work-hour record."],
            ["RULE-DORMANT", "behaviour", "An account that has been idle for a long time is checked on its own."],
        ], [48 * mm, 28 * mm, 98 * mm]),
        Spacer(1, 6),
        P("Output fields: timestamp, source, rule, attack_id, severity, evidence."),
        P("Limit", H),
        P("If someone logs in once with the correct password, from a familiar address, during work hours, the record looks normal. The tool cannot tell this apart. The lab also has no second factor."),
    ])


def final():
    build("Final_Rapor.pdf", "Final raporu / Final report", [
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
        PageBreak(),
        P("Final report", TITLE),
        P("Go Back and Stop · Colonial Pipeline", SUB),
        rule(),
        P("Executive summary", H),
        P("In May 2021 Colonial Pipeline's IT systems were encrypted with ransomware. The company stopped the pipeline because the attack might reach the control system. Fuel delivery on the East Coast was disrupted. The first login came from an old VPN account with no second factor. I repeated a similar login in the lab with SSH. The tool flags a failed try, a new address, a night login, and an account that has been idle for a long time. The tool is not enough on its own. A second factor is needed."),
        P("Incident analysis", H),
        P("On 29 April 2021 the attacker entered an old VPN profile with an employee account. The profile did not ask for a phone code. The ransom note was seen on the morning of 7 May. The line was closed in about 15 minutes. Restart started on the evening of 12 May. How the password was taken was still being checked on the day the CEO spoke. I did not write the part I do not know."),
        P("There are three separate things in the incident. The first is the login. Mandiant wrote that an old VPN profile and an employee password were used. The second is encryption. DarkSide encrypted the IT side. The third is the pipeline stop. The company did this by its own decision. The login log shows only the first part."),
        P("Blount said two things separately. The VPN used one factor. The password was not simple. The incident was not described as someone trying a password like “Colonial123”. The password was still enough, because there was no second step. A rule that only counts failed tries misses a person who enters on the first try."),
        table([
            ["Tactic", "Technique", "Match in the incident"],
            ["Initial Access", "T1133", "Old VPN. No second factor."],
            ["Initial Access", "T1078", "Valid username and password."],
            ["Credential Access", "T1110", "Public reports do not clearly say how the password was taken. The lab tested this possibility."],
            ["Impact", "T1486", "IT systems were encrypted. Not run in the lab."],
            ["Impact", "T1489", "The company stopped the line by its own decision."],
        ], [40 * mm, 32 * mm, 102 * mm]),
        Spacer(1, 6),
        P("Lab", H),
        P("The target is an SSH server inside Docker. The port is bound only to 127.0.0.1:22022. There is no second factor. The user is labuser. The password is only for this lab. lab/replay.py tried a wrong password five times, then logged in with the correct password. The script rejects any other address. Real ransomware was not used. Other lab containers on the machine were left alone."),
        P("Setup is done with lab/docker-compose.yml. The image installs OpenSSH on Debian bookworm. Password login is on, root login is off. The container name is colonial-lab-ssh. Port 2222 on this computer was already used by another lab, so the outside port was set to 22022. The existing containers were not stopped."),
        P("First I logged in once with the correct labuser password. This line became the baseline. Then replay tried five wrong passwords and one correct password. I took the log with docker logs -t. The address in the log is 172.18.0.1. This is Docker's internal address. I connected through 127.0.0.1."),
        P("Detection tool", H),
        P("Command: python detector.py --input LOG --baseline OLD_LOG --output alert.json. There are seven rules. FAIL-BURST and SLOW-BURST are threshold rules. NEW-SOURCE is a signature rule. The others are behaviour rules. The alert JSON carries time, source, rule, ATT&amp;CK id, severity, and evidence."),
        P("Reading works like this. detector.py looks in the line for a timestamp, the word Failed or Accepted, a username, and an IPv4 address. If there is no timestamp, the line is skipped. That is why “Connection closed” lines do not become alerts. The counted event is only a line with a password result."),
        P("FAIL-BURST writes an alert when the same user and the same source have 5 failed logins in 10 minutes. SLOW-BURST does the same job for 4 tries in 120 minutes. FAIL-THEN-SUCCESS runs if there are at least 3 failures in the window before a successful login. NEW-SOURCE marks an address that does not appear in the baseline for that user. ODD-HOUR writes a success that comes before 07:00 or after 20:00. DORMANT runs if 30 days have passed since the last login in the baseline."),
        P("I chose the thresholds for the lab. In a real place, 5 tries may be too few. Work hours also change with the shift. The numbers sit at the top of rules.py."),
        P("One alert from the live log:"),
        P("2026-12-26T17:00:13Z, 172.18.0.1, RULE-FAIL-THEN-SUCCESS, T1078, high. After five failed logins, the labuser login succeeded."),
        P("Results", H),
        table([
            ["Log", "Profile", "Events", "Alerts"],
            ["samples/attack.log", "v2", "7", "8"],
            ["samples/benign.log", "v2", "5", "0"],
            ["samples/evasion_slow.log", "v1", "5", "2"],
            ["samples/evasion_slow.log", "v2", "5", "4"],
            ["live lab log", "v2", "7", "3"],
        ], [62 * mm, 28 * mm, 28 * mm, 28 * mm]),
        Spacer(1, 6),
        P("On the sample attack log the tool raised alerts after the failed tries. In the live lab, 5 failed logins and the success after them were caught. The normal log raised no alert. The live log showed the address 172.18.0.1. The connection was still only from this computer."),
        P("NEW-SOURCE did not fire in the live run. The baseline had been taken from the same lab address. ODD-HOUR also did not fire. The login was at 17:00 UTC. These two rules did fire on the sample attack log."),
        P("Evasion", H),
        P("No classmate pairing was done. The evasion attempts were made alone, against my own tool. The log was not deleted and the tool was not stopped. The goal of the attack stayed the same: the login should succeed, and no alert should appear."),
        P("The slow attempt passed the first version. When the tries were spread over 20 minutes, FAIL-BURST and FAIL-THEN-SUCCESS did not fire. After the patch the window was set to 120 minutes and SLOW-BURST was added. The same log was caught."),
        P("A single successful night login from a new address was caught. NEW-SOURCE and ODD-HOUR raised alerts."),
        P("The failures were split across two addresses, and the success came from the account's usual address. The first check raised no alert. The rule was looking at the same address. After the patch RULE-SPLIT-SOURCE was added. The same log was caught."),
        P("One attempt still raises no alert. When the correct password, the usual address, and work hours come together, the record looks like a normal login. The login described for Colonial was closer to this. This log is not enough on its own. A second factor is needed."),
        P("False positive", H),
        P("In samples/benign.log, operator logs in from the same address during work hours. The password is typed wrong once and then corrected. The tool raised no alert. One failure stayed under the threshold of 5. The address was in the baseline. The hour was also fine."),
        P("On the slow log the first version did not produce two of the rules. On the live log the new-address rule did not run, because the baseline was from the same address. The new address was caught separately on the sample attack log."),
        P("If I had been there that day", H),
        P("If I had been there that day, I would first look at the VPN login log. If the old profile did not ask for a code, I would check a successful login from there on its own. If there was a new address or a night hour, I would ask even if the password was correct. The lasting work is to close the old VPN profile and require a second factor. The tool does not replace that."),
        P("What the company should do: close the old VPN profile, require a second factor for remote login, collect login logs, raise an alert for a new address, and close unused accounts. Check a suspicious login before the ransom note."),
        P("The tool reads the lab SSH log. Colonial's VPN log was not published, so it was not tested on that file."),
        P("Work by day", H),
        P("On day 1 the public timeline and the ATT&amp;CK map were written. On day 2 the SSH lab was set up and the login log was taken. On day 3 the rules and the flow were written. On day 4 detector.py, rules.py, and the tests were added. On day 5 the sample log and the live lab log were run separately. On day 6 the slow attempt passed the first version, and the window was lengthened. On day 7 this report and the presentation note were put together."),
        P("Run order", H),
        P("python -m pip install -r requirements.txt"),
        P("docker compose -f lab/docker-compose.yml up -d --build"),
        P("python lab/replay.py"),
        P("docker logs -t colonial-lab-ssh"),
        P("python detector.py --input evidence/lab-auth.log --baseline evidence/lab-baseline.log --output evidence/lab-alerts.json"),
        P("python -m unittest discover -s tests -v"),
        P("In the last run 7 tests passed. The attack log raised alerts. The normal log did not. The slow log passed the first version, and the second version caught it. The attempt split across two addresses was caught after the patch. Replay to a remote address was rejected."),
        P("Measurement by rule", H),
        table([
            ["Rule", "Attack log", "Normal log", "Live lab"],
            ["RULE-FAIL-BURST", "yes", "no", "yes"],
            ["RULE-SLOW-BURST", "yes", "no", "yes"],
            ["RULE-FAIL-THEN-SUCCESS", "yes", "no", "yes"],
            ["RULE-SPLIT-SOURCE", "no", "no", "no"],
            ["RULE-NEW-SOURCE", "yes", "no", "no, baseline same address"],
            ["RULE-ODD-HOUR", "yes", "no", "no, hour 17:00 UTC"],
            ["RULE-DORMANT", "yes", "no", "no, lab account is new"],
        ], [52 * mm, 36 * mm, 32 * mm, 54 * mm]),
        Spacer(1, 6),
        P("The numbers were taken from the last run in the evidence folder."),
        P("Appendix. Live log", H),
        P("The lines below were taken from the lab log. “Connection closed” lines were skipped by the tool. The counted lines are the Failed and Accepted lines."),
        P("2026-12-26T17:00:11Z Accepted password for labuser from 172.18.0.1. This line became the baseline."),
        P("In the same minute there are five Failed password lines. All of them are labuser and 172.18.0.1."),
        P("2026-12-26T17:00:13Z Accepted password for labuser from 172.18.0.1. The tool wrote FAIL-THEN-SUCCESS after this line."),
        P("Inside the container SSH listens on port 22. The only address opened outside is 127.0.0.1:22022. This bind was also seen in the netstat output."),
        P("Appendix. Sample attack alerts", H),
        P("On samples/attack.log, v2 produced eight alerts. The addresses are from documentation ranges. They are not Colonial Pipeline's real addresses."),
        P("02:12:02Z, 198.51.100.24, RULE-FAIL-BURST, T1110. Five failed logins within 10 minutes."),
        P("02:12:02Z, 198.51.100.24, RULE-SLOW-BURST, T1110. The same five tries were also seen in the 120-minute window."),
        P("02:12:40Z, 198.51.100.24, RULE-FAIL-THEN-SUCCESS, T1078. Successful login after the failures."),
        P("02:12:40Z, 198.51.100.24, RULE-NEW-SOURCE, T1078. operator had not logged in from this address in the baseline."),
        P("02:12:40Z, 198.51.100.24, RULE-ODD-HOUR, T1078. The login was at 02:12, before 07:00."),
        P("02:18:11Z, NEW-SOURCE, ODD-HOUR, and DORMANT for the archive account. The last archive login in the baseline was 1 March 2021. The gap is longer than 30 days."),
        P("The tool does not look only at the failure count. The hour, the address, and an account that has not been opened for a long time also become separate alerts."),
        P("Sources", H),
        P("Mandiant, Colonial Pipeline investigation note, June 2021. Joseph Blount, U.S. Senate statement, 8 June 2021. Joseph Blount, House statement, 9 June 2021. MITRE ATT&amp;CK: T1133, T1078, T1110, T1486, T1489. Brief: Go Back and Stop, v1.0, December 2026."),
        P("Name: Burçin DURMUŞOĞLU. Repository: https://github.com/burcindr/geri-don-ve-durdur"),
    ])


def sunum():
    build("Sunum.pdf", "Sunum notu / Presentation note", [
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
        PageBreak(),
        P("Presentation note", TITLE),
        P("There is no live presentation. This file is a short flow for the GitHub check.", SUB),
        rule(),
        P("1. Incident", H),
        P("May 2021. Colonial Pipeline. Old VPN, one password, no second factor. The ransom note was seen on the morning of 7 May. The line was stopped."),
        P("2. Lab", H),
        P("SSH, only 127.0.0.1:22022. Five failed logins, then a successful login. Ransomware was not run."),
        P("3. Tool", H),
        P("python detector.py --input evidence/lab-auth.log --baseline evidence/lab-baseline.log --output evidence/lab-alerts.json"),
        P("The live log raised 3 alerts: FAIL-BURST, FAIL-THEN-SUCCESS, SLOW-BURST."),
        P("4. Evasion", H),
        P("The evasion was done alone. The slow attempt and the attempt split across two addresses got through first, then were caught after the patch. One correct login from a familiar address during work hours still raises no alert."),
        P("5. Result", H),
        P("The log should be watched. The real control is a second factor on remote login."),
    ])


if __name__ == "__main__":
    gun1()
    tasarim()
    final()
    sunum()

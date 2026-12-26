# Gün 5 — Tespit sonuçları

Ölçüm 26 Aralık 2026, 20:00 civarında yeniden çalıştırıldı. Laboratuvar `127.0.0.1:22022` adresindeydi.

| Kayıt | Profil | Okunan giriş | Alarm | Sonuç |
| --- | --- | --- | --- | --- |
| Canlı laboratuvar | v2 | 7 | 3 | 5 hatalı giriş ve ardından başarı yakalandı |
| samples/attack.log | v2 | 7 | 8 | saldırı kuralları çalıştı |
| samples/benign.log | v2 | 5 | 0 | yanlış pozitif yok |
| samples/evasion_slow.log | v1 | 5 | 2 | kısa pencere yavaş denemeyi kaçırdı |
| samples/evasion_slow.log | v2 | 5 | 4 | yavaş deneme yakalandı |
| samples/atlatma_yeni_ip.log | v2 | 1 | 2 | yeni adres ve gece saati yakalandı |
| samples/atlatma_iki_ip.log | v2 | 5 | 1 | bölünmüş adres yaması yakaladı |
| samples/atlatma_tanidik_ip.log | v2 | 1 | 0 | tanıdık adres ve mesai saati alarm üretmedi |

Canlı kayıtta çıkan alarmlar:

- RULE-FAIL-BURST
- RULE-FAIL-THEN-SUCCESS
- RULE-SLOW-BURST

Canlı kayıtta NEW-SOURCE çıkmadı. Baseline aynı laboratuvar adresinden alınmıştı. ODD-HOUR çıkmadı. Giriş 17:00 UTC idi.

Kanıt dosyaları:

- evidence/lab-auth.log
- evidence/lab-alerts.json
- evidence/calistirma-ciktisi.txt
- evidence/gun5/

Test: 7 test geçti. Çıktı evidence/unittest.txt içinde.

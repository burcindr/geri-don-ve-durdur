# Gün 5 — Tespit sonuçları

Ölçüm 26 Aralık 2026, 20:16 civarında yeniden çalıştırıldı. Laboratuvar `127.0.0.1:22022` adresindeydi. Kayıt ayrı log kabında toplandı. Paket kaydı da alındı.

| Kayıt | Profil | Okunan giriş | Alarm | Sonuç |
| --- | --- | --- | --- | --- |
| Canlı laboratuvar | v2 | 6 | 3 | 5 hatalı giriş ve ardından başarı yakalandı |
| samples/attack.log | v2 | 7 | 8 | saldırı kuralları çalıştı |
| samples/benign.log | v2 | 5 | 0 | yanlış pozitif yok |
| samples/evasion_slow.log | v1 | 5 | 2 | kısa pencere yavaş denemeyi kaçırdı |
| samples/evasion_slow.log | v2 | 5 | 4 | yavaş deneme yakalandı |
| samples/atlatma_yeni_ip.log | v2 | 1 | 2 | yeni adres ve gece saati yakalandı |
| samples/atlatma_iki_ip.log | v2 | 5 | 1 | bölünmüş adres yaması yakaladı |
| samples/atlatma_rotate.log | v2 | 5 | 1 | dönen adresler yakalandı |
| samples/atlatma_tanidik_ip.log | v2 | 1 | 0 | tanıdık adres ve mesai saati alarm üretmedi |

`python olcum.py` sonucu:

- TP 5, FP 0, FN 0, TN 2
- TPR 1.00, FPR 0.00

Tanıdık adres kaydı ölçümde normal sayıldı. Araç bu satırı saldırı diye ayıramıyor.

Canlı kayıtta çıkan alarmlar:

- RULE-FAIL-BURST
- RULE-FAIL-THEN-SUCCESS
- RULE-SLOW-BURST

Canlı kayıtta NEW-SOURCE çıkmadı. Baseline aynı laboratuvar adresinden alınmıştı. ODD-HOUR çıkmadı. Giriş 17:16 UTC idi. Logda görünen adres 172.19.0.1. Bu Docker ağının iç adresi.

Kanıt dosyaları:

- evidence/lab-auth.log
- evidence/lab-toplanan.log
- evidence/lab-alerts.json
- evidence/lab-saldiri.pcap
- evidence/gun5/

Test: 9 test geçti.

---

# Day 5 — Detection results

The measurement was run again on 26 December 2026, around 20:16. The lab was on `127.0.0.1:22022`. The log was collected in a separate log container. A packet capture was also taken.

| Log | Profile | Logins read | Alerts | Result |
| --- | --- | --- | --- | --- |
| Live lab | v2 | 6 | 3 | 5 failed logins and the success after them were caught |
| samples/attack.log | v2 | 7 | 8 | attack rules fired |
| samples/benign.log | v2 | 5 | 0 | no false positive |
| samples/evasion_slow.log | v1 | 5 | 2 | the short window missed the slow attempt |
| samples/evasion_slow.log | v2 | 5 | 4 | the slow attempt was caught |
| samples/atlatma_yeni_ip.log | v2 | 1 | 2 | new address and night hour were caught |
| samples/atlatma_iki_ip.log | v2 | 5 | 1 | the split-address patch caught it |
| samples/atlatma_rotate.log | v2 | 5 | 1 | rotating addresses were caught |
| samples/atlatma_tanidik_ip.log | v2 | 1 | 0 | familiar address and work hours raised no alert |

`python olcum.py` result:

- TP 5, FP 0, FN 0, TN 2
- TPR 1.00, FPR 0.00

The familiar-address log was counted as normal in the measurement. The tool cannot tell that line apart as an attack.

Alerts on the live log:

- RULE-FAIL-BURST
- RULE-FAIL-THEN-SUCCESS
- RULE-SLOW-BURST

NEW-SOURCE did not fire on the live log. The baseline was taken from the same lab address. ODD-HOUR did not fire. The login was at 17:16 UTC. The address in the log is 172.19.0.1. This is the internal address of the Docker network.

Evidence files:

- evidence/lab-auth.log
- evidence/lab-toplanan.log
- evidence/lab-alerts.json
- evidence/lab-saldiri.pcap
- evidence/gun5/

Test: 9 tests passed.

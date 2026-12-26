# Gün 6 — Atlatma kaydı

Sınıf eşleşmesi yapılmadı. Denemeler 26 Aralık 2026’da tek başıma, kendi aracıma karşı yapıldı.

Kurallar korundu. Log silinmedi. Araç kapatılmadı. Giriş başarılı kalacak şekilde denendi.

| Saat | Deneme | İlk sonuç | Yama sonrası |
| --- | --- | --- | --- |
| 19:55 | Denemeleri 20 dakikaya yaymak | v1 kaçırdı | v2 yakaladı |
| 19:56 | Yeni adresten gece tek giriş | yakalandı | yakalandı |
| 19:56 | Hataları iki adrese bölmek, başarıyı tanıdık adresten yapmak | alarm yok | RULE-SPLIT-SOURCE yakaladı |
| 20:16 | Hataları dört ayrı adrese yaymak, başarıyı tanıdık adresten yapmak | RULE-SPLIT-SOURCE yakaladı | yakalandı |
| 19:56 | Tanıdık adres, mesai saati, tek doğru parola | alarm yok | alarm yok |

Son satır yamanmadı. Her başarılı girişi alarm saymak normal kullanımı da alarm yapar. Bu durumda ikinci doğrulama gerekir.

Kayıtlar `samples/atlatma_*.log` ve `samples/evasion_slow.log` dosyalarındadır. Görüntü `evidence/gun6/01-atlatma.png` dosyasındadır.

---

# Day 6 — Evasion record

No classmate pairing was done. The attempts were made alone on 26 December 2026, against my own tool.

The rules stayed in place. The log was not deleted. The tool was not stopped. Each attempt still had to finish with a successful login.

| Time | Attempt | First result | After the patch |
| --- | --- | --- | --- |
| 19:55 | Spread the attempts over 20 minutes | v1 missed it | v2 caught it |
| 19:56 | One night login from a new address | caught | caught |
| 19:56 | Split the failures across two addresses, succeed from the usual address | no alert | RULE-SPLIT-SOURCE caught it |
| 20:16 | Spread the failures across four addresses, succeed from the usual address | RULE-SPLIT-SOURCE caught it | caught |
| 19:56 | Familiar address, work hours, one correct password | no alert | no alert |

The last row was not patched. Alerting on every successful login would also flag normal use. In that case a second factor is needed.

The records are in `samples/atlatma_*.log` and `samples/evasion_slow.log`. The image is `evidence/gun6/01-atlatma.png`.

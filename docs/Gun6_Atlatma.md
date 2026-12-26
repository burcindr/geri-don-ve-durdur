# Gün 6 — Atlatma kaydı

Sınıf eşleşmesi yapılmadı. Denemeler 26 Aralık 2026’da tek başıma, kendi aracıma karşı yapıldı.

Kurallar korundu. Log silinmedi. Araç kapatılmadı. Giriş başarılı kalacak şekilde denendi.

| Saat | Deneme | İlk sonuç | Yama sonrası |
| --- | --- | --- | --- |
| 19:55 | Denemeleri 20 dakikaya yaymak | v1 kaçırdı | v2 yakaladı |
| 19:56 | Yeni adresten gece tek giriş | yakalandı | yakalandı |
| 19:56 | Hataları iki adrese bölmek, başarıyı tanıdık adresten yapmak | alarm yok | RULE-SPLIT-SOURCE yakaladı |
| 19:56 | Tanıdık adres, mesai saati, tek doğru parola | alarm yok | alarm yok |

Son satır yamanmadı. Her başarılı girişi alarm saymak normal kullanımı da alarm yapar. Bu durumda ikinci doğrulama gerekir.

Kayıtlar `samples/atlatma_*.log` ve `evidence/atlatma_*.json` dosyalarındadır.

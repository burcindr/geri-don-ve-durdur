# Geri Dön ve Durdur — Colonial Pipeline

Bu depo bireysel bitirme projesidir. Seçilen olay Colonial Pipeline, Mayıs 2021.

Araç SSH giriş kaydını okur ve şüpheli girişi JSON olarak yazar. Laboratuvar yalnızca `127.0.0.1:22022` adresinde açılır. Başka bir makineye bağlanmaz.

## Kurulum

Python 3.10 veya üstü.

```
python -m pip install -r requirements.txt
```

## Çalıştırma

```
python detector.py --input samples/attack.log --baseline samples/baseline.log --output evidence/attack-alerts.json
```

`--profile v1` ilk kuralları, `--profile v2` yamalı kuralları kullanır. Varsayılan `v2`.

Laboratuvar:

```
docker compose -f lab/docker-compose.yml up -d --build
python lab/replay.py
docker logs -t colonial-lab-ssh
```

`lab/replay.py` yalnızca `127.0.0.1` kabul eder. Lab kullanıcısı `labuser`, parola yalnızca bu laboratuvar içindir.

## Kurallar

| Kural | Tür | Ne arar |
| --- | --- | --- |
| RULE-FAIL-BURST | eşik | 10 dakikada aynı kaynaktan 5 başarısız giriş |
| RULE-SLOW-BURST | eşik | 120 dakikada aynı kaynaktan 4 başarısız giriş. v2 ile geldi |
| RULE-FAIL-THEN-SUCCESS | davranış | başarısız denemelerin ardından başarılı giriş |
| RULE-SPLIT-SOURCE | davranış | hatalar başka adreslerden gelir, başarı tanıdık adresten olur. v2 yaması |
| RULE-NEW-SOURCE | imza | hesabın daha önce kullanmadığı kaynak adresi |
| RULE-ODD-HOUR | davranış | 07:00-20:00 dışı başarılı giriş |
| RULE-DORMANT | davranış | 30 gündür girmeyen hesabın yeniden açılması |

Her alarmda zaman, kaynak, kural adı, ATT&CK kimliği, önem ve kanıt vardır.

## Test

```
python -m unittest discover -s tests -v
```

Saldırı kaydı alarm üretir. Normal kayıt üretmez. Yavaş deneme v1'i atlatır, v2 yakalar. Uzak adrese replay reddedilir.

## Bilinen sınırlar

Araç yalnızca bu log biçimini okur. VPN cihazının kendi kaydı farklıysa satır atlanır.

Parola doğruysa, kaynak adres tanıdıksa ve saat normalse araç bunu ayırt edemez. Colonial olayında kamuya yansıyan giriş de tek bir parola ile olmuştu. Bu yüzden asıl önlem çok faktörlü doğrulamadır. Araç onun yerine geçmez.

Örnek kayıtlardaki adresler belge adresidir: `192.0.2.0/24` ve `198.51.100.0/24`. Colonial Pipeline'ın gerçek adresleri değildir.

## Teslim dosyaları

- `docs/Gun1_Olay_Analiz_Raporu.pdf`
- `docs/Gun2_Saldiri_Adimlari.md`
- `docs/Tasarim.pdf`
- `docs/mimari.png`
- `docs/Gun5_Tespit_Sonuclari.md`
- `docs/Gun6_Atlatma.md`
- `docs/Final_Rapor.pdf`
- `docs/Sunum.pdf`
- `evidence/` ölçüm çıktıları ve gün 5 görüntüleri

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
python lab/yakala.py --output evidence/lab-normal.pcap --islem baseline
python lab/yakala.py --output evidence/lab-saldiri.pcap --islem replay
```

SSH kaydı `colonial-lab-log` kabında toplanır. `lab/replay.py` yalnızca `127.0.0.1` kabul eder. Lab kullanıcısı `labuser`, parola yalnızca bu laboratuvar içindir.

Ölçüm:

```
python olcum.py
```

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

Saldırı kaydı alarm üretir. Normal kayıt üretmez. Yavaş deneme v1'i atlatır, v2 yakalar. Uzak adrese replay reddedilir. `olcum.py` örnek kayıtlarda TPR 1.00, FPR 0.00 verdi.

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
- `evidence/lab-auth.log`, `evidence/lab-baseline.log`, `evidence/lab-toplanan.log`, `evidence/lab-alerts.json`
- `evidence/lab-normal.pcap`, `evidence/lab-saldiri.pcap`
- `evidence/gun5/` ve `evidence/gun6/` görüntüleri
- `olcum.py`

PDF raporların içinde önce Türkçe, sonra İngilizce metin vardır.

---

# Go Back and Stop — Colonial Pipeline

This repository is the individual graduation project. The selected incident is Colonial Pipeline, May 2021.

The tool reads the SSH login log and writes a suspicious login as JSON. The lab opens only on `127.0.0.1:22022`. It does not connect to another machine.

## Setup

Python 3.10 or newer.

```
python -m pip install -r requirements.txt
```

## Run

```
python detector.py --input samples/attack.log --baseline samples/baseline.log --output evidence/attack-alerts.json
```

`--profile v1` uses the first rules. `--profile v2` uses the patched rules. The default is `v2`.

Lab:

```
docker compose -f lab/docker-compose.yml up -d --build
python lab/yakala.py --output evidence/lab-normal.pcap --islem baseline
python lab/yakala.py --output evidence/lab-saldiri.pcap --islem replay
```

The SSH log is collected in the `colonial-lab-log` container. `lab/replay.py` accepts only `127.0.0.1`. The lab user is `labuser`. The password is only for this lab.

Measurement:

```
python olcum.py
```

## Rules

| Rule | Type | What it looks for |
| --- | --- | --- |
| RULE-FAIL-BURST | threshold | 5 failed logins from the same source in 10 minutes |
| RULE-SLOW-BURST | threshold | 4 failed logins from the same source in 120 minutes. Added in v2 |
| RULE-FAIL-THEN-SUCCESS | behaviour | a successful login after failed attempts |
| RULE-SPLIT-SOURCE | behaviour | failures come from other addresses, success comes from the usual address. v2 patch |
| RULE-NEW-SOURCE | signature | a source address the account has not used before |
| RULE-ODD-HOUR | behaviour | a successful login outside 07:00-20:00 |
| RULE-DORMANT | behaviour | an account that logs in again after 30 days |

Each alert has time, source, rule name, ATT&CK id, severity, and evidence.

## Test

```
python -m unittest discover -s tests -v
```

The attack log raises alerts. The normal log does not. The slow attempt bypasses v1 and is caught by v2. Replay to a remote address is rejected. On the sample logs, `olcum.py` gave TPR 1.00 and FPR 0.00.

## Known limits

The tool reads only this log format. If a VPN device writes a different record, the line is skipped.

If the password is correct, the source address is familiar, and the hour is normal, the tool cannot tell this apart. The public account of the Colonial login was also a single password. The real control is multi-factor authentication. The tool does not replace it.

Addresses in the sample logs are documentation addresses: `192.0.2.0/24` and `198.51.100.0/24`. They are not Colonial Pipeline's real addresses.

## Deliverables

- `docs/Gun1_Olay_Analiz_Raporu.pdf`
- `docs/Gun2_Saldiri_Adimlari.md`
- `docs/Tasarim.pdf`
- `docs/mimari.png`
- `docs/Gun5_Tespit_Sonuclari.md`
- `docs/Gun6_Atlatma.md`
- `docs/Final_Rapor.pdf`
- `docs/Sunum.pdf`
- `evidence/lab-auth.log`, `evidence/lab-baseline.log`, `evidence/lab-toplanan.log`, `evidence/lab-alerts.json`
- `evidence/lab-normal.pcap`, `evidence/lab-saldiri.pcap`
- `evidence/gun5/` and `evidence/gun6/` screenshots
- `olcum.py`

The PDF reports contain the Turkish text first, then the English text.

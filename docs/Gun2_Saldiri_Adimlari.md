# Gün 2 — Laboratuvar ve saldırı adımları

Bu adımlar yalnızca bu bilgisayardaki laboratuvar içindir. Başka bir adrese bağlanılmaz.

## Ortam

- Hedef: Docker içindeki SSH sunucusu
- Dışarıya açık adres: `127.0.0.1:22022`
- Kullanıcı: `labuser`
- İkinci doğrulama: yok
- Fidye yazılımı: çalıştırılmadı

## Adımlar

1. `docker compose -f lab/docker-compose.yml up -d --build`
2. `labuser` ile bir kez doğru giriş yapılır. Bu satır baseline olur.
3. `python lab/replay.py` beş kez yanlış parola dener, sonra doğru parolayla girer.
4. `docker logs -t colonial-lab-ssh` ile kayıt alınır.
5. Kayıtta `Failed password` ve `Accepted password` satırları durur.

## Kayıt

Canlı kayıt `evidence/lab-auth.log` dosyasındadır. Baseline `evidence/lab-baseline.log` dosyasındadır.

Replay betiği `127.0.0.1` dışındaki adresi reddeder.

---

# Day 2 — Lab and attack steps

These steps are only for the lab on this computer. No other address is used.

## Environment

- Target: SSH server inside Docker
- Address opened outside: `127.0.0.1:22022`
- User: `labuser`
- Second factor: none
- Ransomware: not run

## Steps

1. `docker compose -f lab/docker-compose.yml up -d --build`
2. Log in once with the correct `labuser` password. This line becomes the baseline.
3. `python lab/replay.py` tries five wrong passwords, then logs in with the correct password.
4. Take the log with `docker logs -t colonial-lab-ssh`.
5. The log keeps the `Failed password` and `Accepted password` lines.

## Record

The live log is in `evidence/lab-auth.log`. The baseline is in `evidence/lab-baseline.log`.

The replay script rejects any address other than `127.0.0.1`.

FROM debian:bookworm-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends openssh-server rsyslog \
    && rm -rf /var/lib/apt/lists/* \
    && useradd -m -s /bin/bash labuser \
    && echo "labuser:LabOnly-2026" | chpasswd \
    && mkdir -p /var/run/sshd

RUN printf '%s\n' \
    'Port 22' \
    'PasswordAuthentication yes' \
    'KbdInteractiveAuthentication no' \
    'PermitRootLogin no' \
    'UsePAM no' \
    'SyslogFacility AUTH' \
    > /etc/ssh/sshd_config

COPY rsyslog-ssh.conf /etc/rsyslog.d/ssh-forward.conf
COPY baslat.sh /baslat.sh
RUN chmod +x /baslat.sh

EXPOSE 22
CMD ["/baslat.sh"]

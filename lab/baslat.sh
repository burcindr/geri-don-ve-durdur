#!/bin/sh
mkdir -p /var/run/sshd
rsyslogd
exec /usr/sbin/sshd -D

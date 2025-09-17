#!/bin/bash

ufw --force reset
ufw default deny incoming
ufw default deny outgoing
# SFTP/SSH
ufw allow from 192.168.1.138 to any port 22 proto tcp
# SMB
ufw allow from 192.168.1.138 to any port 445 proto tcp
# SNMP
ufw allow from 192.168.1.138 to any port 161 proto udp
# Rango 31010-31110 (TCP)
ufw allow from 192.168.1.138 to any proto tcp port 31010:31110
# Rango 50505-50509
ufw allow from 192.168.1.138 to any proto 50505:50509 tcp port
ufw allow from 192.168.1.138 to any proto 50505:50509 udp port
# Permitir desde 172.16.2.201
ufw allow from 172.16.2.201 to any port 4444 proto udp
ufw allow from 172.16.2.201 to any port 139 proto tcp
ufw allow from 172.16.2.201 to any port 445 proto tcp
ufw allow from 172.16.2.201 to any port 3389 proto tcp
# SMTP
ufw allow 25/tcp
# IMAP
ufw allow 110/tcp
# POP3
ufw allow 143/tcp
# MySQL/MariaDB (3306) desde la subred
ufw allow from 192.168.1.0 to any port 3306 proto tcp
# Habilitar UFW y mostrar reglas
ufw --force enable
ufw status verbose

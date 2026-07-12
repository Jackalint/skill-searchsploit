---
tool: searchsploit
check: command -v searchsploit >/dev/null && test -d /opt/exploitdb/exploits
install: sudo bash -c 'set -e && apt update && apt install -y git jq libxml2-utils && git clone --depth 1 https://gitlab.com/exploit-database/exploitdb.git /opt/exploitdb && ln -sf /opt/exploitdb/searchsploit /usr/local/bin/searchsploit && ln -sf /opt/exploitdb/.searchsploit_rc /etc/searchsploit_rc && ln -sf /etc/searchsploit_rc /root/.searchsploit_rc'
uninstall: sudo bash -c 'rm -rf /opt/exploitdb && rm -f /usr/local/bin/searchsploit /etc/searchsploit_rc /root/.searchsploit_rc'
timeout: 1800
startup_message: Initial clone of the Exploit-DB is multi-GB and may take several minutes. After install, refresh with `git -C /opt/exploitdb pull` (the `-u` flag expects apt-managed installs).
---

<div align="center">

# `searchsploit`

### Searchsploit

_Offline Exploit-DB CLI search by keyword, CVE, or nmap XML — returns local exploit paths, EDB-IDs, and exploit source_

[![MITRE ATT&CK](https://img.shields.io/static/v1?label=MITRE+ATT%26CK&message=Reconnaissance&color=e63946&style=for-the-badge)](https://attack.mitre.org/tactics/TA0043/) ![approval](https://img.shields.io/static/v1?label=approval&message=not+required&color=success&style=for-the-badge) ![root](https://img.shields.io/static/v1?label=root&message=conditional&color=orange&style=for-the-badge)

</div>

---

## Overview

Offline keyword / CVE search over the local Exploit-DB archive. Read-only by
default; the `update` parameter requires write access to /opt/exploitdb and
triggers a sudo prompt.

## At a Glance

| Property | Value |
| :--- | :--- |
| **MITRE ATT&CK Tactic** | [Reconnaissance](https://attack.mitre.org/tactics/TA0043/) (`TA0043`) |
| **Requires Approval** | No |
| **Requires Root** | Conditional |
| **Install Timeout** | `1800s` |

## Installation

<details open>
<summary><b>&nbsp;Install</b></summary>

```bash
sudo bash -c 'set -e && apt update && apt install -y git jq libxml2-utils && git clone --depth 1 https://gitlab.com/exploit-database/exploitdb.git /opt/exploitdb && ln -sf /opt/exploitdb/searchsploit /usr/local/bin/searchsploit && ln -sf /opt/exploitdb/.searchsploit_rc /etc/searchsploit_rc && ln -sf /etc/searchsploit_rc /root/.searchsploit_rc'
```

</details>

<details>
<summary><b>&nbsp;Verify installation</b></summary>

```bash
command -v searchsploit >/dev/null && test -d /opt/exploitdb/exploits
```

</details>

<details>
<summary><b>&nbsp;Uninstall</b></summary>

```bash
sudo bash -c 'rm -rf /opt/exploitdb && rm -f /usr/local/bin/searchsploit /etc/searchsploit_rc /root/.searchsploit_rc'
```

</details>

> [!NOTE]
> Initial clone of the Exploit-DB is multi-GB and may take several minutes. After install, refresh with `git -C /opt/exploitdb pull` (the `-u` flag expects apt-managed installs).

## Documentation

| File | Contents |
| :--- | :--- |
| [`SKILL.md`](SKILL.md) | Parameter reference, returns, examples, edge cases |
| [`INSTALL.md`](INSTALL.md) | Install / uninstall pipeline |
| [`handler.py`](handler.py) | Python implementation |

---

<div align="center">

<sub>Part of the <b>OpenWar</b> <code>skills/tools</code> collection</sub>

</div>

---
name: searchsploit
description: "Offline Exploit-DB CLI search by keyword, CVE, or nmap XML — returns local exploit paths, EDB-IDs, and exploit source"
requires: {}
requires_approval: false
requires_root: conditional
---

Offline keyword / CVE search over the local Exploit-DB archive. Read-only by
default; the `update` parameter requires write access to /opt/exploitdb and
triggers a sudo prompt.

## Parameters
- `query` (optional, string) — search term (software name, keyword, version). Required unless `cve`, `examine`, `mirror_id`, `nmap_xml`, or `update` is set.
- `cve` (optional, string) — filter by CVE number; accepts with or without "CVE-" prefix (e.g. "2021-4034" or "CVE-2021-4034"). May be combined with `query` to narrow further.
- `exact` (optional, boolean, default: false) — exact EXPLOIT-DB-style match (`-e`). Ignored if `examine`, `mirror_id`, or `nmap_xml` is set.
- `title_only` (optional, boolean, default: false) — search the exploit title only, not the full path (`-t`). Ignored if `examine`, `mirror_id`, or `nmap_xml` is set.
- `case_sensitive` (optional, boolean, default: false) — case-sensitive search (`-c`). Ignored if `examine`, `mirror_id`, or `nmap_xml` is set.
- `strict` (optional, boolean, default: false) — disable fuzzy version matching (`-s`). Ignored if `examine`, `mirror_id`, or `nmap_xml` is set.
- `platform` (optional, string) — filter by platform (e.g. "linux", "windows", "php"); appended as an extra search token. Ignored if `examine`, `mirror_id`, or `nmap_xml` is set.
- `type` (optional, string) — filter by exploit type: remote, local, webapps, dos, shellcode; appended as an extra search token. Ignored if `examine`, `mirror_id`, or `nmap_xml` is set.
- `exclude` (optional, string) — pipe-separated pattern to filter out of results (e.g. "PoC|/dos/"). Ignored if `examine`, `mirror_id`, or `nmap_xml` is set.
- `json` (optional, boolean, default: false) — return JSON output (`-j`) instead of the column-truncated table. Ignored if `examine`, `mirror_id`, or `nmap_xml` is set.
- `www` (optional, boolean, default: false) — include exploit-db.com URLs in results (`-w`). Ignored if `examine`, `mirror_id`, or `nmap_xml` is set.
- `show_id` (optional, boolean, default: false) — show EDB-ID column (`--id`). Ignored if `examine`, `mirror_id`, or `nmap_xml` is set.
- `verbose` (optional, boolean, default: false) — verbose output (`-v`). Ignored if `examine`, `mirror_id`, or `nmap_xml` is set.
- `show_path` (optional, boolean, default: false) — also list the full filesystem path for each match (`-p`).
- `mirror_id` (optional, integer) — copy a specific exploit (by EDB-ID) to the current working directory (`-m <id>`).
- `examine` (optional, integer) — print the contents of a specific exploit by EDB-ID (`-x <id>`).
- `nmap_xml` (optional, string) — path to an nmap XML scan file; cross-references detected services to known exploits (`--nmap <file>`).
- `update` (optional, boolean, default: false) — update the local exploit database. Writes to /opt/exploitdb, so this branch runs `searchsploit -u` through the gateway's operator-present elevation flow (sudo); it returns SUDO_NEEDED only if the operator declines. Note: `-u` expects an apt-managed install; on this skill's git-clone install (see INSTALL.md) it may not detect updates correctly — prefer `git -C /opt/exploitdb pull` if `update=true` reports no changes unexpectedly.
- `timeout` (optional, integer, default: 30) — subprocess timeout in seconds. Bump for `nmap_xml` (large scans) or `update`.

## Elevation
- update truthy

## Returns
A string with matching exploits (title, EDB-ID, path, date) or — for `examine` — the raw exploit source. Truncated to ~5000 chars with a trailing notice if longer.

## Notes
- Installed via git clone of gitlab.com/exploit-database/exploitdb into /opt/exploitdb. JSON mode requires `jq`, nmap mode requires `libxml2-utils` — both pulled in by INSTALL.md.
- Refresh the database with the `update` parameter (runs `searchsploit -u`) or run `git -C /opt/exploitdb pull` manually. Since this skill installs via git clone rather than apt, `-u` is not guaranteed to detect the install correctly — `git pull` is the more reliable refresh path.
- Exploit files live under `/opt/exploitdb/exploits/`.
- `mirror_id` and `examine` need an EDB-ID (integer), not a keyword.

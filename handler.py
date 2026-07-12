import subprocess

from modules.log_bridge import log_error
from modules.elevate import run_maybe_elevated
from modules.attack_gateway.constants import SUDO_NEEDED


def handle_searchsploit(args: dict) -> str:
    query = args.get("query", "") or ""
    cve = args.get("cve", "") or ""
    exact = bool(args.get("exact", False))
    title_only = bool(args.get("title_only", False))
    case_sensitive = bool(args.get("case_sensitive", False))
    strict = bool(args.get("strict", False))
    platform = args.get("platform", "") or ""
    exploit_type = args.get("type", "") or ""
    exclude = args.get("exclude", "") or ""
    want_json = bool(args.get("json", False))
    www = bool(args.get("www", False))
    show_id = bool(args.get("show_id", False))
    verbose = bool(args.get("verbose", False))
    show_path = bool(args.get("show_path", False))
    mirror_id = args.get("mirror_id")
    examine = args.get("examine")
    nmap_xml = args.get("nmap_xml", "") or ""
    update = bool(args.get("update", False))
    try:
        timeout = int(args.get("timeout", 30) or 30)
    except (TypeError, ValueError):
        return "Error: timeout must be an integer"

    # Update branch — writes to /opt/exploitdb, so run `searchsploit -u` through
    # the shared elevation facade (operator-present sudo, warm-once). Returns
    # SUDO_NEEDED only if the operator declines.
    if update:
        try:
            result = run_maybe_elevated(
                ["searchsploit", "-u"],
                need_root=bool(args.get("_need_root", True)),
                timeout=timeout,
                return_completed=True,
            )
        except FileNotFoundError:
            return (
                "Error: searchsploit not found. Install via the skill's INSTALL.md "
                "(clones exploitdb into /opt/exploitdb)."
            )
        except subprocess.TimeoutExpired:
            return f"Error: searchsploit update timed out after {timeout}s."
        if isinstance(result, str):              # SUDO_NEEDED / ERR_SUDO_*
            return result
        out = (result.stdout or "").strip()
        err = (result.stderr or "").strip()
        if err:
            out = (out + "\n\n[stderr]\n" + err).strip()
        if not out:
            out = ("searchsploit database updated." if result.returncode == 0
                   else f"searchsploit update exited {result.returncode}")
        if len(out) > 5000:
            return out[:5000] + f"\n... (truncated, {len(out) - 5000} more chars)"
        return out

    # Branches that don't need a query
    cmd = ["searchsploit"]

    try:
        if examine is not None:
            cmd.extend(["-x", str(int(examine))])
        elif mirror_id is not None:
            cmd.extend(["-m", str(int(mirror_id))])
        elif nmap_xml:
            cmd.extend(["--nmap", nmap_xml])
        else:
            if not query and not cve:
                return (
                    "Error: one of 'query', 'cve', 'examine', 'mirror_id', "
                    "'nmap_xml', or 'update' is required"
                )

            # Search flags
            if case_sensitive:
                cmd.append("-c")
            if strict:
                cmd.append("-s")
            if title_only:
                cmd.append("-t")
            if www:
                cmd.append("-w")
            if show_id:
                cmd.append("--id")
            if verbose:
                cmd.append("-v")
            if want_json:
                cmd.append("-j")
            # searchsploit has no --platform / --type flags; these are filtered
            # by appending the token to the search query (Platform/Type columns
            # are indexed alongside the title).
            extra_query_tokens = []
            if platform:
                extra_query_tokens.append(platform)
            if exploit_type:
                extra_query_tokens.append(exploit_type)
            # --exclude requires the "--exclude=value" form (not space-separated)
            if exclude:
                cmd.append(f"--exclude={exclude}")

            if cve:
                # Strip optional "CVE-" prefix
                cve_norm = cve.upper()
                if cve_norm.startswith("CVE-"):
                    cve_norm = cve_norm[4:]
                cmd.extend(["--cve", cve_norm])

            if query:
                if exact:
                    cmd.extend(["-e", query])
                else:
                    # Pass the query as a separate argv item (no shell)
                    cmd.append(query)

            # Append platform/type tokens to the search terms (searchsploit
            # treats positional args as additional grep terms).
            for tok in extra_query_tokens:
                cmd.append(tok)
    except (TypeError, ValueError) as e:
        return f"Error: invalid argument: {e}"

    try:
        result = subprocess.run(
            cmd,
            shell=False,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        output = (result.stdout or "").strip()
        stderr = (result.stderr or "").strip()

        # Optional follow-up: --path listing for the same query
        if show_path and query and examine is None and mirror_id is None and not nmap_xml:
            path_cmd = ["searchsploit", "-p", query]
            try:
                paths = subprocess.run(
                    path_cmd,
                    shell=False,
                    capture_output=True,
                    text=True,
                    timeout=timeout,
                )
                if paths.stdout and paths.stdout.strip():
                    output += "\n\nFile paths:\n" + paths.stdout.strip()
            except subprocess.TimeoutExpired:
                output += "\n\n(path lookup timed out)"

        if not output and not stderr:
            target = query or cve or (str(examine) if examine is not None else "") \
                or (str(mirror_id) if mirror_id is not None else "") or nmap_xml
            return f"No exploits found matching: {target}"

        if stderr:
            output = (output + "\n\n[stderr]\n" + stderr).strip()

        if len(output) > 5000:
            remainder = len(output) - 5000
            return output[:5000] + f"\n... (truncated, {remainder} more chars)"
        return output
    except subprocess.TimeoutExpired:
        return f"Error: searchsploit timed out after {timeout}s."
    except FileNotFoundError:
        return (
            "Error: searchsploit not found. Install via the skill's INSTALL.md "
            "(clones exploitdb into /opt/exploitdb)."
        )
    except Exception as e:
        log_error("searchsploit handler failed", exception=e, extra={"query": query, "cve": cve})
        return f"Error running searchsploit: {e}"

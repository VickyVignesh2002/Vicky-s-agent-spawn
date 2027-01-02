"""Open input.html safely. Runs on this laptop only and stops when you press Finish.

Keys go to Windows Credential Manager. Other answers go to config/profile.local.yaml, which Git ignores.
"""
import http.server
import json
import pathlib
import secrets
import sys
import threading
import webbrowser

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from guard.rules import find_secrets  # noqa: E402
from vault import vault  # noqa: E402

PROFILE = ROOT / "config" / "profile.local.yaml"
CSP = "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'; form-action 'none'; base-uri 'none'; frame-ancestors 'none'"


def read_profile():
    return (yaml.safe_load(PROFILE.read_text(encoding="utf-8")) or {}) if PROFILE.exists() else {}


def save(data):
    """Save keys and answers. Returns (saved key names, problems). Values are never returned."""
    done, problems = [], []
    for name, value in (data.get("keys") or {}).items():
        if not str(value).strip():
            continue
        try:
            vault.put(name, str(value))
            done.append(name)
        except ValueError as e:
            problems.append(str(e))
    answers = data.get("answers")
    if isinstance(answers, dict):
        clean = {str(k)[:60]: str(v).strip()[:4000] for k, v in answers.items()}
        hit = [k for k, v in clean.items() if {"API key", "private key"} & set(find_secrets(v))
               or any(w in v.lower() for w in ("-----begin", "nvapi-", "gsk_", "lsv2_", "sk-or-", "hf_"))]
        if hit:
            problems.append("These answers look like keys and were not saved: " + ", ".join(hit))
        merged = {**read_profile(), **{k: v for k, v in clean.items() if k not in hit}}
        PROFILE.write_text("# Your answers from input.html. Not in Git. No keys here.\n"
                           + yaml.safe_dump(merged, allow_unicode=True, sort_keys=True), encoding="utf-8")
    return done, problems


def make_server(port=0, token=None):
    token = token or secrets.token_urlsafe(32)

    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def trusted_host(self):
            return self.headers.get("Host") == f"127.0.0.1:{self.server.server_port}"

        def reply(self, code, body, kind="application/json"):
            raw = body if isinstance(body, bytes) else json.dumps(body).encode()
            self.send_response(code)
            for k, v in {"Content-Type": kind, "Content-Length": str(len(raw)), "Cache-Control": "no-store",
                         "Content-Security-Policy": CSP, "Referrer-Policy": "no-referrer",
                         "X-Content-Type-Options": "nosniff"}.items():
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            path, _, query = self.path.partition("?")
            if not self.trusted_host() or path != "/":
                return self.reply(404, {"error": "not found"})
            page = (ROOT / "input.html").read_text(encoding="utf-8")
            if secrets.compare_digest(query, f"t={token}"):
                page = page.replace('name="hive-token" content=""', f'name="hive-token" content="{token}"')
            self.reply(200, page.encode(), "text/html; charset=utf-8")

        def do_POST(self):
            try:
                length = int(self.headers.get("Content-Length") or 0)
            except ValueError:
                length = -1
            if not 0 <= length <= 200_000:
                return self.reply(413, {"error": "too large"})
            raw = self.rfile.read(length)    # read before refusing, or Windows may cut the connection before our answer
            if not self.trusted_host() or not secrets.compare_digest(self.headers.get("X-Hive-Token", ""), token):
                return self.reply(403, {"error": "not allowed"})
            try:
                data = json.loads(raw or b"{}")
            except ValueError:
                return self.reply(400, {"error": "bad request"})
            if self.path == "/status":
                return self.reply(200, {"keys": vault.status(), "answers": read_profile()})
            if self.path == "/save":
                done, problems = save(data)
                return self.reply(200, {"saved": done, "problems": problems, "keys": vault.status()})
            if self.path == "/remove":
                try:
                    vault.remove(str(data.get("name")))
                except ValueError as e:
                    return self.reply(400, {"error": str(e)})
                return self.reply(200, {"keys": vault.status()})
            if self.path == "/finish":
                self.reply(200, {"ok": True})
                return threading.Thread(target=self.server.shutdown, daemon=True).start()
            self.reply(404, {"error": "not found"})

    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler)
    return server, token


def main():
    server, token = make_server()
    url = f"http://127.0.0.1:{server.server_port}/?t={token}"
    print("Your input page is opening in the browser. Press Finish there when you are done.")
    webbrowser.open(url)
    timer = threading.Timer(3600, server.shutdown)
    timer.daemon = True
    timer.start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    print("Input page closed.")


if __name__ == "__main__":
    main()

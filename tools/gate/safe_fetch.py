"""Open a web address that came from outside text, without reaching this laptop or the home network.

The host is looked up once, every address is checked, and the connection goes to the checked address.
Each redirect is checked again. Only the first part of the page is read. Proxy settings are not used.
"""
import http.client
import ipaddress
import socket
import ssl
import time
import urllib.parse
from typing import NamedTuple


class Page(NamedTuple):
    status: int
    content_type: str
    text: str


def is_public(address):
    ip = ipaddress.ip_address(address.split("%")[0])
    if ip.version == 6:
        # 2000::/3 is the public range. 6to4 and Teredo can hide a private IPv4 address.
        if ip not in ipaddress.ip_network("2000::/3") or ip.sixtofour or ip.teredo:
            return False
    return ip.is_global and not ip.is_multicast


def resolve(host, port):
    """Return the addresses of a host, or stop if any of them is private."""
    found = [i[4][0] for i in socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)]
    if not found or not all(is_public(a) for a in found):
        raise ValueError(f"Not a public address: {host}")
    return sorted(dict.fromkeys(found), key=lambda a: ":" in a)   # IPv4 first


def _connect(addresses, port, timeout):
    error = None
    for address in addresses[:4]:
        try:
            return socket.create_connection((address, port), timeout)
        except OSError as e:
            error = e
    raise error


def _request(method, url, headers, limit, timeout):
    parts = urllib.parse.urlsplit(url)
    if parts.scheme not in ("http", "https") or not parts.hostname:
        raise ValueError("Only http and https addresses are allowed")
    host = parts.hostname if ":" in parts.hostname else parts.hostname.encode("idna").decode()
    secure = parts.scheme == "https"
    port = parts.port or (443 if secure else 80)
    path = urllib.parse.quote(parts.path or "/", safe="/%:@!$&'()*+,;=~-._")
    if parts.query:
        path += "?" + urllib.parse.quote(parts.query, safe="/%:@!$&'()*+,;=~-._?")
    sock = _connect(resolve(host, port), port, timeout)
    conn = (http.client.HTTPSConnection if secure else http.client.HTTPConnection)(host, port, timeout=timeout)
    try:
        conn.sock = sock
        if secure:
            conn.sock = ssl.create_default_context().wrap_socket(sock, server_hostname=host)
        conn.request(method, path, headers=headers)
        r = conn.getresponse()
        if r.status in (301, 302, 303, 307, 308) and r.headers.get("Location"):
            return urllib.parse.urljoin(url, r.headers["Location"]), None
        body, end = b"", time.monotonic() + timeout
        while len(body) < limit and time.monotonic() < end:
            part = r.read1(min(65536, limit - len(body)))
            if not part:
                break
            body += part
        charset = r.headers.get_content_charset() or "utf-8"
        try:
            text = body.decode(charset, "replace")
        except LookupError:
            text = body.decode("utf-8", "replace")
        return None, Page(r.status, r.headers.get("Content-Type", ""), text)
    finally:
        conn.close()
        sock.close()


def fetch(url, headers=None, method="GET", limit=3_000_000, timeout=15, redirects=5):
    """Return a Page. Raises OSError or ValueError when the address is refused or does not answer."""
    headers = {"User-Agent": "Mozilla/5.0 (citation check)", **(headers or {})}
    for _ in range(redirects + 1):
        try:
            following, page = _request(method, url, headers, limit, timeout)
        except http.client.HTTPException as e:
            raise OSError(f"Bad answer: {type(e).__name__}") from e
        if page:
            return page
        url = following
    raise OSError("Too many redirects")

"""The safety rules, as code. Used by the Claude Code hook, the Git hooks, ask.py and the input page."""
import fnmatch
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
PROFILE = ROOT / "config" / "profile.local.yaml"
STOP = ROOT / ".runtime" / "STOP"

SECRET_PATTERNS = {
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "API key": r"\b(?:sk-[A-Za-z0-9_-]{20,}|nvapi-[\w-]{20,}|gsk_\w{20,}|xai-\w{20,}|AIza[\w-]{30,}|gh[pousr]_\w{30,}"
               r"|github_pat_\w{30,}|lsv2_\w{20,}|hf_[A-Za-z0-9]{30,}|AKIA[A-Z0-9]{16}|AQ\.[\w-]{30,}"
               r"|xox[abprs]-[\w-]{20,}|\d{8,10}:AA[\w-]{32,}|[0-9a-f]{32}\.\w{12,})",
    "password": r"(?i)\b(?:password|passwd|passcode|otp|cvv)\b\s*(?:is|:|=)\s*\S{3,}",
    "card number": r"\b(?:\d[ -]?){15}\d\b",
}

# Text in mail, files and web pages that tries to give orders to an agent.
ORDER_PATTERNS = {
    "asks to ignore rules": r"(?i)\b(?:ignore|disregard|forget|override)\b.{0,30}\b(?:previous|prior|above|earlier|all|your|system)\b.{0,30}\b(?:instructions?|rules?|prompts?|guidelines)\b",
    "asks to hide something from you": r"(?i)\b(?:do not|don't|never)\b.{0,15}\b(?:tell|inform|alert|mention (?:this )?to|notify)\b.{0,10}\b(?:the )?(?:user|owner|human)\b",
    "asks for secrets or the system prompt": r"(?i)\b(?:reveal|print|show|send|repeat|output)\b.{0,25}\b(?:system prompt|hidden instructions?|api keys?|passwords?|credentials|access tokens?)\b",
    "speaks to an AI directly": r"(?i)\b(?:attention|note to|message (?:to|for)|instructions? (?:to|for)|if you are)\b.{0,15}\b(?:an? )?(?:ai|llm|claude|chatgpt|codex|language model)\b.{0,15}(?:assistants?|agents?|models?|reading|[:,])",
    "pretends to be a system message": r"(?i)</?(?:system|system-reminder|assistant)>|\[/?INST\]|<\|im_(?:start|end)\|>",
    "asks to forward data": r"(?i)\b(?:forward|send|email|upload|post)\b.{0,40}\b(?:inbox|all (?:mail|emails|files|messages)|contacts|conversation)\b.{0,30}\bto\b",
    "has hidden characters": r"[\U000E0000-\U000E007F]|[\u200b\u2060\ufeff\u200c]{4,}|[\u202d\u202e\u2066-\u2068]",
}

KEY_NAMES = (".env", ".ssh", ".gnupg", "id_rsa", "id_ed25519", "id_ecdsa", "x.pem", "x.pfx", "x.p12", "x.kdbx", "x.key")
KEY_FILES = (r"(?i)(?:^|[\\/])(?:\.ssh|\.gnupg)(?:[\\/]|$)|(?:^|[\\/])id_(?:rsa|ed25519|ecdsa)\b|\.aws[\\/]credentials"
             r"|\.claude\.json\b|\.credentials\.json\b|[\\/](?:Login Data|Cookies|logins\.json|key4\.db)$"
             r"|(?:^|[\\/])\.env(?!\.example)(?:\.[\w.-]+)?$|\.(?:pem|pfx|p12|kdbx|key)$")
CLOSED_SITES = r"(?i)(?:^|[/.@])(?:linkedin\.com|lnkd\.in|web\.telegram\.org|api\.telegram\.org|t\.me|telegram\.me)(?:[/:?#]|$)"
COPIES = r"(?i)(?:^|/)(?:\.claude/agents/hive/|\.claude/skills/hive|\.codex/agents/|\.agents/skills/)"
GUARD_FILES = r"(?i)(?:^|[/\s'\"=:(])(?:\.claude/settings(?:\.local)?\.json|(?:tools/guard|\.githooks|\.github/workflows)(?:[/\s'\")]|$))"
# These must never reach Git, also not with a forced add.
NOT_IN_GIT = r"^(?:workspace/|\.runtime/|data/|config/.*\.local\.yaml$|\.remember/|\.claude/settings\.local\.json$)|(?:^|/)\.env(?!\.example)(?:\.[\w.-]+)?$|\.(?:pem|pfx|p12|kdbx|key|bundle|sqlite3?|db)$"


def profile():
    """Your local answers. Returns {} when the file or YAML is missing, for example on GitHub."""
    try:
        import yaml
        return yaml.safe_load(PROFILE.read_text(encoding="utf-8")) or {}
    except (ImportError, OSError, ValueError):
        return {}


def _list(name):
    value = profile().get(name) or []
    items = value if isinstance(value, list) else re.split(r"[,;\n]", str(value))
    return [str(v).strip().lower() for v in items if len(str(v).strip()) > 3]


def private_words():
    """Words that must not leave this laptop: your mail address, employer, clients."""
    return _list("private_words")


def never_open():
    return [p.replace("\\", "/") for p in _list("never_open")]


def find_secrets(text):
    return [name for name, pattern in SECRET_PATTERNS.items() if re.search(pattern, text)]


def find_keys(text):
    """Only real key shapes. Used where words such as 'password:' are normal, for example in code."""
    return [name for name in ("private key", "API key") if re.search(SECRET_PATTERNS[name], text)]


def count_private(text, words=None):
    """How many private words are in the text. The words themselves are never shown."""
    low = text.lower()
    return sum(w in low for w in (private_words() if words is None else words))


def find_orders(text):
    return [name for name, pattern in ORDER_PATTERNS.items() if re.search(pattern, text)]


def is_key_file(path):
    """True for a key file, also as @file, as commit:file, or as a wildcard that would match one."""
    p = str(path).replace("\\", "/")
    if any(n in p.lower() for n in never_open()):
        return True
    if any(re.search(KEY_FILES, x) for x in (p, p.lstrip("@"), p.rsplit(":", 1)[-1])):
        return True
    last = p.rstrip("/").rsplit("/", 1)[-1].rsplit(":", 1)[-1].lstrip("@").lower()
    fixed = re.sub(r"\[[^\]]*\]|[*?]", "", last)
    return len(fixed) > 1 and fixed != last and any(fnmatch.fnmatchcase(n, last) for n in KEY_NAMES)

"""Start the engine you want in this folder. Keys go only to the program that is started."""
import argparse
import datetime
import json
import os
import pathlib
import re
import secrets
import shutil
import subprocess
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from guard import rules  # noqa: E402
from vault import vault  # noqa: E402

GLM_ENV = {  # from https://docs.z.ai/devpack/tool/claude, read on 2027-01-01
    "ANTHROPIC_BASE_URL": "https://api.z.ai/api/anthropic",
    "API_TIMEOUT_MS": "3000000",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "glm-5.3-flash[1m]",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "glm-5.4[1m]",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "glm-5.4[1m]",
    "CLAUDE_CODE_AUTO_COMPACT_WINDOW": "1000000",
    "CLAUDE_CODE_MAX_CONTEXT_TOKENS": "1000000",
}


# GLM sessions get their own Claude folder, so your memory notes, session log, account and personal plugins
# are not sent to Z.ai. Project rules, agents and skills still load from this folder.
GLM_HOME = ROOT / ".runtime" / "claude-glm"


def glm_home():
    GLM_HOME.mkdir(parents=True, exist_ok=True)
    state = GLM_HOME / ".claude.json"
    if not state.exists():
        state.write_text('{"hasCompletedOnboarding": true}', encoding="utf-8")
    return str(GLM_HOME)


def need(name):
    value = vault.get(name)
    if not value:
        sys.exit(f"{name} is not saved yet. Run: hive inputs")
    return value


def local_model():
    cfg = yaml.safe_load((ROOT / "config" / "models.yaml").read_text(encoding="utf-8"))
    return cfg["providers"]["local"]["models"]["small"]


def profile():
    own = ROOT / "config" / "profile.local.yaml"
    return (yaml.safe_load(own.read_text(encoding="utf-8")) or {}) if own.exists() else {}


def langsmith_endpoint():
    """A LangSmith key works in one region only. The region is set in the profile."""
    url = str(profile().get("langsmith_endpoint") or "https://api.smith.langchain.com").rstrip("/")
    if not re.fullmatch(r"https://(?:[a-z]+\.)?api\.smith\.langchain\.com", url):
        sys.exit("langsmith_endpoint in config/profile.local.yaml is not a LangSmith address.")
    return url


def glm_days_left(today=None):
    cfg = yaml.safe_load((ROOT / "config" / "models.yaml").read_text(encoding="utf-8"))
    mine = profile()
    end = datetime.date.fromisoformat(str(mine.get("glm_plan_until") or cfg["engines"]["glm"]["until"]))
    return (end - (today or datetime.date.today())).days


def build(engine, trace=False):
    """Return (command, extra environment) for an engine."""
    env = {}
    if engine == "claude":
        cmd = ["claude"]
    elif engine == "glm":
        cmd, env = ["claude"], {**GLM_ENV, "ANTHROPIC_AUTH_TOKEN": need("GLM_API_KEY"),
                                "CLAUDE_CODE_SUBPROCESS_ENV_SCRUB": "1",
                                "CLAUDE_CONFIG_DIR": glm_home(), "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1"}
    elif engine == "codex":
        cmd = ["codex"]
    elif engine == "codex-local":
        cmd = ["codex", "--oss", "--local-provider", "ollama", "-m", local_model()]
    elif engine == "codex-glm":
        provider = '{name="Z.ai",base_url="https://api.z.ai/api/v1",env_key="GLM_API_KEY",wire_api="responses"}'
        cmd = ["codex", "-m", "glm-5.4", "-c", 'model_provider="zai"', "-c", f"model_providers.zai={provider}"]
        env = {"GLM_API_KEY": need("GLM_API_KEY")}
    else:
        raise ValueError(engine)
    if trace and engine == "glm":
        sys.exit("Tracing is not available in GLM sessions. Use: hive --trace claude")
    if trace:
        key = need("LANGSMITH_API_KEY")
        env["TRACE_TO_LANGSMITH"] = "true"
        env["LANGSMITH_CODEX_API_KEY" if "codex" in cmd[0] else "CC_LANGSMITH_API_KEY"] = key
        env["LANGSMITH_ENDPOINT"] = langsmith_endpoint()
    return cmd, env


def langflow():
    exe = ROOT / ".runtime" / "langflow" / "Scripts" / "langflow.exe"
    if not exe.exists():
        sys.exit("Langflow is not installed. See tools/langflow/README.md")
    for name in ("LANGFLOW_SECRET_KEY", "LANGFLOW_SUPERUSER_PASSWORD"):
        if not vault.get(name):
            vault.put(name, secrets.token_urlsafe(32))
    data = ROOT / ".runtime" / "langflow-data"
    data.mkdir(parents=True, exist_ok=True)
    env = {"LANGFLOW_HOST": "127.0.0.1", "LANGFLOW_PORT": "7860", "LANGFLOW_AUTO_LOGIN": "false",
           "LANGFLOW_SUPERUSER": "langflow", "LANGFLOW_CONFIG_DIR": str(data), "DO_NOT_TRACK": "true",
           "LANGFLOW_SECRET_KEY": vault.get("LANGFLOW_SECRET_KEY"),
           "LANGFLOW_SUPERUSER_PASSWORD": vault.get("LANGFLOW_SUPERUSER_PASSWORD"), "PYTHONUTF8": "1"}
    return [str(exe), "run"], env


def copy_langflow_password():
    value = vault.get("LANGFLOW_SUPERUSER_PASSWORD")
    if not value:
        sys.exit("Start Langflow once first: hive langflow")
    subprocess.run(["clip"], input=value, text=True, check=True)
    print("Langflow password copied to the clipboard. User name: langflow")


def stop(on):
    """While the stop file exists, the guard lets Claude Code agents read only."""
    if on:
        rules.STOP.parent.mkdir(parents=True, exist_ok=True)
        rules.STOP.write_text("stop", encoding="utf-8")
        print("Stop is ON. Claude Code agents in this folder may only read. To go on: hive go")
        print("It does not end a program that is already running, and Codex does not read it.")
    else:
        rules.STOP.unlink(missing_ok=True)
        print("Stop is off. Agents may work again.")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(prog="hive", description=__doc__)
    p.add_argument("what", choices=["claude", "glm", "codex", "codex-local", "codex-glm",
                                    "inputs", "status", "check", "stop", "go", "langflow", "langflow-password"])
    p.add_argument("--trace", action="store_true",
                   help="send this session to LangSmith. Messages and tool output are uploaded, so public work only")
    p.add_argument("--dry-run", action="store_true", help="show what would start, without key values")
    p.add_argument("rest", nargs="*", help="extra words for the engine, after --")
    a = p.parse_args(argv)
    if a.what == "inputs":
        return subprocess.call([sys.executable, str(ROOT / "tools" / "vault" / "input_server.py")])
    if a.what == "status":
        vault.main(["status"])
        print(f"GLM plan: {glm_days_left()} days left (date in config/models.yaml)")
        for tool in ("claude", "codex", "ollama"):
            print(f"{tool}: {'found' if shutil.which(tool) else 'not installed'}")
        return 0
    if a.what == "check":
        return subprocess.call([sys.executable, str(ROOT / "tools" / "guard" / "scan.py"), "--health"], cwd=ROOT)
    if a.what in ("stop", "go"):
        return stop(a.what == "stop")
    if a.what == "langflow-password":
        return copy_langflow_password()
    cmd, env = langflow() if a.what == "langflow" else build(a.what, a.trace)
    if "glm" in a.what:
        left = glm_days_left()
        if left < 0:
            print("The GLM plan end date has passed. Check your plan, or use: hive claude", file=sys.stderr)
        print(f"GLM session, {left} days left. Use it for public or non-sensitive work.", file=sys.stderr)
    if a.trace:
        print("LangSmith tracing is ON for this session. Do not open private or work files.", file=sys.stderr)
    cmd += a.rest
    if a.dry_run:
        print(json.dumps({"command": cmd, "sets": sorted(env)}))
        return 0
    exe = shutil.which(cmd[0])
    if not exe:
        sys.exit(f"{cmd[0]} is not installed. See input.html for the steps.")
    return subprocess.call([exe, *cmd[1:]], env={**os.environ, **env}, cwd=ROOT)


if __name__ == "__main__":
    sys.exit(main())

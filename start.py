#!/usr/bin/env python3
"""Root launcher for Velocity OS; Python 3.11+."""
import argparse
import os
from pathlib import Path
import runpy
import secrets
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
DESK = ROOT / "marketing-agents"
COMPOSE_ENV = ROOT / ".velocity.env"


def full_dashboard():
    if not shutil.which("docker"):
        raise SystemExit("Docker with Compose v2 is required. Install Docker Desktop/Engine, or run python start.py for the lightweight desk.")
    try:
        subprocess.run(["docker", "compose", "version"], check=True)
    except (OSError, subprocess.CalledProcessError):
        raise SystemExit("Docker Compose v2 is required.")
    # Keep generated credentials across restarts and never print them.
    if not COMPOSE_ENV.exists():
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
        try:
            with os.fdopen(os.open(COMPOSE_ENV, flags, 0o600), "w") as config:
                for name in ("MONGO_ROOT_PASSWORD", "VOS_DB_PASSWORD", "JWT_SECRET_KEY"):
                    config.write(f"{name}={secrets.token_hex(32)}\n")
        except FileExistsError:
            pass
    cmd = ["docker", "compose", "--env-file", str(COMPOSE_ENV), "-f", str(ROOT / "compose.yaml")]
    subprocess.run(cmd + ["up", "--build", "--detach", "--wait"], cwd=ROOT, check=True)
    print("Velocity OS dashboard: http://127.0.0.1:8080")
    print("Create a company workspace using email and password.")
    print("Stop: docker compose --env-file .velocity.env down")


def main():
    if sys.version_info < (3, 11):
        raise SystemExit("Velocity OS requires Python 3.11 or newer.")
    parser = argparse.ArgumentParser(description="Launch Velocity OS from the repository root.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--full", action="store_true", help="Build and start the full local Docker dashboard.")
    mode.add_argument("--test", action="store_true", help="Run the lightweight desk tests.")
    parser.add_argument("--port", type=int, help="Lightweight desk port (default: 8787).")
    args = parser.parse_args()
    if args.port is not None and (args.full or args.test or not 1 <= args.port <= 65535):
        parser.error("--port must be between 1 and 65535 and is only for the lightweight desk.")
    if args.full:
        full_dashboard()
        return
    if args.test:
        subprocess.run([sys.executable, "-m", "unittest", "discover", "-v"], cwd=DESK, check=True)
        return
    port = str(args.port) if args.port is not None else os.environ.get("VOS_PORT", "8787")
    os.environ["VOS_PORT"] = port
    os.environ.setdefault("VOS_ORIGIN", f"http://127.0.0.1:{port}")
    sys.path.insert(0, str(DESK))
    try:
        runpy.run_path(str(DESK / "app.py"), run_name="__main__")
    except KeyboardInterrupt:
        print("\nVelocity OS stopped.")


if __name__ == "__main__":
    main()

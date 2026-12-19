"""Launch BRAKE in a public Daytona sandbox and print its shareable URL.

Usage:  .venv\\Scripts\\python.exe deploy_daytona.py
Needs DAYTONA_API_KEY in .env. The sandbox never auto-stops; delete it from
app.daytona.io/dashboard/sandboxes when you're done (it uses credits while running).
"""
import os
import time

from dotenv import dotenv_values
from daytona import Daytona, DaytonaConfig
import daytona.v0 as d0

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ("server.py", "game.py", "index.html", "requirements.txt")

cfg = dotenv_values(os.path.join(HERE, ".env"))
dt = Daytona(DaytonaConfig(api_key=cfg["DAYTONA_API_KEY"]))

print("Creating public Daytona sandbox...")
sb = dt.v0.create(d0.CreateSandboxFromSnapshotParams(
    public=True, auto_stop_interval=0, labels={"app": "brake-preview"},
    env_vars={"DAYTONA_API_KEY": cfg["DAYTONA_API_KEY"]},
))
for f in FILES:
    sb.fs.upload_file(open(os.path.join(HERE, f), "rb").read(), f"brake/{f}")
sb.process.exec("cd ~/brake && pip install -q -r requirements.txt", timeout=300)

# HOSTED_IN_DAYTONA=1: puzzles run inside this sandbox (restricted tiers block nested sandboxes).
# NOSANA_MODEL empty: restricted tiers block outbound AI calls, so built-in questions are used.
sb.process.create_session("web")
sb.process.execute_session_command("web", d0.SessionExecuteRequest(
    command=f"cd ~/brake && HOSTED_IN_DAYTONA=1 DAYTONA_SANDBOX_ID={sb.id} NOSANA_MODEL= "
            "python3 -u server.py > server.log 2>&1", run_async=True))
time.sleep(5)
status = sb.process.exec("curl -s -o /dev/null -w '%{http_code}' localhost:8000/").result.strip()
print("Server status:", status)
print("PUBLIC URL:", sb.get_preview_link(8000).url)

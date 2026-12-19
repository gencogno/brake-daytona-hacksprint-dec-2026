"""Launch the Decelerator in a public Daytona sandbox and print its shareable URL.

Usage:  python deploy_daytona.py      (needs DAYTONA_API_KEY in .env)
The sandbox never auto-stops; delete it from app.daytona.io/dashboard/sandboxes when done.
"""
import os
import time

from dotenv import dotenv_values
from daytona import Daytona, DaytonaConfig
import daytona.v0 as d0

HERE = os.path.dirname(os.path.abspath(__file__))
dt = Daytona(DaytonaConfig(api_key=dotenv_values(os.path.join(HERE, ".env"))["DAYTONA_API_KEY"]))

print("Creating public Daytona sandbox...")
sb = dt.v0.create(d0.CreateSandboxFromSnapshotParams(public=True, auto_stop_interval=0, labels={"app": "decelerator"}))
for f in ("index.html", "serve.py"):
    sb.fs.upload_file(open(os.path.join(HERE, "decelerator", f), "rb").read(), f"decel/{f}")
sb.process.create_session("web")
sb.process.execute_session_command("web", d0.SessionExecuteRequest(
    command="cd ~/decel && PORT=8001 python3 -u serve.py > serve.log 2>&1", run_async=True))
time.sleep(3)
print("Status:", sb.process.exec("curl -s -o /dev/null -w '%{http_code}' localhost:8001/").result)
print("PUBLIC URL:", sb.get_preview_link(8001).url)

"""BRAKE web version. Run:  .venv\\Scripts\\python.exe server.py   then open http://localhost:8000

Nosana = the AI companion (questions, reflection, puzzles)
Daytona = a fresh sandbox per player that safely runs and checks the AI-written puzzle code
"""
import json
import os
import threading
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import game

HERE = os.path.dirname(os.path.abspath(__file__))
SESSIONS = {}
LOCK = threading.Lock()
_daytona = None


class _InSandbox:
    """When this server is itself hosted in a Daytona sandbox (HOSTED_IN_DAYTONA=1), restricted
    sandbox networking blocks creating nested sandboxes, so puzzles run right here, inside the
    hosting Daytona sandbox, in a separate time-limited Python process."""
    id = os.getenv("DAYTONA_SANDBOX_ID", "hosting-sandbox")

    class process:
        @staticmethod
        def code_run(code):
            import subprocess, sys, types
            try:
                r = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True, timeout=10)
                out = r.stdout if r.returncode == 0 else (r.stdout + r.stderr)
            except subprocess.TimeoutExpired:
                out = "Error: timeout"
            return types.SimpleNamespace(result=out)


HOSTED = os.getenv("HOSTED_IN_DAYTONA") == "1"


def daytona():
    global _daytona
    if _daytona is None:
        from daytona import Daytona, DaytonaConfig
        _daytona = Daytona(DaytonaConfig(api_key=game.env("DAYTONA_API_KEY")))
    return _daytona


def norm(t):
    return " ".join(str(t).lower().strip("'\" ").split())


def safe_puzzle(s):
    """Nosana writes a puzzle; Daytona runs it. Reject broken/multi-line ones."""
    rejected = 0
    for attempt in range(3):
        code = game.make_puzzle(s["round"] if attempt == 0 else 0)
        truth = game.run_in_sandbox(s["sandbox"], code)
        if truth and "\n" not in truth and "Error" not in truth and "Traceback" not in truth:
            return code, truth, rejected
        rejected += 1
    code = game.FALLBACK_PUZZLES[s["round"]]
    return code, game.run_in_sandbox(s["sandbox"], code), rejected


def finish(s):
    if s.get("sandbox") and HOSTED:
        s["sandbox"] = None
    if s.get("sandbox"):
        try:
            daytona().v0.delete(s["sandbox"])
        except Exception:
            pass
        s["sandbox"] = None


def api_start(body):
    impulse = (body.get("impulse") or "").strip()[:200] or "something in my cart"
    sandbox = _InSandbox() if HOSTED else daytona().v0.create()
    sid = uuid.uuid4().hex
    s = {"impulse": impulse, "speed": game.START_SPEED, "round": 0, "history": [], "sandbox": sandbox}
    s["question"] = game.challenge(impulse, [], 0)
    with LOCK:
        SESSIONS[sid] = s
    return {"sid": sid, "sandbox": sandbox.id, "speed": s["speed"], "round": 1,
            "rounds": game.ROUNDS, "question": s["question"], "ai": game.NOSANA_ON}


def api_answer(s, body):
    answer = (body.get("answer") or "").strip()[:600]
    r = game.score_reasoning(s["impulse"], s["question"], answer)
    brake = r["score"] * game.REASON_BRAKE_PER_POINT
    s["speed"] = max(0, s["speed"] - brake)
    s["history"].append({"q": s["question"], "a": answer})
    code, truth, rejected = safe_puzzle(s)
    s["truth"] = truth
    return {"score": r["score"], "feedback": r.get("feedback", ""), "brake": brake,
            "speed": s["speed"], "puzzle": code, "rejected": rejected}


def api_guess(s, body):
    correct = norm(body.get("guess", "")) == norm(s["truth"])
    if correct:
        s["speed"] = max(0, s["speed"] - game.PUZZLE_BRAKE)
    s["round"] += 1
    done = s["speed"] <= 0 or s["round"] >= game.ROUNDS
    out = {"correct": correct, "truth": s["truth"], "brake": game.PUZZLE_BRAKE if correct else 0,
           "speed": s["speed"], "done": done}
    if not done:
        s["question"] = game.challenge(s["impulse"], s["history"], s["round"])
        out.update(question=s["question"], round=s["round"] + 1)
    else:
        finish(s)  # Daytona sandbox deleted as soon as it's no longer needed
    return out


def api_choose(s, body):
    choice = (body.get("choice") or "").strip()[:40]
    finish(s)
    return {"reflection": game.reflection(s["impulse"], s["history"], choice)}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def send(self, code, data, ctype="application/json"):
        raw = data if isinstance(data, bytes) else json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            with open(os.path.join(HERE, "index.html"), "rb") as f:
                return self.send(200, f.read(), "text/html; charset=utf-8")
        self.send(404, {"error": "not found"})

    def do_POST(self):
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            if self.path == "/api/start":
                return self.send(200, api_start(body))
            routes = {"/api/answer": api_answer, "/api/guess": api_guess, "/api/choose": api_choose}
            s = SESSIONS.get(body.get("sid"))
            if self.path not in routes or s is None:
                return self.send(404, {"error": "unknown session or route"})
            self.send(200, routes[self.path](s, body))
        except Exception as e:
            self.send(500, {"error": str(e)[:300]})


if __name__ == "__main__":
    if not game.env("DAYTONA_API_KEY"):
        raise SystemExit("Set DAYTONA_API_KEY in .env first.")
    if game.NOSANA_ON:  # some hosts (e.g. restricted Daytona tiers) block outbound AI calls
        try:
            game.ask_ai("Reply OK.", "ping")
        except Exception as e:
            print(f"Nosana unreachable ({type(e).__name__}); using offline questions/puzzles.")
            game.NOSANA_ON = False
    port = int(os.getenv("PORT", "8000"))
    print(f"BRAKE running: http://localhost:{port}   (AI: {'Nosana ' + game.env('NOSANA_MODEL') if game.NOSANA_ON else 'offline'})")
    srv = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        for s in list(SESSIONS.values()):
            finish(s)  # never leave sandboxes running
        print("Stopped; sandboxes cleaned up.")

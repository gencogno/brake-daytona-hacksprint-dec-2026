"""BRAKE: a deceleration game that adds friction before impulsive decisions.

You're doing 100 km/h toward an impulsive choice. Each round you slow down by:
  - rationalising (Nosana AI challenges your reasoning and scores it), and
  - solving a "brake puzzle" (Nosana writes Python, Daytona runs it safely
    to get the true answer, and you have to predict the output).
Reach 0 km/h and you've earned a clear-headed decision. Otherwise you crash.

Run:  .venv\\Scripts\\python.exe game.py
No Nosana key yet? It falls back to built-in questions/puzzles (Daytona still runs).
"""
import json
import os
import re
import sys

from dotenv import load_dotenv

load_dotenv()

KEEP_SANDBOX = "--keep" in sys.argv  # keep the sandbox alive after the game to inspect it
COACH = "[Nosana AI Coach]"

START_SPEED = 100
ROUNDS = 3
PUZZLE_BRAKE = 15          # km/h removed for a correct puzzle answer
REASON_BRAKE_PER_POINT = 5  # km/h removed per reasoning point (0-10)


def env(name):
    v = os.getenv(name, "").strip()
    return "" if not v or v.startswith("paste-") else v


# ---------- Nosana (the AI game master) ----------
NOSANA_ON = bool(env("NOSANA_API_KEY") and env("NOSANA_MODEL"))
_client = None


def ask_ai(system, prompt):
    global _client
    if _client is None:
        from openai import OpenAI
        _client = OpenAI(api_key=env("NOSANA_API_KEY"),
                         base_url=os.getenv("NOSANA_BASE_URL", "https://inference.nosana.com/v1"))
    r = _client.chat.completions.create(
        model=env("NOSANA_MODEL"),
        messages=[{"role": "system", "content": system}, {"role": "user", "content": prompt}],
        # Qwen3 "thinks" silently by default; turning it off makes replies ~3x faster.
        extra_body={"chat_template_kwargs": {"enable_thinking": False}},
        timeout=60,
    )
    text = r.choices[0].message.content or ""
    return re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip()


def parse_json(text, default):
    m = re.search(r"\{.*\}", text, re.S)
    try:
        return json.loads(m.group(0)) if m else default
    except json.JSONDecodeError:
        return default


FALLBACK_QUESTIONS = [
    "What drew you to this right now, in this moment?",
    "What would change if you waited 24 hours?",
    "Picture it a month from now. What do you notice?",
]
FALLBACK_PUZZLES = [
    "x = 7\nfor i in range(3):\n    x = x * 2 - i\nprint(x)",
    "print(sum(n for n in range(1, 20) if n % 3 == 0))",
    "s = 'decelerate'\nprint(s[::-1][:4])",
]


def challenge(impulse, history, rnd):
    if not NOSANA_ON:
        return FALLBACK_QUESTIONS[rnd]
    return ask_ai(
        "You are a calm, curious companion that adds a moment of friction before an online purchase. "
        "Ask ONE short, open, non-judgemental question (max 20 words) that helps the person notice "
        "what is driving the urge. Never tell them what to do, never moralise, never mention money "
        "saved or regret. No preamble.",
        f"Impulse: {impulse}\nConversation so far: {history}",
    ).strip()


def score_reasoning(impulse, question, answer):
    if len(answer.split()) < 4:  # no braking for lazy one-word answers
        return {"score": 0, "feedback": "Take a little more time. A few more words helps you slow down."}
    if not NOSANA_ON:
        words = len(answer.split())
        return {"score": min(10, words // 3), "feedback": "(offline scoring by answer length)"}
    out = ask_ai(
        "Rate how reflective the answer is, 0-10: specific, honest self-observation that engages "
        "with the question. You are NOT judging whether the purchase is good or bad. Any genuine, "
        "honest answer that notices a feeling, trigger or need scores 6-10. Only empty, joke or "
        "completely off-topic answers score 0-3. Feedback: one warm sentence (max 25 words) that "
        "reflects back what they noticed; never advise buying or not buying, never moralise. "
        'Reply ONLY JSON: {"score": <int>, "feedback": "<one sentence>"}',
        f"Impulse: {impulse}\nQuestion: {question}\nAnswer: {answer}",
    )
    d = parse_json(out, {"score": 5, "feedback": out[:120]})
    d["score"] = max(0, min(10, int(d.get("score", 5))))
    return d


def make_puzzle(rnd):
    if not NOSANA_ON:
        return FALLBACK_PUZZLES[rnd]
    out = ask_ai(
        "Write a tiny Python 3 snippet (2-5 lines, stdlib only, deterministic, no input) that "
        "calls print() exactly ONCE, outputting a single short value on one line (never print inside a loop). A beginner must be able to trace it in their head in ~30 seconds: "
        "use only basic arithmetic, a small loop (max 5 iterations), string slicing or list indexing. "
        "No primes, binary, ord/chr/ASCII, pow, modulo tricks, recursion, imports or large numbers. "
        "Reply with only the code in a ```python block.",
        f"Difficulty level {rnd + 1} of 3.",
    )
    m = re.search(r"```(?:python)?\s*(.*?)```", out, re.S)
    return (m.group(1) if m else out).strip()


def verdict(impulse, history, crashed):
    if not NOSANA_ON:
        return "You crashed: the impulse won. Wait 10 minutes and play again." if crashed \
            else "You stopped. Now decide with a clear head."
    return ask_ai(
        "You are a friction coach. In 2 sentences give a final verdict on whether the user "
        "should act on their impulse, based on their reasoning.",
        f"Impulse: {impulse}\nRounds: {history}\nThey {'did NOT' if crashed else 'DID'} fully slow down.",
    ).strip()


def reflection(impulse, history, choice):
    """Closing note that respects the player's choice. No verdict, no judgement."""
    if not NOSANA_ON:
        return f"You chose: {choice}. Whatever you decide, you decided it slowly."
    return ask_ai(
        "In 2 short sentences, warmly reflect back what this person noticed about their urge, "
        "and affirm that their final choice is theirs to make. Do NOT judge the choice, advise, "
        "moralise, or mention money saved or regret.",
        f"Item: {impulse}\nTheir reflections: {history}\nTheir choice: {choice}",
    ).strip()


# ---------- Daytona (safely runs AI-written code) ----------
def run_in_sandbox(sandbox, code):
    return sandbox.process.code_run(code).result.strip()


def bar(speed):
    filled = max(0, speed) // 5
    return f"[{'#' * filled}{'.' * (20 - filled)}] {max(0, speed)} km/h"


def main():
    if not env("DAYTONA_API_KEY"):
        sys.exit("Set DAYTONA_API_KEY in .env first.")
    from daytona import Daytona, DaytonaConfig

    print("=" * 50 + "\n  BRAKE: slow down before you decide\n" + "=" * 50)
    print(f"AI game master: {'Nosana ' + env('NOSANA_MODEL') if NOSANA_ON else 'offline fallback'}\n")
    impulse = input("What do you feel like doing RIGHT NOW? > ").strip() or "buy something I don't need"

    daytona = Daytona(DaytonaConfig(api_key=env("DAYTONA_API_KEY")))
    print("\n[Daytona] spinning up your brake sandbox...")
    sandbox = daytona.v0.create()
    print(f"[Daytona] sandbox ready: {sandbox.id}")
    speed, history = START_SPEED, []
    try:
        for rnd in range(ROUNDS):
            print(f"\n--- Round {rnd + 1}/{ROUNDS}   {bar(speed)}")

            q = challenge(impulse, history, rnd)
            print(f"\n{COACH} {q}")
            a = input("> ").strip()
            s = score_reasoning(impulse, q, a)
            speed -= s["score"] * REASON_BRAKE_PER_POINT
            print(f"{COACH} {s['score']}/10. {s.get('feedback', '')}  -{s['score'] * REASON_BRAKE_PER_POINT} km/h")

            # Daytona pre-checks the AI's puzzle: retry if it crashes or prints != 1 line.
            for attempt in range(3):
                code = make_puzzle(rnd if attempt == 0 else 0)
                truth = run_in_sandbox(sandbox, code)
                if truth and "\n" not in truth and "Error" not in truth and "Traceback" not in truth:
                    break
                print("[Daytona] rejected a broken AI puzzle, generating another...")
            else:
                code, truth = FALLBACK_PUZZLES[rnd], run_in_sandbox(sandbox, FALLBACK_PUZZLES[rnd])
            if KEEP_SANDBOX:  # leave a copy inside the sandbox so you can inspect it later
                run_in_sandbox(sandbox, f"open('puzzle_{rnd + 1}.py', 'w').write({code!r})")
            print(f"\n[Brake puzzle] What does this print?\n\n{code}\n")
            guess = input("> ").strip()
            norm = lambda t: " ".join(t.lower().strip("'\" ").split())
            if norm(guess) == norm(truth):
                speed -= PUZZLE_BRAKE
                print(f"[Daytona] Correct: {truth}  -{PUZZLE_BRAKE} km/h")
            else:
                print(f"[Daytona] Actual output: {truth}  (no braking)")

            history.append({"q": q, "a": a, "score": s["score"]})
            if speed <= 0:
                break
    finally:
        if KEEP_SANDBOX:
            print(f"\n[Daytona] sandbox {sandbox.id} kept alive (auto-stops after 15 min idle).")
            print("  Inspect it: app.daytona.io/dashboard/sandboxes -> Terminal -> ls; cat puzzle_1.py")
            print("  Delete it from the dashboard when you're done.")
        else:
            daytona.v0.delete(sandbox)
            print("\n[Daytona] sandbox cleaned up.")

    crashed = speed > 0
    print(f"\nFinal: {bar(speed)}")
    print(("CRASH. " if crashed else "FULL STOP. ") + verdict(impulse, history, crashed))


if __name__ == "__main__":
    main()

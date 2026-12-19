# BRAKE: a moment of friction before you buy

## ▶ Play it live (hosted on Daytona)

| | Link |
|---|---|
| **3D Decelerator** (main experience) | **https://8001-78281e2f-7289-4360-adf0-d93668421571.daytonaproxy01.net** |
| **BRAKE** (reflection + puzzle game) | https://8000-78281e2f-7289-4360-adf0-d93668421571.daytonaproxy01.net |

> *Heads-up: on your first visit, Daytona shows a "Preview URL Warning" page. That's Daytona's standard notice for sandbox preview links. Click **"I Understand, Continue"** to enter.*

**3D Decelerator:** click Checkout and the cart blurs past as you're pulled into a 30-second first-person run. Hold <kbd>space</kbd> (or press and hold the screen) as the ring grows, and let go as it shrinks. Breathe in sync with the ring and you brake harder. Skip (or Esc) is always available; sound is off by default (footsteps, wind and a breath tone, measured to web loudness norms with a −1 dB peak ceiling); a "calmer motion" option removes streaks and camera movement. Add `?debug` to the URL to see frame rate and loudness. Source: `decelerator/index.html`.

The BRAKE game runs in a public Daytona sandbox, so no login is needed. The hosted demo uses built-in questions, because the sandbox's network tier blocks outbound AI calls; the full Nosana AI version runs locally (see below). If the link is down, launch your own copy in about 1 minute with `python deploy_daytona.py` (needs a Daytona API key).

Built at **Daytona HackSprint Singapore: End of Year Hack** (19 Dec 2026) by the team behind [Cognoscene](https://www.instagram.com/cognoscene/).

You're heading toward checkout at 100 km/h. BRAKE slows you down with three short moments of reflection and "brake puzzles". At the end you choose: continue, wait 24h, remove the item, or "not sure". Every choice is valid. **Friction, not restriction.** No blocking, no judgement, no verdict.

## How the sponsors are used

| Sponsor | Role |
|---|---|
| **Nosana** | The AI companion (`qwen/qwen3.8-27b` on Nosana GPUs): asks non-judgemental questions, reflects your answers back, writes the brake puzzles |
| **Daytona** | Each player gets a fresh, isolated sandbox. Every AI-written puzzle is **test-run in the sandbox before you see it**. Broken code is rejected and regenerated, and the sandbox's output is the ground truth for your answer. The sandbox is deleted when you finish. |

AI-generated code never runs on the player's machine or on our server.

## Run it

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
copy .env.example .env     # add DAYTONA_API_KEY, NOSANA_API_KEY, NOSANA_MODEL
.venv\Scripts\python.exe server.py    # open http://localhost:8000
```

There's also a terminal version: `.venv\Scripts\python.exe game.py` (add `--keep` to leave the sandbox running so you can inspect it in the Daytona dashboard).

Without a Nosana key, it falls back to built-in questions and puzzles. Daytona is required.

## Files
- `server.py`: web server and game API (Python stdlib, no framework)
- `index.html`: the game UI (Cognoscene palette)
- `game.py`: shared game logic, plus the terminal version

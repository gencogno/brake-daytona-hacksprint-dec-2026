# Decelerator: 30 seconds to slow down before you buy

Built at **Daytona HackSprint Singapore: End of Year Hack** (19 Dec 2026) by the team behind [Cognoscene](https://www.instagram.com/cognoscene/).

## ▶ Play it live (hosted on Daytona)

**https://8001-78281e2f-7289-4360-adf0-d93668421571.daytonaproxy01.net**

> *Heads-up: on your first visit, Daytona shows a "Preview URL Warning" page. That's Daytona's standard notice for sandbox preview links. Click **"I Understand, Continue"** to enter.*

## What it is

Online shopping moves fast: browse, cart, checkout, done. The Decelerator puts a moment of **friction, not restriction** at the point of checkout.

1. **Checkout:** the cart blurs past you and you're pulled into a first-person 3D run at full speed.
2. **Breathe to brake:** a ring grows and shrinks (4 seconds in, 6 out). Hold <kbd>space</kbd> (or press and hold the screen) as it grows, and let go as it shrinks. Breathe in sync with the ring and you brake harder.
3. **Arrive:** over 30 seconds the rush fades to a calm cream clearing.
4. **Choose:** *Continue · Wait 24h · Remove it · Not sure.* Every option is valid. No blocking, no judgement.

## Built with Daytona

The experience is served from a **public Daytona sandbox**: an isolated cloud computer that hosts the 3D app, with no server of our own and no login for players. `deploy_daytona.py` spins up a fresh sandbox and prints a shareable link in about a minute.

## Details

- **3D:** Three.js, low-poly matte landscape in the Cognoscene palette, with a seeded layout so every replay is identical
- **VFX:** checkout "transport" transition, soft wind streaks, a tunnel vignette that opens as you calm, and a lime arrival glow
- **Sound:** off by default. Footsteps that slow with you, wind, and a breath tone that follows your breathing, all generated in code. Measured against web loudness norms with a −1 dB peak ceiling and a 40 Hz high-pass
- **Accessible:** Skip or Esc at any time; a "calmer motion" option (also follows your device's reduced-motion setting); keyboard and screen-reader friendly; the clock pauses when you switch tabs
- **Debug:** add `?debug` to the URL to see frame rate and loudness

## Run it yourself

```powershell
# locally
python decelerator/serve.py            # open http://localhost:8001

# on Daytona (needs DAYTONA_API_KEY in .env)
pip install "daytona[v0-sdk]>=2,<3" python-dotenv
python deploy_daytona.py
```

## Files
- `decelerator/index.html`: the whole experience (HTML, CSS and a Three.js module)
- `decelerator/serve.py`: a tiny static server with caching disabled
- `deploy_daytona.py`: launches a public Daytona sandbox hosting the app

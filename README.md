# Chief of Staff Crew

A small team of agents for Claude Code. One chief of staff that reads the work, finds the problems and routes each one to the specialist who owns it. Four specialists: a designer, a copywriter, a builder and an auditor. Each owns its own files. The auditor checks everyone and fixes nothing.

No installs, no API key. Five text files do all of it.

## Try it

The repo ships with a practice site, a record shop page with several things wrong with it. The demo is an example, nothing more: the crew is general and the site is just something to watch it work on.

1. Clone this repo, open a terminal in the folder, and run `uv run --no-project --with pillow python tools/make_hero.py` once. It creates the deliberately huge photo the auditor is meant to catch.
2. Run `claude --agent chief-of-staff` and accept the trust prompt.
3. Type: `fix the Vinyl Room site`

Then watch. The chief reads the site, lists what it found, sends out all four specialists in parallel and collects their reports. A few minutes later the page is rebuilt. Refresh `site/index.html` in your browser to see it.

Want the live flow board from the video? `python serve.py`, then open `http://127.0.0.1:8795/board/index.html`.

## Make it yours

This is the part that matters. **The agents are generic. Everything specific lives in `CLAUDE.md`**, the house file, which every agent reads:

- your palette, type and design rules
- the real facts of your business, so nothing gets invented
- the layout constraints
- the table of who owns which files

Point the crew at your own project by replacing the facts, the rules and the ownership table in `CLAUDE.md`. The five agents stay as they are. If the output is not to your taste, sharpen the house file, that is the steering wheel.

Two dials worth knowing in each agent file: `model` sets the quality and cost of that seat, and `maxTurns` caps how long it can run.

The demo folder is preconfigured to run without permission prompts (`.claude/settings.json`). Delete that file if you would rather approve each step.

## The shape

```
CLAUDE.md            the house file. Edit this one.
.claude/agents/      chief-of-staff, designer, copywriter, builder, auditor
.claude/settings.json
site/                the practice site (the example)
board/  serve.py     the live flow board (optional)
tools/               a small image shrinker the auditor uses
```

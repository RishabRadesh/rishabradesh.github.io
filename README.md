# Rishab Radesh: portfolio site

Live at **https://rishabradesh.github.io** (GitHub Pages, deploys automatically from `main` in 1 to 2 minutes).

The site is one page with an animated assistant, **Milo**, who talks to visitors (voice: ElevenLabs **Matilda**). Visitors pick "Elevator pitch · 30s" or "Full story · 1 min", or open panels for About, Experience, Impact, Projects and Contact. A recruiter snapshot is one click from the home screen.

## How to ask for changes

Point Claude (or anyone) to this repo and say what to change, for example:

- "Change Milo's elevator pitch to mention X."
- "Add a project card for Y with this link."
- "Update the FedEx card in Experience."
- "Swap my resume for the attached PDF."

House rules for changes:

1. **Show a preview and get approval before anything goes live.**
2. Describe FedEx across the whole role (senior leadership, 40+ strategic initiatives, governance, readiness, AI tools). **Don't feature a single project's figures** such as "250 applications" or "$120M+".
3. Keep wording professional; bold key phrases only (no colored highlights or underlines).
4. Keep the email visible; the phone stays behind the **Show phone** button.
5. Resume links open in a new tab.
6. When listing past companies in intros, use the order **Amazon, Schneider Electric, Shadowfax** (timelines stay in date order).
7. After changing any line Milo says, regenerate the voice (see below).

## What is where

| Thing | Where |
|---|---|
| All page content, styles and code | `index.html` |
| Milo's lines (what he says per step) | `index.html`, search for `window.MILO_SCRIPT` |
| Recruiter snapshot | `index.html`, section `id="s-quick"` and the `snap` table data |
| About / Now · Before · Next · Off the clock | `index.html`, section `id="s-bio"` |
| Experience cards (logos, text, tags) | `index.html`, the `cos` array |
| Impact panel (4 ways I run programs) | `index.html`, the `pillars` array |
| "Working with me" panel | `index.html`, section `id="s-team"` |
| Projects | `index.html`, section `id="s-projects"` and the `grad` array |
| Contact panel (email, Show phone, form) | `index.html`, section `id="s-contact"` |
| Headshot, Boston photo, logos, project images | `img/` |
| Resume PDF | `resume.pdf` (replace the file, keep the name) |
| Milo's voice clips and timings | `milo/` (generated, don't edit by hand) |
| Voice generator | `scripts/make_milo_voice.py` |
| Voice job on GitHub | `.github/workflows/milo-voice.yml` |
| Previous portfolio (backup) | `old/`, live at https://rishabradesh.github.io/old/ |

## Regenerating Milo's voice

1. Change the line in `window.MILO_SCRIPT` and push.
2. GitHub → **Actions** → **Make Milo's voice** → **Run workflow**.
3. About a minute later the new clips are committed to `milo/` and live.

Only changed lines are regenerated. The job uses the repository secret `ELEVENLABS_API_KEY` (Settings → Secrets and variables → Actions). If the key has expired, create a new ElevenLabs key (Text to Speech access only) and update that secret.

If a clip doesn't match its line, the site falls back to the browser's built-in voice, so a stale clip never breaks the page.

Voice settings live at the top of `scripts/make_milo_voice.py` (voice ID, model, stability). The free ElevenLabs plan requires the "Milo's voice by ElevenLabs" credit, which the site shows automatically.

## Contact form

GitHub Pages can't send email, so **Send message** opens the visitor's email app, addressed to radesh.rishabr@gmail.com. A real send button would need a form service such as Formspree.

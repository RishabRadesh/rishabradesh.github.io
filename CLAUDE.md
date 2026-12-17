# Notes for Claude

Read `README.md` first: it maps every part of the site and lists the house rules.

- Rishab approves every change before it goes live. Preview first (screenshot or a private draft), then push only after a clear yes.
- FedEx is described across the whole role, never through one project's figures ("250 applications", "$120M+").
- After editing any line in `window.MILO_SCRIPT`, push, then run the "Make Milo's voice" workflow (`gh workflow run milo-voice.yml --ref main`) and confirm the clips in `milo/` match the new text.
- Never put API keys or secrets in files or chat. The ElevenLabs key lives only in the repo secret `ELEVENLABS_API_KEY`.
- Don't draw or download company logos; use only logo files Rishab provides (in `img/`).
- Keep `old/` untouched; it is the backup of the previous portfolio.

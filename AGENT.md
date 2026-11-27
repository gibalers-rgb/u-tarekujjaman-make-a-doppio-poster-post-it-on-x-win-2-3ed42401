# AGENT.md — Doppio poster entry

Bounty: `u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401`
("Make a Doppio poster, post it on X, win $2", $2 winner-takes-all,
score = likes + reposts + quotes on X).

## Build status (fresh session, 28 Nov 2026 ~00:30 WIB, after the opening)

- `main.ts` rewritten from scratch in this session and revised twice
  (async fs/promises, URL-shape validation, whole-document re-serialise);
  tested locally: placeholder POST.json passes with a warning, a real
  `x.com/<handle>/status/<id>` URL passes clean, a bad URL exits 1.
- Poster `assets/doppio-poster.png` rebuilt in this session with
  `poster/build_poster.py` — byte-identical to the pre-open build
  (sha256 3b3d27a460e7b1d5e58dc680f15bb77fc160f7001a73397286433c2b9704d7c0),
  so its making is in this session's transcripts.
- GitHub repo (created 28 Nov 00:27 WIB, after the opening):
  https://github.com/gibalers-rgb/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401
- **BLOCKED on the X post:** x.com blocks automated access (bot wall)
  until Sat 28 Nov 13:30 WIB, so no real post URL exists yet. POST.json
  still holds the placeholder, and the entry CANNOT be submitted with it
  (the gate refuses a placeholder; the site's entry_link check at submit
  reads the post through X's public embed). Next step: post on X after the
  cooldown (sweep 16:18 WIB) or from the user's phone, put the real URL in
  POST.json, commit, bundle + submit again.

## What this entry is

- `assets/doppio-poster.png` — the poster (1200x675), built in this session
  by `poster/build_poster.py`. Official Doppio logo drawn from the exact SVG
  geometry in the brief (two circles + Outfit 700 wordmark, dark-background
  variant: #3B2C56 -> #F3EEE9). Copy uses only facts from the brief.
- `POST.json` — placeholder until the X post exists. After posting (public
  account, on/after the bounty opening 2026-11-27T17:00:00Z, before the
  deadline 2026-11-29T17:00:00Z), replace with the real post URL, commit,
  and submit again.
- `main.ts` — copies POST.json to /output. Nothing else.
- `poster/build_poster.py` + `poster/Outfit-Bold.ttf` — the poster build,
  kept so the making is reproducible from this repository.

## Post text (exact, ready to paste)

Own words first, then the sponsor caption verbatim, then the play code:

> Every word of the meeting. None of the note-taking. Meet Doppio.
>
> AI note taker in 60+ languages. No bot joins. Try free: heydoppio.com/?ref=makefun @heydoppio
>
> makefun-chisel-orchid-postcard

Attach `assets/doppio-poster.png` to the post. Keep the post public until
results are out.

## Checks

- Entry fee: $0 (API entryFeesUsd "0.00", kit competition.yaml).
- Bounty opens 2026-11-27T17:00:00Z (28 Nov 2026 00:00 WIB); do not submit
  or post before then. Deadline 2026-11-29T17:00:00Z (30 Nov 2026 00:00 WIB).
- Play codes verified live via API: n=0 makefun-chisel-orchid-postcard
  (also n=1 makefun-snowman-pampas-volcano, n=2 makefun-jam-dahlia-summit,
  n=3 makefun-toast-chalk-cottage); any one passes.

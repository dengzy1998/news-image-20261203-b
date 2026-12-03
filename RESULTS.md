# RESULTS — ROUTE B (top-story-led), news-image-20261203

- Repo: https://github.com/dengzy1998/news-image-20261203-b
- Commit: `38f97e447d1cef3fe94c89ce5b91df10922e0ec9` (main; created 3 Dec 2026, after the 00:00 UTC open)
- Entry: `entry.png` — 1024×1024 px, 213,425 bytes (limit 1,048,576) — PASS
- Program: `main.py` (Python 3.13, stdlib only) copies `entry.png` to
  `/output/entry.png`; verified locally, byte-identical across two runs
  (deterministic re-render check passed via `cmp`).
- Renderer: `render.py` (PIL, no network) draws from the named-dict ledger
  in `stories.py`; every text element is wrapped/ellipsised to measured
  widths — visual check of the final PNG found no truncated cards, no
  overlapping text, no half-cut elements at the bottom edge (two defects
  found in v1 — header overflow, hero overlap — were fixed and re-checked;
  legibility also checked at 300 px wide).

## Counts

- Stories: **40** (1 hero + 12 illustrated cards + 27 one-line stories)
- Regions: **10** (East Asia, Europe, Middle East, West Africa, Southern
  Africa, South Asia, North America, Latin America, Space, Global)
- Fields: **19** (Diplomacy, War, Migration, Defence, Sanctions, Film,
  Heritage, Politics, Technology, Justice, Parliament, Sport, Space science,
  Markets, Business, Language, Seismology, Ceremony, Wildlife)
- Source labels: all 4 levels used (OFFICIAL / REPORTED / CLAIM / SOURCES)

## Layout

Masthead + prominent "THURSDAY 3 DECEMBER 2026" · hero panel (Kim–Xi
summit, drawn Great Hall scene) · 3 rows × 4 illustrated cards (region ·
field tag, date, headline, summary, WHY IT MATTERS, source label, drawn
icon) · 27 one-liners in 3 columns · "THE DAY IN NUMBERS" bar (7 figures) ·
UTC timeline strip · numbered world map (10 points) + DATE CHECK box ·
footer defining CLAIM and listing sources.

## Verification gaps (see stories.md for the full ledger)

- The brief's "25 killed" for the Kyiv strikes could NOT be verified: all
  sources say 6 killed (5 Kyiv + 1 Zaporizhzhia). The image uses 6.
- The brief's "hundreds feared dead" (Mauritania) is softened to "100+
  feared dead" (IOM's wording); the "up to 224" figure is one local
  official's count, labelled CLAIM.
- The brief's big events mostly happened 1–2 Dec, not 3 Dec (summit 2 Dec,
  Caine 1 Dec, quakes 29–30 Nov). Each is dated truthfully in the image;
  genuinely-3-Dec items: Europa Clipper flyby (20:14 UTC), SUPA Nasdaq
  debut, National Christmas Tree lighting, Kim's expected return home.
- Peru wildlife seizure and the Gukesh–Sindarov draw rest on Times of India
  roundup pages (single source, minor one-liners). Sensex/Tata figures rest
  on the JagranJosh Dec 3 roundup (single source, minor one-liners).
- Nothing was written as a result before it happened: the Clipper flyby and
  the Christmas tree lighting are presented as scheduled (flyby time given);
  the header states the day is still unfolding and an evening refresh is to
  follow. Evening-refresh watchlist is in stories.md.

## Not submitted

This route was built only; no kit bundle/submit commands were run. The
coordinator submits. No `.makefun/owner.json` was added — the repo owner
(dengzy1998) is the GitHub login linked to the make.fun account, so the
claim file should not be needed; the coordinator should confirm at submit
time.

# Cornell 7 — Justice Has Five Doors

A dedicated civic-action variant of the platform, built Dec 4, 2026 from
Stephen's prime-directive brief. Live at
https://etienne0101-lab.github.io/Cornell7/ (repo `Etienne0101-lab/Cornell7`,
branch `main`, GitHub Pages, root).

## The case (verified facts, checked Dec 4, 2026)

- Oct 19–20, 2024: a 20-year-old Cornell student ("Jane Doe" in the court
  papers) alleges she was sexually assaulted over several hours at the
  Chi Phi fraternity house in Ithaca after being given alcohol and
  pressured into taking ketamine. Seven Chi Phi members are named as
  defendants in a civil lawsuit: Matthew Ingalls, Johnathan Newell,
  Winston Lee, Gillio Lopes, Diego Sarabia, Scott Norris, Scott
  Kretzschmar.
- Nov 8, 2024: reported to Cornell Police; Chi Phi Xi chapter suspended.
  DA Matthew Van Houten declined criminal charges in 2024 (insufficient
  evidence, per his office).
- May 2025: Cornell Title IX panel found Jane Doe was sexually assaulted
  by two of the seven. Ingalls and Newell expelled; Lee and Lopes
  suspended with probation and training; Sarabia (already graduated)
  barred from campus. Chi Phi chapter closed. Presidential Task Force on
  Campus Sexual Assault launched.
- Mid-Sept 2026: civil lawsuit filed, New York County Supreme Court
  (Jane Doe v. Cornell University, et al.).
- Sept 28, 2026: DA Van Houten reopens the criminal investigation,
  intends grand-jury presentation.
- Sept 29, 2026: TMZ / NY Post report Sarabia is no longer employed at
  Wells Fargo (Charlotte, since 2022); DataAnnotation clarifies Ingalls
  was a contractor blocked from its platform in May 2024 — before the
  alleged assault — and was never its employee.
- Oct 1–2, 2026: **Governor Hochul removes Van Houten from the case and
  appoints Attorney General Letitia James as special prosecutor** (executive
  order, criminal authority including presenting to a grand jury). Cornell
  agrees to an independent review led by former Deputy AG Sally Yates.
- No defendant has been criminally charged or convicted. Several deny the
  allegations. The survivor is identified only as Jane Doe; her real name
  is never published on this site.

## The guardrail (from the brief, stated on every page)

No "sighting," live-location, or home-address tracking of the named
individuals — ever. They are defendants in a civil suit who deny the
allegations and have not been convicted. The campaign pressures the five
institutions that can deliver consequences (special prosecutor, civil
counsel, Cornell, employers, legislature), not the individuals. No
contact with parties or witnesses; evidence goes to counsel or law
enforcement only.

## Pages

- `index.html` — hub: five doors, Tier 0 call (AG special prosecutor),
  verified-facts timeline, sources. Hero QR → act.html.
- `act.html` — escalation ladder, Tiers 0–3: call the special prosecutor
  (+ DA secondary), email Cornell (Title IX / Civil Rights / Trustees /
  Dean of Students, pre-written, mailto + copy), media tip (copy),
  employer letter, 30-day calendar check-in. Tier completion saved
  on-device (localStorage `cornell7-tiers-v1`).
- `employers.html` — Track A: four employer cards, each with a
  verification badge. Wells Fargo (mainstream-press reported; reason not
  publicly confirmed), DataAnnotation (company statement — Ingalls was a
  contractor blocked May 2024; the "fired" claim is incorrect and is
  corrected on the page), Vdrio (reported only, unverified; no verified
  public contact — and a warning NOT to contact the unrelated VDRIO
  Consulting LLC), Glenfarne (reported only, unverified; public contact
  info@glenfarnegroup.com verified). Lee (ROK Army — not a civilian
  target), Newell and Kretzschmar (no verified employer — no card).
- `dashboard.html` — Justice Dashboard: institutions → question → date
  sent → response → days outstanding (computed in JS from sent dates).
  Follow-ups at day 14/30; "unanswered" after day 30. Responses are
  reported via the repo's public issue tracker; the page invents no
  counts (it cannot count emails sent, and says so).
- `reform.html` — Track C: two live bills (S10632/A101 voluntary
  intoxication — Senate passed 60–0 June 4, 2026, Assembly Codes
  Committee; S10498 — 2.5-year civil filing window, Senate Judiciary)
  plus a 5 Calls API lookup for the user's NY State Senator and
  Assemblymember, with a one-paragraph reform ask addressed to each.
  AG Civil Rights Bureau card ((212) 416-8250).
- `support.html` — Track D: court solidarity (code of conduct; no hearing
  dates published yet), litigation support (no public fund announced;
  Jane Doe declined direct fundraising; counsel's published guidance
  linked), survivor resources (RAINN 1-800-656-4673, NY State hotline
  800-942-6906, National DV hotline 800-799-7233, 988).

## Corrections the research forced (vs. the brief as written)

1. **The criminal door moved.** The brief says "Tompkins County DA."
   On Oct 1–2, 2026, Governor Hochul removed DA Van Houten and appointed
   AG Letitia James as special prosecutor. Tier 0 now calls the AG's
   office (general helpline 1-800-771-7755, the AG's published public
   line — no direct special-prosecutor line is published). The DA's office
   ((607) 274-5461) is the secondary call, about evidence preservation
   from the 2024 file.
2. **Ingalls was not fired.** DataAnnotation's published statement says he
   was a contractor blocked in May 2024, before the alleged assault. The
   employer card prints the correction and asks for a contractor policy,
   not a firing.
3. **Vdrio is a name-collision trap.** VDRIO Consulting LLC (Texas) has
   publicly stated it is not affiliated with vdrio.ai / Lopes / the
   lawsuit. The card carries that warning and offers no contact channel
   for vdrio.ai, which has none verified.

## Build

- `index.src.html` → `index.html` via `python3 inline_images.py`
  (snapshot-push is text-only; the hero QR is embedded as a base64 data
  URI). Other pages are pure HTML, no images.
- `gen_qr.py` makes `qr/{hub,act,employers}.png` (EC level H). Decode-check
  with OpenCV + ZXing after generation.
- Pages are enabled via the signed-in browser (Deploy from a branch,
  main/root) — same as REDACTED/Beware.

## v1 (Dec 4, 2026)

- v1 built and pushed the same day; Pages live verified (all six pages
  HTTP 200, build v1 stamp, byte-identical).
- Offered next: Spanish versions of the action pages; a print pack
  (poster + handout) with the three QRs; a petition host for Tier 1.

## Status

- v1 built the same day; Pages live verified (all six pages HTTP 200,
  build v1 stamp, byte-identical).

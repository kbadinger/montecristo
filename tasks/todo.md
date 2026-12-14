# Task: PDF "Cliff Notes" (catch-up reference)

Goal: A printable PDF, chapter by chapter, with the cast in each chapter and a
short summary, so Kevin can catch up after a reading break.

## Plan
- [x] Read existing chapter data in index.html (117 chapters, cast per chapter)
- [x] Extract real cast data to JSON (no transcription errors)
- [x] Write a concise summary for each of the 117 chapters
- [x] Build a print-styled HTML generator (cover, legend, cast reference, chapters)
- [x] Render to PDF with headless Chrome (no new packages installed)
- [x] Verify the PDF opens and looks right (33 pages, spot-checked cover/legend/chapters)

## Notes
- Cast comes straight from the source site's data (real data, not invented).
- Status tags (new / returns / revealed / dies / new alias) orient the reader.

## Review
- Output: `The Count of Monte Cristo - Cliff Notes.pdf` (33 pages, A4).
- Structure: cover -> "How to read this" legend -> alphabetical-by-appearance
  cast roster (34 characters) -> chapter guide (117 chapters: number, title,
  1-paragraph summary, color-coded cast with status tags).
- No new packages installed. Cast pulled from index.html via node; summaries
  written by hand from the source notes + the novel. PDF made with the
  already-installed Google Chrome (`--headless --print-to-pdf`).
- Build artifacts kept for easy regeneration: `build_cliffnotes.py`,
  `cliffnotes.html`. Re-run: `python3 build_cliffnotes.py` then the Chrome command.
- Caveat: the PDF covers ALL 117 chapters, so it contains spoilers past wherever
  Kevin currently is. He can just stop reading at his chapter.

---

# Full Chapter Referenced Characters Audit

## Problem
Many chapters only list characters who are physically present, but miss characters who are **substantially discussed, confessed about, or central to the chapter's plot** despite not being in the room. Chapter 45 was the example — only Bertuccio listed, but the chapter discusses Villefort, Benedetto, Caderousse, Mme Danglars, and more.

## Assessment Results

### Tier 1 — Major Confession/Flashback Chapters (biggest gaps)

These chapters are entire stories ABOUT other characters. Huge gaps.

| Ch | Title | Currently Has | Missing Referenced Characters |
|----|-------|--------------|-------------------------------|
| 17 | The Abbé's Chamber | Faria, Dantès | **Fernand, Danglars, Villefort** (Faria deduces all three conspirators) |
| 26 | Pont du Gard Inn | Dantès, Caderousse | **Fernand, Danglars, Villefort, Mercédès, Louis Dantès, Morrel** (Caderousse tells the ENTIRE backstory) |
| 43 | House at Auteuil | Bertuccio, Villefort(ref) | **Dantès** (present — he's listening!), **Mme Danglars** (the baby's mother) |
| 44 | The Vendetta | Bertuccio, Benedetto(ref) | **Villefort** (the father who buried the baby), **Caderousse** (Bertuccio encounters him) |
| 45 | Rain of Blood | Bertuccio only | **Dantès** (present — listening), **Villefort, Benedetto, Caderousse, Mme Danglars** (all discussed in the conclusion of Bertuccio's story) |
| 77 | Haydée | Haydée | **Fernand** (the betrayer), **Ali Pasha** (her father — new minor character), **Dantès** (referenced) |
| 109 | Assize Court | Andrea, Villefort, Mme Danglars | **Dantès** (the orchestrator behind everything) |

### Tier 2 — Subject-of-Chapter Gaps (character is the topic despite not being there)

| Ch | Title | Missing Referenced Characters |
|----|-------|-------------------------------|
| 7 | The Examination | **Noirtier** (the entire reason Villefort condemns Dantès) |
| 9 | Evening of the Betrothal | **Dantès** (just condemned him hours ago) |
| 10 | The King's Cabinet | **Dantès** (using his imprisonment as career fuel) |
| 11 | The Corsican Ogre | **Dantès** (they're petitioning for HIM), **Villefort** (blocking release) |
| 19 | The Third Attack | **Dantès** (he's there when Faria dies — should be present, not absent) |
| 25 | The Stranger | **Louis Dantès** (learned he died), **Mercédès** (learned she married Fernand), **Fernand** (married Mercédès) |
| 29 | House at Auteuil | **Dantès** (he's PRESENT — buying the house!) |
| 37 | The Catacombs | **Villefort** (Valentine's father, the threat), **Franz** (the arranged marriage) |
| 49 | Haydée | **Fernand** (the French officer who betrayed her father), **Ali Pasha** (her father) |
| 53 | Robert le Diable | **Fernand/Morcerf** (she recognizes him in the audience), **Dantès** (present at opera) |
| 62 | Ghosts | **Dantès** (the Auteuil house is his weapon), **Mme Danglars** (connected to the secret) |
| 69 | Information | **Fernand/Morcerf** (the Janina story is about HIM), **Albert** (it's about his father) |
| 75 | Signed Statement | **Villefort** (his father killed Franz's father), **Gen. d'Épinay** (killed by Noirtier — new minor ref) |
| 86 | The Trial | **Albert** (his father is being destroyed) |
| 89 | Nocturnal Interview | **Albert** (she's begging for his life), **Fernand** (the source of the conflict) |
| 92 | The Suicide | **Dantès** (Fernand discovers his identity), **Mercédès** (left him), **Albert** (left him) |

### Tier 3 — Minor but Meaningful Gaps

| Ch | Missing Referenced |
|----|--------------------|
| 35 | Franz, Albert (they're together) |
| 48 | Villefort (his household), Valentine (discussed) |
| 51 | Franz (the arranged marriage pushing them) |
| 56 | Villefort (Andrea is his son), Bertuccio (raised Benedetto) |
| 65 | Villefort (the affair), Eugénie (discussed) |
| 67 | Benedetto/Andrea (cases piling up) |
| 72 | Valentine (at risk), Noirtier (household context) |
| 74 | Mme de Villefort (suspected poisoner) |
| 76 | Caderousse (the threat to Andrea's cover) |
| 78 | Haydée (the weapon), Albert (will be affected) |
| 80 | Haydée (the planned testimony) |
| 87 | Dantès (target of the challenge), Fernand (the cause) |
| 91 | Fernand (they're leaving him) |
| 93 | Mme de Villefort (the poisoner), Maximilian (desperate) |
| 95 | Valentine (the victim), Dantès (taught Mme de Villefort about poisons) |
| 99 | Andrea/Benedetto (must prosecute him) |
| 101 | Valentine (the target) |
| 105 | Maximilian (mourning), Dantès (orchestrated the fake death) |
| 107 | Villefort (about to face his son) |
| 108 | Andrea/Benedetto (the defendant) |
| 110 | Benedetto (the courtroom bombshell), Dantès (caused all this) |
| 111 | Édouard (the innocent child — killed by his mother) |
| 113 | Albert (referenced — chose military service) |
| 114 | Dantès (Vampa works for him) |
| 115 | Dantès (the torturer behind the scenes) |

## Plan

- [x] 1. Tier 1 fixes — Major confession/flashback chapters (7 chapters)
- [x] 2. Tier 2 fixes — Subject-of-chapter gaps (16 chapters)
- [x] 3. Tier 3 fixes — Minor but meaningful gaps (25 chapters)
- [x] 4. Review — verify no rendering issues, spot check a few chapters

## Review

### Summary
- **48 chapters updated** across all 3 tiers
- **~80 new referenced character entries** added (went from ~234 to 314 total character entries, 84 referenced)
- **No code changes** — all data-only edits to the `D` chapter object
- **JavaScript validated** — all 117 chapters parse correctly

### Key fixes
- **Ch 26** (Caderousse's confession): Added 6 referenced characters — was the biggest gap. Caderousse tells the fate of every major character.
- **Ch 43-45** (Bertuccio's confession): Added Dantès as present (he was literally in the room!), plus all characters discussed in the backstory.
- **Ch 77** (Haydée's story): Added Fernand, Ali Pasha, Dantès.
- **Ch 17**: Faria deduces all 3 conspirators — they're now listed.
- **Ch 19**: Dantès added as present at Faria's death (was completely missing).
- **Ch 29**: Dantès added as present (he's buying the house!).
- **Ch 92**: Added Dantès, Mercédès, Albert to Fernand's suicide chapter.
- **Ch 111**: Added Édouard (the innocent child killed by his mother) — the moral weight of the revenge.
- Numerous chapters now show the characters being investigated, accused, mourned, or schemed about.

## Notes
- Only adding characters who are **substantially discussed** — not every name-drop
- Using existing `s:"referenced"` status, which already renders with purple badge
- A few chapters have characters listed as "referenced" who should actually be "present" (like Dantès in ch 29, 43, 45 — he's literally in the room listening). Will fix those too.
- Keeping descriptions spoiler-safe relative to the chapter number

# indian-law

A Claude Code plugin for Indian civil, criminal, and Hindu family law: statute lookup,
pleading drafts, and procedure guidance — grounded in real source text, not model
memory.

## Why this exists

IPC, CrPC, and the Indian Evidence Act were replaced by the BNS, BNSS, and BSA on
1 July 2024. Section numbers do not map 1:1 (murder moved from IPC §302 to BNS §103;
FIR registration moved from CrPC §154 to BNSS §173). Separately, the Hindu Succession
Act, 1956 was substantially rewritten by a 2005 amendment (daughters became
coparceners by birth, among other changes) — easy to miss if you only have the
original text. An LLM's training data blends pre- and post-amendment material, and
there's no live Indian case-law database connected here — so this plugin is built to
answer from bundled source documents rather than recollection, and to say plainly when
something isn't in those sources or couldn't be fully verified.

## What's bundled (`sources/`, extracted to plain text in `data/text/`)

| Category | Files | Source |
|---|---|---|
| Bare acts (criminal) | BNS 2023, BNSS 2023, BSA 2023 (full official text) | mha.gov.in (BNS, BSA), prsindia.org (BNSS) |
| Official crosswalks | BNS↔IPC, BNSS↔CrPC, BSA↔Indian Evidence Act correspondence tables | bprd.nic.in (Bureau of Police Research & Development, MHA) |
| Course material — civil/criminal procedure | LB-201 (Evidence/BSA), LB-203 (Crimes-II/BNSS), LB-104 (Crimes-I/BNS), LB-302 (CPC & Limitation), LB-502 (Drafting, Pleading & Conveyance) — DU LL.B. syllabi with curated Supreme Court case citations and real pleading templates | lawfaculty.du.ac.in |
| Course material — Hindu family law | LB-105 (Family Law-I) and LB-202 (Family Law-II) — **Hindu-law units only** (marriage, matrimonial remedies, maintenance, adoption, minority/guardianship, joint family/coparcenary, partition, and Hindu Succession Act topics); both also contain Muslim personal law sections that are explicitly out of scope for this plugin and not used | lawfaculty.du.ac.in |
| Course material — drafting substance | LB-204 (Property Law), LB-102 (Contract), LB-301 (Constitutional Law-I, structure/federalism — not fundamental rights) — supplementary case law for conveyancing and agreement drafting; LB-106 (Jurisprudence-I) is bundled but only marginally useful for drafting | lawfaculty.du.ac.in |
| Hindu family law — bare acts | Hindu Marriage Act 1955 (clean, verified), Hindu Succession Act 1956 + its 2005 Amendment Act (both needed together — see limitations), Guardians and Wards Act 1890 (clean, verified) | familycourts.mphc.gov.in (Madhya Pradesh High Court), sclsc.gov.in (Supreme Court Legal Services Committee), cra.tn.gov.in (Tamil Nadu govt) |
| Hindu family law — degraded | Hindu Adoptions and Maintenance Act 1956 (source is a scanned PDF with no text layer — unusable as bundled text, open the source PDF directly instead); "Hindu Minority and Guardianship Act" file is actually a Madhya Pradesh State Judicial Academy case-law digest on that Act's subjects, not the Act itself | legislative.assam.gov.in, familycourts.mphc.gov.in |

All of it is public, official, or academic material — no proprietary or paywalled
content. See each skill's `SKILL.md` for exactly which files it reads, and their
per-file caveats — a few of these sources have real, documented limitations (see below).

## Skills

- **statute-lookup** — look up a BNS/BNSS/BSA section (or its old IPC/CrPC/Evidence Act
  equivalent) or a Hindu family law section, quoted from the actual bundled text, plus
  relevant leading cases from the DU syllabus and (for guardianship/custody) the MP
  Judicial Academy case digest.
- **draft-pleading** — draft a plaint, bail application, writ petition, HMA divorce/
  judicial-separation/restitution/custody petition, maintenance application, Section
  138 NI Act complaint, sale/lease/gift deed, will, and more, from real Delhi-court-
  format templates.
- **procedure-guide** — step-by-step walkthroughs of criminal procedure under BNSS
  (FIR → investigation → arrest → bail → chargesheet → trial), civil procedure under
  CPC (plaint → written statement → issues → evidence → judgment), and Hindu Marriage
  Act / Family Court procedure (jurisdiction, timelines, in-camera proceedings,
  custody), with governing sections and cases at each stage.

Slash commands `/lookup-section`, `/draft-pleading`, and `/explain-procedure` invoke
these directly; the skills also trigger automatically on matching natural-language
requests.

## Install

**One-off / try it out** — loads only for that session:

```bash
claude --plugin-dir ~/Documents/GitHub/indian-law-plugin
```

**Persistent** — registers it so every future `claude` session has it, no flag needed.
Run inside an interactive `claude` session:

```
/plugin marketplace add ~/Documents/GitHub/indian-law-plugin
/plugin install indian-law@indian-law
```

This works because `.claude-plugin/marketplace.json` in this repo declares the repo
itself as a local plugin source — `/plugin marketplace add` just needs to be pointed at
the repo root.

## Limitations — read before relying on this for real matters

- **Delhi-specific drafting conventions.** The pleading templates use Delhi District
  Court / Delhi High Court cause-title and formatting conventions. Structure is
  broadly standard across India, but exact wording, court-fee schedules, and local
  practice directions vary by state and district — verify before filing elsewhere.
- **Hindu Succession Act needs two files read together.** The bundled base text is the
  *original 1956 Gazette text*. It was substantially amended in 2005 (§4(2) omitted,
  §6 rewritten to give daughters coparcenary rights by birth, §23/§24 omitted, §30 and
  the Schedule amended). The amendment file is bundled too — always cross-check both;
  never quote the base file's original §6/§23/§24 as current law.
- **Hindu Adoptions and Maintenance Act text is unusable** — the only source found is a
  scanned PDF with no text layer, and this build has no OCR tool installed. The PDF
  itself is in `sources/`; open it directly with the Read tool (which can view PDF
  pages as images) rather than expecting grep-able text.
- **The "Hindu Minority and Guardianship Act" file is not the Act.** It's a genuine
  Madhya Pradesh State Judicial Academy case-law digest on that Act's subject matter —
  useful for real case citations, but it doesn't contain the Act's own section text. No
  bare-act source for this Act is bundled.
- **LB-105 and LB-202 are scoped to their Hindu-law units only.** Both course files
  also contain Muslim personal law material (marriage, divorce, maintenance, gifts,
  wills, inheritance) — this plugin covers Hindu family law only, so those sections are
  bundled but deliberately not used by any skill.
- **The drafting-substance files have narrower fit than their subject names suggest.**
  LB-301 (Constitutional Law-I) covers Union/State structure and federalism, not
  fundamental rights — limited use for writ petitions specifically. LB-106
  (Jurisprudence-I) is legal theory, not drafting-relevant case law, and is the least
  useful of the bundled files for actually drafting a document.
- **No live case-law database.** Case citations come only from the curated DU syllabus
  lists and the MP Judicial Academy digest bundled here. Anything outside those lists
  is explicitly flagged as unverified rather than answered from memory — but that also
  means coverage is limited to what those sources cite.
- **Static snapshot.** These are 2025-era editions of the source documents (or, for the
  Hindu Succession Act, 1956 plus a verified 2005 amendment — not necessarily every
  amendment since). Statutes get amended further, syllabi get revised annually, and
  case law develops. Nothing here auto-updates — re-download from the sources listed
  above periodically, or before relying on this for anything time-sensitive.
- **Not a substitute for professional judgment or review.** This produces drafts and
  research starting points for someone who already knows how to practice law — not
  final filings or legal advice.

## Updating the source text

If you re-download a PDF into `sources/`, re-run extraction:

```bash
pip3 install --user pypdf   # once
python3 scripts/extract_text.py
```

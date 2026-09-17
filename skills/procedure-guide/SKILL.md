---
name: procedure-guide
description: Explains Indian civil, criminal, and Hindu family court procedure step by step — how a criminal case moves from FIR through investigation, arrest, bail, chargesheet, and trial under the BNSS (which replaced the CrPC on 1 July 2024); how a civil suit moves from plaint through written statement, framing of issues, evidence, and judgment under the CPC; and how a Hindu Marriage Act petition (divorce, judicial separation, restitution) or a maintenance/custody/guardianship application actually proceeds through Family Court — citing the governing sections and leading cases at each stage. Use whenever the user asks "what happens after an FIR is filed", "how does a bail application work", "what's the process for filing a civil suit", "what are the stages of a criminal trial", "how do I get anticipatory bail", "how long does a mutual consent divorce take", "what's the procedure for a custody case", or any other question about the sequence, timeline, or mechanics of an Indian court process, rather than about a specific section's text (for that, use statute-lookup) or drafting a document (for that, use draft-pleading).
---

# Indian civil/criminal procedure, stage by stage

## Grounding

Don't reconstruct procedure from general knowledge — BNSS changed real mechanics from
CrPC (timelines, e-filing of FIRs, forensic requirements for serious offences, etc.),
and getting the sequence or the governing section wrong is exactly the kind of error
this plugin exists to avoid. Build every answer from:

- `data/text/coursematerial/LB203_LawOfCrimes2_BNSS_2025.txt` for criminal procedure —
  its topic list (near the start of the file, before full case-report text begins)
  breaks the subject into stages: introduction/definitions, initiation of a criminal
  case, investigation (arrest, search and seizure), bail (including anticipatory bail
  and cancellation), and onward through trial. Each topic names its governing BNSS
  sections and a curated set of real Supreme Court cases.
- `data/text/coursematerial/LB302_CPC_Limitation_2025.txt` for civil procedure — same
  structure, organized by CPC topic (jurisdiction, parties, pleadings, summary
  procedure, appeals, execution, limitation, etc.)
- `data/text/coursematerial/LB201_LawOfEvidence_BSA_2025.txt` for how evidence is
  taken/proved during a trial
- `data/text/statutes/BNSS_2023.txt` and `data/text/statutes/BNS_2023.txt` (or CPC text
  if bundled) for the actual section text once you know which sections govern a stage —
  use the **statute-lookup** skill's approach for this
- The BPRD crosswalks in `data/text/crosswalks/` if the user is asking about a case or
  situation that started before 1 July 2024, since it may still be governed by CrPC
- `data/text/statutes/hindu-family-law/` for Hindu family law procedure — the Hindu
  Marriage Act's own §§19–28A (jurisdiction, procedure, appeals, in-camera proceedings)
  govern how HMA petitions actually move through court, layered on top of ordinary CPC
  procedure and the Family Courts Act, 1984's own procedural simplifications (informal
  procedure, mandatory conciliation, in-camera hearings). The Hindu Minority and
  Guardianship Act and Guardians and Wards Act govern custody/guardianship procedure.

## Family Court procedure specifically

A Hindu Marriage Act or custody/maintenance matter doesn't follow the plain CPC or
BNSS sequence — the Family Courts Act, 1984 modifies it (a Family Court judge can
follow its own procedure without being bound by the CPC beyond taking evidence, there's
a statutory push toward conciliation/settlement before adjudication, and proceedings
can be held in camera on request). When asked about this:

1. Read the Hindu Marriage Act's own procedural sections (§19 place of institution,
   §21 CPC's application, §21-A power to transfer petitions, §21-B expeditious
   trial/disposal, §22 in-camera proceedings, §23 decree conditions, §23-A relief for
   the respondent, §25 permanent alimony, §26 custody, §28 appeals — confirmed against
   `data/text/statutes/hindu-family-law/HinduMarriageAct_1955.txt`) rather than
   assuming ordinary civil-suit procedure applies unmodified.
2. Note the one-year bar on presenting a divorce petition from the date of marriage
   (HMA §14), and the six-month-to-eighteen-month cooling-off window between the two
   motions in a mutual-consent divorce (HMA §13-B(2)) — these are exactly the kind of
   timeline specifics people ask this skill for.
3. For custody, both the Hindu Minority and Guardianship Act and the Guardians and
   Wards Act can apply. **Only the Guardians and Wards Act's actual section text is
   bundled** (`data/text/statutes/hindu-family-law/GuardiansAndWardsAct_1890.txt`,
   confirmed clean — its §17 "matter to be considered by the court in appointing
   guardian" is the operative welfare-of-the-minor provision to cite from directly).
   The HMGA file bundled here is a case-law digest, not the Act itself — it's widely
   known that HMGA also enshrines welfare-of-the-minor as paramount (commonly cited as
   §13), but that specific section's wording isn't confirmed against bundled bare-act
   text, so say so and don't state its precise text as read-and-verified.

## Workflow

1. **Identify which procedure** (criminal under BNSS, or civil under CPC) and roughly
   which stage the user is asking about.

2. **Find the relevant topic block** in the matching course file:
   ```bash
   grep -n -B2 -A20 -i "^4.  Bail" data/text/coursematerial/LB203_LawOfCrimes2_BNSS_2025.txt
   ```
   This gives you the governing sections and the curated case list for that stage in
   one place.

3. **Pull the actual section text** for the key provisions at each stage from the BNSS/
   BNS/CPC statute text so you're citing what the section actually says, not just its
   number.

4. **Present the answer as an ordered sequence of stages**, each with: what happens,
   the governing section(s), and (where directly relevant) the leading case from the
   syllabus list — not as an undifferentiated narrative paragraph. A lawyer or student
   asking "what happens after an FIR" wants to be able to see the steps and check a
   section number quickly, not parse prose.

5. **Note where BNSS changed the old CrPC mechanics**, since that's usually exactly why
   someone is asking (e.g. FIR registration timelines, mandatory forensic
   investigation/videography for offences carrying 7+ years' punishment, the shift from
   CrPC §154 to BNSS §173, expanded use of electronic/audio-video means). Don't state a
   change confidently unless it's actually reflected in the bundled BNSS text or the
   BPRD comparison notes — some things carried over unchanged.

6. **If the user's facts predate 1 July 2024**, or they specifically ask about a
   pending case that started under the old regime, say the old code (CrPC/IPC/Evidence
   Act) likely still governs procedurally under the transitional provisions, and that
   this should be confirmed rather than assumed — this plugin's statute text is for the
   new codes, so flag that old-code section text isn't bundled here to quote verbatim.

## Always close with

A note that local court practice directions, e-filing rules, and administrative
timelines (as opposed to the statutory ones) can vary by jurisdiction and change
without amending the bare Act, so the specific court's current practice should be
checked for anything time-sensitive like limitation periods or bail hearing timelines.

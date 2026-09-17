---
name: statute-lookup
description: Looks up sections of Indian criminal, evidence, and Hindu family law — the Bharatiya Nyaya Sanhita (BNS), Bharatiya Nagarik Suraksha Sanhita (BNSS), and Bharatiya Sakshya Adhiniyam (BSA), which replaced the IPC, CrPC, and Indian Evidence Act on 1 July 2024, plus the Hindu Marriage Act 1955, Hindu Succession Act 1956 (as amended in 2005), Hindu Adoptions and Maintenance Act 1956, Hindu Minority and Guardianship Act 1956, and Guardians and Wards Act 1890 — from official bundled source text, and maps old section numbers to new ones (and vice versa) using the official BPRD correspondence tables. Also surfaces the leading Supreme Court cases relevant to a section or procedural topic, from a curated Delhi University LL.B. syllabus. Use this whenever the user cites or asks about a section number in any of these Acts, asks "what section covers X", asks for the new-code equivalent of an old IPC/CrPC/Evidence Act section, asks whether an offence is cognizable/bailable/compoundable, asks about grounds for divorce/judicial separation, coparcenary or inheritance rights, maintenance, custody, or guardianship under Hindu law, or asks what case law governs a procedural point like FIR registration, arrest, bail, or admissibility of evidence. Do not rely on memorized section numbers or case citations for these codes — always verify against the bundled source text first, since IPC/CrPC/BNS/BNSS numbering is easy to conflate, and the Hindu Succession Act's original 1956 text was substantially amended in 2005 — getting either wrong has real consequences for a filing.
---

# Indian statute & case-law lookup

## Why this exists

BNS, BNSS, and BSA replaced IPC, CrPC, and the Indian Evidence Act on 1 July 2024.
Section numbers do not map cleanly (e.g. murder moved from IPC §302 to BNS §103; FIR
registration moved from CrPC §154 to BNSS §173). A model's training data mixes pre- and
post-2024 material, so a section number or "what does the law say" answer given from
memory alone is genuinely likely to cite the wrong code or the wrong section. Every
factual claim this skill makes about a section number, section text, or case citation
must trace back to one of the bundled source files below — never to recollection.

## Bundled sources (ground every answer in these)

All under this plugin's `data/text/` (plain text extracted from the PDFs in `sources/`):

| File | What it is |
|---|---|
| `statutes/BNS_2023.txt` | Bharatiya Nyaya Sanhita, 2023 — full official text (substantive criminal law) |
| `statutes/BNSS_2023.txt` | Bharatiya Nagarik Suraksha Sanhita, 2023 — full official text (criminal procedure) |
| `statutes/BSA_2023.txt` | Bharatiya Sakshya Adhiniyam, 2023 — full official text (law of evidence) |
| `crosswalks/BNS_to_IPC_comparison.txt` | Official BPRD (Bureau of Police Research & Development, MHA) correspondence table, BNS ↔ IPC |
| `crosswalks/BNSS_to_CrPC_comparison.txt` | Official BPRD correspondence table, BNSS ↔ CrPC |
| `crosswalks/BSA_to_IEA_comparison.txt` | Official BPRD correspondence table, BSA ↔ Indian Evidence Act |
| `coursematerial/LB203_LawOfCrimes2_BNSS_2025.txt` | DU LL.B. syllabus for BNSS — near the top (before the full case-report text starts), each procedural topic (initiation of case, investigation, arrest, bail, etc.) lists its governing sections and a curated set of real, correctly-cited Supreme Court cases |
| `coursematerial/LB302_CPC_Limitation_2025.txt` | Same, for the Code of Civil Procedure & Limitation Act — topics with sections/orders and leading cases |
| `coursematerial/LB201_LawOfEvidence_BSA_2025.txt` | Same, for BSA / law of evidence |
| `statutes/hindu-family-law/HinduMarriageAct_1955.txt` | Hindu Marriage Act, 1955 — full text (marriage, restitution, judicial separation, nullity, divorce) |
| `statutes/hindu-family-law/HinduSuccessionAct_1956.txt` | Hindu Succession Act, 1956 — **original 1956 Gazette text, pre-amendment.** See the Hindu Succession Act warning below before using this file alone. |
| `statutes/hindu-family-law/HinduSuccessionAmendmentAct_2005.txt` | Hindu Succession (Amendment) Act, 2005 — the amendment that superseded parts of the file above. Must be read together with it, not instead of it. |
| `statutes/hindu-family-law/HinduAdoptionsMaintenanceAct_1956.txt` | **Empty — do not use.** The source PDF (Assam Legislative Department) is a scan with no text layer, and no OCR tool was available when this plugin was built. Read `sources/statutes/hindu-family-law/HinduAdoptionsMaintenanceAct_1956.pdf` directly with the Read tool instead (it renders PDF pages as images, so this still works) when you need Hindu Adoptions and Maintenance Act text. |
| `statutes/hindu-family-law/HinduMinorityGuardianshipAct_1956.txt` | **Not the Act.** This is a Madhya Pradesh State Judicial Academy topical case-law digest on Hindu Minority and Guardianship Act subjects (guardianship of joint family property, natural guardian's powers, custody/welfare principles) — genuinely useful for real, correctly-cited case law (e.g. *Gaurav Nagpal v. Sumedha Nagpal*, *Githa Hariharan v. RBI*, *Nil Ratan Kundu v. Abhijit Kundu*, *Roxann Sharma v. Arun Sharma*, *Surya Vadanan v. State of T.N.*), but it does not contain the Act's own section text — no bare-act source for this Act is bundled. If you need the actual wording of a specific HMGA section, say so plainly and use a web tool if available rather than reciting a remembered section number as fact. |
| `statutes/hindu-family-law/GuardiansAndWardsAct_1890.txt` | Guardians and Wards Act, 1890 — full text, confirmed clean (general guardianship/custody law; supplements the Hindu Minority and Guardianship Act) |

The full bare-act PDFs and DU course PDFs are in `sources/` if you need to open the
original for a page image or a provision the text extraction may have garbled.

**Provenance note on the Hindu family law sources:** unlike the BNS/BNSS/BSA text
(straight from mha.gov.in / prsindia.org / bprd.nic.in), these five acts were pulled
from secondary `.gov.in` mirrors (a Madhya Pradesh High Court Family Courts workshop
resource page, the Supreme Court Legal Services Committee, and the Assam Legislative
Department) because indiacode.nic.in's own bitstream links were returning 404s when
this plugin was built. They are official-body-hosted, not random blogs, but they are
not indiacode.nic.in's continuously-maintained consolidated text — if indiacode.nic.in
is reachable when you're using this skill, and the question is high-stakes, prefer
checking there over trusting these files as automatically current.

## Workflow

**1. Work out which code actually governs.** BNS = what conduct is an offence and its
punishment. BNSS = the procedure (FIR, arrest, bail, chargesheet, trial stages, search
and seizure). BSA = what evidence is admissible and how it's proved. If the user's
question spans more than one (e.g. "can the police arrest without a warrant for this"),
say so and check more than one file.

**2. If the user cites an old-code section (IPC/CrPC/Evidence Act) or asks for an
equivalent**, check the relevant crosswalk file first. These are PDF tables (new-code
section | subject | old-code section | comparison note) flattened into wrapped plain
text, so **the old-code number does not reliably sit at the start of a line** — a
line-anchored grep like `^302` will mostly find rows where the *new* code's section
happens to be 302, not rows discussing old IPC §302. Search by subject/offence name
instead, which is far more reliable, and use the number only as a secondary check:

```bash
grep -n -i -B2 -A6 "murder" data/text/crosswalks/BNS_to_IPC_comparison.txt
```

If you don't know the offence name for an old section number, do an unanchored
whole-word search for the number and read enough surrounding context (a few lines
before and after) to work out which column it's actually in — the new-code section
number for that row appears just before the subject phrase, and the old-code number
appears right after it, followed by the comparison note (e.g. "No change." /
"No Change, except..."). Read the comparison note either way, since many provisions
were merged, split, or substantively changed, not just renumbered — don't assume a 1:1
mapping until the note confirms it.

**3. Look up the actual section text** in the relevant statute file. Section numbers in
the extracted text appear as `103.(1) Whoever commits murder...` — grep for the number
at the start of a line to avoid matching cross-references elsewhere in the text:

```bash
grep -n "^103\." data/text/statutes/BNS_2023.txt
```

Then read enough surrounding lines (or open the source PDF at that page, using the
`===== PAGE n =====` markers the extraction inserted) to get the complete provision —
sections can run many lines, and sub-sections/provisos matter.

**4. Quote the provision, don't paraphrase it, when the user needs exact wording** (e.g.
for a filing or an opinion). Always name the Act, year, and section number in the
answer, and note it's sourced from the official gazette/bill text bundled with this
plugin, e.g. "BNS 2023, §103(1)".

**5. For cognizable/bailable/compoundable classification**, BNSS carries this in its
First Schedule (classification of offences) — search the BNSS text for the offence's
BNS section number within the schedule tables rather than guessing from the offence
type.

**6. For case law**, search the topic sections near the start of the relevant DU course
file (before the full case-report reproductions begin further into the file — look for
a heading like `Topics` or `Topic 1 :` early in the file):

```bash
grep -n -B3 -A15 -i "bail" data/text/coursematerial/LB203_LawOfCrimes2_BNSS_2025.txt | head -60
```

These citations (case name, court, year, SCC/AIR/SCALE reference) are as edited by DU
Faculty of Law for the current syllabus — use them as-is rather than reconstructing a
citation from memory. **If the user asks about a case that isn't in these bundled
lists**, say plainly that it isn't in the bundled sources; if web tools are available,
use them to pull the actual text from a reliable source (e.g. the court's own judgment,
indiankanoon.org) rather than stating a remembered citation, and flag it as needing
verification either way. Never present a case name, citation, or holding you are not
reading directly from a source as settled fact.

## Hindu family law — the Hindu Succession Act needs two files, not one

The bundled `HinduSuccessionAct_1956.txt` is a scan of the **original 1956 Gazette
notification** — it is not a consolidated, currently-in-force text. The Hindu
Succession (Amendment) Act, 2005 substantially rewrote it, and this plugin verified
during build that the bundled base file still shows the pre-amendment wording. The
2005 amendment:

- **Omitted §4(2)** (the agricultural land carve-out)
- **Substituted §6 entirely** — this is the big one: a daughter of a coparcener now
  becomes a coparcener *by birth*, in her own right, with the same rights and
  liabilities as a son, in Mitakshara coparcenary property. The original §6 text in the
  base file (survivorship devolving only through male coparceners, subject to a proviso)
  is superseded and **must not be quoted as current law**.
- **Omitted §23** (the old restriction on a female heir's right to claim partition of a
  dwelling house) and **§24** (the old disqualification of certain widows who remarry)
- **Amended §30** to gender-neutral language
- **Amended the Schedule's Class I heirs** to add several descendants through
  pre-deceased daughters

Before answering any question about coparcenary property, a daughter's or widow's
inheritance rights, or Schedule Class I heirs, read both files together:

```bash
grep -n -B3 -A25 "^6\." data/text/statutes/hindu-family-law/HinduSuccessionAct_1956.txt
grep -n -B3 -A30 "Substitution of new section for section 6" data/text/statutes/hindu-family-law/HinduSuccessionAmendmentAct_2005.txt
```

Quote the *amendment's* wording as the current position, and only mention the original
wording to explain what changed if that's useful context. This plugin has only
confirmed the 2005 amendment against the base text — it has not exhaustively checked
the other four Hindu family law acts (Marriage, Adoptions and Maintenance, Minority and
Guardianship, Guardians and Wards) section-by-section for later amendments, so treat
anything that looks like it could have been amended (e.g. ages, procedural timelines)
with the same "verify before relying on it" posture rather than assuming they're
necessarily current in full.

## Always close with

A short note that this is drawn from the bundled official/academic text as of this
plugin's build date, and that anyone relying on it for an actual filing or opinion
should cross-check against the current gazette-notified text and any amendments made
since, since statutes get amended and this plugin doesn't auto-update.

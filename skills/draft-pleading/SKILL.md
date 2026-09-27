---
name: draft-pleading
description: Drafts Indian court pleadings and applications: plaints, written statements, bail/anticipatory bail applications, writ petitions, Hindu Marriage Act divorce/judicial-separation/restitution/custody petitions, maintenance applications, Section 138 NI Act complaints, consumer and domestic violence complaints, probate/succession petitions, and conveyancing documents (sale/lease/gift deeds, wills, POAs, agreements), using real Delhi-court-format templates plus the actual text of the Hindu Marriage, Succession, Adoptions and Maintenance, Minority and Guardianship, and Guardians and Wards Acts for family matters. Use whenever the user asks to draft, prepare, or write a plaint, petition, application, complaint, affidavit, deed, will, or agreement for an Indian court or transaction, even from a plain description of the situation without naming the document type.
---

# Draft an Indian pleading or conveyancing document

## What this is grounded in

`references/template-index.md` indexes ~27 real pleading/application templates and 8
conveyancing document templates from `data/text/coursematerial/LB502_Drafting_Pleading_Conveyance_2025.txt`
(DU LL.B. Paper LB-502, "Drafting, Pleading and Conveyance", 2025 edition). These are
genuine Delhi District Court / Delhi High Court format templates, not invented from
scratch — use them as the structural skeleton rather than freehand-drafting from
general knowledge of Indian civil/criminal procedure, which is more likely to miss a
convention (verification clause wording, cause-title layout, court-fee schedule
reference) that local practice expects.

## Supplementary substantive-law grounding

The LB502 templates give you the *form*. For the *substance* behind certain document
types, these additional bundled DU course files give real, correctly-cited case law —
use them when a draft needs more than the template's boilerplate to be actually sound,
not as a substitute for the template itself:

- **Conveyancing documents (sale deed, lease deed, gift deed, mortgage, agreement for
  sale)**: `data/text/coursematerial/LB204_PropertyLaw_2022.txt` covers exactly this —
  transfer of property, conditional transfers, vested/contingent interests, mortgages,
  leases and licenses, and gifts, each with governing Transfer of Property Act sections
  and cases. If a conveyancing draft needs a clause reflecting a real legal
  requirement (e.g. what makes a gift valid, what a valid mortgage requires), check
  here rather than drafting from general knowledge of property law.
- **Agreements generally**: `data/text/coursematerial/LB102_LawOfContract_2023.txt`
  covers contract formation, essential validity requirements, breach, and remedies —
  useful grounding for agreement-for-sale or other contractual drafting.
- **Writ petitions**: `data/text/coursematerial/LB301_ConstitutionalLaw1_2022.txt`
  covers the Union/State structure, legislative competence, and judiciary — it does
  **not** cover fundamental rights (that's Constitutional Law-II, not bundled here), so
  its actual usefulness for a writ petition asserting a fundamental-rights violation is
  limited. Don't overstate what this file grounds; for most writ petitions the LB502
  template plus statute-lookup's approach to the specific right/statute in question
  will matter more.
- **Jurisprudence** (`data/text/coursematerial/LB106_JurisprudenceI_LegalMethod.txt`)
  is bundled but is the least directly useful of these for drafting — it's legal theory
  and sources of law, not drafting-relevant case law. Don't reach for it unless a
  question is genuinely about legal method or interpretation, not about drafting a
  specific document.

## Before drafting, get the facts you need

Don't guess case-specific facts. If the user hasn't given you enough to fill the
template, ask — at minimum you typically need:

- Which court/forum (district court, which district; High Court; Family Court;
  tribunal), and whether the user knows the specific court or needs a placeholder
- Full party names, parentage/address details as required by the cause title
- The specific relief sought
- The key facts giving rise to the claim, including dates
- For criminal matters: FIR number, police station, sections invoked (verify these
  against current BNS/BNSS via the **statute-lookup** skill rather than assuming the
  user's FIR sections are current or correctly cited)

Where a fact genuinely isn't available yet, leave a clearly marked placeholder (e.g.
`[FILL: date of agreement]`) rather than inventing one — a fabricated date or amount in
a sworn pleading is a real problem, not a cosmetic one.

## Workflow

1. **Identify the right template** from `references/template-index.md`. If nothing
   matches closely, say so and draft from the closest analogous template plus general
   pleading structure (cause title → parties → facts in numbered paragraphs → relief/
   prayer → verification), rather than silently picking something unrelated.

2. **Pull the template's actual text**:
   ```bash
   sed -n '<start>,<end>p' data/text/coursematerial/LB502_Drafting_Pleading_Conveyance_2025.txt
   ```
   Re-confirm the line numbers with the grep pattern given in the index first — they're
   only as reliable as the last extraction run.

3. **Adapt it to the user's facts** — replace bracketed/blank placeholders in the
   template with the supplied facts, keep the paragraph numbering and section
   structure, keep formal drafting language consistent with the template's register.

4. **Verify every statutory citation you write into the draft** (sections of BNS,
   BNSS, BSA, CPC, the Hindu Marriage Act, or any other Act named in the pleading)
   against the current law using the **statute-lookup** skill — templates from a 2025
   course book may still cite provisions correctly, but don't propagate a citation into
   a live draft without checking it. This matters most for: anything criminal (BNS/BNSS
   section numbers are new and easy to get wrong); a cause of action that might predate
   1 July 2024 (the old IPC/CrPC/Evidence Act sections are then correct to plead, not
   the new ones); and **anything touching Hindu Succession Act §4(2)/§6/§23/§24/§30 or
   the Schedule** — the bundled base text is the original 1956 version, and these were
   substantively changed by the 2005 amendment (see that skill's dedicated warning on
   this). Pleading the wrong-era or superseded section is a real defect, not a
   formatting nitpick.

5. **Include the verification/affidavit clause** matching the document type — the
   templates show the standard Delhi-court verification wording; keep it.

6. **Flag jurisdiction-specific risk.** These templates use Delhi cause-title and
   filing conventions. If the user is filing elsewhere, say plainly that cause-title
   format, court-fee valuation, stamp duty, and local practice directions vary by
   state/district and should be checked against that jurisdiction's rules before
   filing — don't imply the Delhi format is universal.

## Always close with

A short reminder that this is a draft built from a course-material template, not a
substitute for review by the instructing advocate — court fees, stamp duty, annexure
requirements, e-filing format, and local practice directions should be confirmed before
filing, and any statutory citation should be independently checked against the current
gazette-notified text.

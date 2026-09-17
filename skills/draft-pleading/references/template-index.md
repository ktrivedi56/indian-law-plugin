# Template index — LB502 Drafting, Pleading and Conveyance (DU, 2025)

Source file: `data/text/coursematerial/LB502_Drafting_Pleading_Conveyance_2025.txt`
(extracted from `sources/coursematerial/LB502_Drafting_Pleading_Conveyance_2025.pdf`)

All templates use **Delhi District Court / Delhi High Court** cause-title conventions
(e.g. "IN THE COURT OF DISTRICT JUDGE (DISTRICT ...), ... COURT, DELHI"). The structural
skeleton (cause title → parties → facts → prayer → verification) is standard across
India, but exact cause-title wording, court-fee rules, and local practice directions
vary by state/district — flag this when adapting a template outside Delhi.

Line numbers below are 1-indexed positions in the extracted text file, current as of
this plugin's build. **Before extracting a template, re-run
`grep -n -i "<heading>" data/text/coursematerial/LB502_Drafting_Pleading_Conveyance_2025.txt`
to confirm the line number still matches** — if the source file is ever re-extracted
these can shift.

## Civil pleadings & applications (Delhi courts)

| # | Document | Approx. lines | Locate with |
|---|----------|---------------|-------------|
| 1 | Summary suit for recovery, Order XXXVII CPC (variant A) | 691–809 | `SUIT UNDER ORDER XXXVII` |
| 2 | Summary suit for recovery, Order XXXVII CPC (variant B) | 810–854 | `SUIT UNDER ORDER XXXVII` (2nd match) |
| 3 | Suit for permanent injunction | 855–979 | `SENIOR CIVIL JUDGE` + `PLAINTIFF` |
| 4 | Interlocutory Application (IA) in a pending suit | 980–1111 | `IA  NO` |
| 5 | Civil suit (variant) | 1112–1165 | line-range only |
| 6 | Civil suit (variant) | 1166–1269 | line-range only |
| 7 | Civil suit (variant) | 1270–1352 | line-range only |
| 8 | Civil suit (variant) | 1353–1464 | line-range only |
| 9 | Caveat (High Court) | 1465–1632 | `CAVEAT NO` |
| 10 | Execution petition | 1633–1797 | `EXECUTION PETITION NO` |
| 11 | **Petition for restitution of conjugal rights**, HMA §9 | 1798–1891 | `RESTITUTION OF CONJUGAL RIGHTS` |
| 12 | **Petition for judicial separation**, HMA §10 | 1892–1986 | `JUDICIAL SEPARATION` |
| 13 | **Petition for divorce (contested)**, HMA §13 | 1987–2090 | `DECREE OF DIVORCE\nUNDER SECTION 13` |
| 14 | **Petition for divorce by mutual consent**, HMA §13-B(1) | 2091–2168 | `MUTUAL CONSENT` |
| 15 | Supporting affidavit for mutual-consent divorce petition (#14) | 2169–2218 | `AFFIDAVIT OF SMT` |
| 16 | Probate case (High Court, Testamentary Jurisdiction) | 2219–2343 | `PROBATE CASE` |
| 17 | Petition for Letters of Administration | 2344–2459 | `LETTERS OF ADMINISTRATION` |
| 18 | Succession petition | 2460–2658 | `SUCCESSION PETITION` |
| 19 | Writ petition (Civil) | 2659–2747 | `WRIT PETITION (CIVIL)` |
| 20 | Writ petition (Criminal) | 2748–3235 | `WRIT PETITION (CRL` |
| 21 | Bail application (CJM court) | 3236–3307 | `BAIL APPLICATION NO` |
| 22 | Anticipatory bail application (Sessions Court) | 3308–3386 | `ANTICIPATORY BAIL APPLICATION` |
| 23 | Criminal complaint under Section 138 Negotiable Instruments Act (cheque bounce) | 3387–3482 | `NI ACT` |
| 24 | **Maintenance application**, BNSS §144 (already current-law, not old CrPC §125) | 3483–3572 | `MAINTENANCE APPLICATION` |
| 25 | Consumer complaint (District Consumer Commission) | 3573–3697 | `CONSUMER COMPLAINT` |
| 26 | Contempt petition (High Court) | 3698–3787 | `CONTEMPT PETITION` |
| 27 | Complaint under Section 12, Protection of Women from Domestic Violence Act | 3788–~4088 | `DOMESTIC VIOLENCE ACT` |

## Family law — what's a real template vs. what isn't

Templates #11–15, #24, and #27 above are genuine drafted family-law templates. But an
explanatory passage in the source (around line 1710–1745, headed "PETITIONS UNDER THE
HINDU MARRIAGE ACT, 1955") *lists* several other matrimonial reliefs without providing
a full drafted template for them:

- Petition for nullity of marriage, HMA §11
- Petition for maintenance pendente lite, HMA §24
- Petition for permanent alimony and maintenance, HMA §25
- **Petition for custody of children, HMA §26**

For these, say plainly that no bundled *template* exists, then draft from the closest
analogous template's structure (cause title, verification clause) — e.g. the
restitution-of-conjugal-rights or mutual-consent divorce templates, since they share
the Family Court/HMA cause-title format. Unlike when this gap was first identified,
you now have the **actual substantive law** to ground the drafted paragraphs correctly
rather than guessing: read `data/text/statutes/hindu-family-law/HinduMarriageAct_1955.txt`
for the exact §11/§24/§25/§26 text. For a custody petition, ground it in
`data/text/statutes/hindu-family-law/GuardiansAndWardsAct_1890.txt` §17 (matter to be
considered by the court in appointing a guardian — welfare of the minor) — this file is
confirmed clean bare-act text. The bundled Hindu Minority and Guardianship Act file is
*not* the Act itself (it's a case-law digest — see the statute-lookup skill's notes),
so cite it for real supporting cases (e.g. Gaurav Nagpal, Githa Hariharan, Nil Ratan
Kundu, Roxann Sharma) rather than for the Act's own section wording, which isn't
bundled. Also check the **statute-lookup** skill's Hindu Succession Act amendment
warning if the matter touches inheritance alongside custody/maintenance.

This plugin only covers Hindu personal law. If the user's matter is under the Special
Marriage Act 1954, the Indian Divorce Act 1869 (Christian marriages), Muslim personal
law, or another personal law, say plainly that no bundled source covers it — don't
draft from general knowledge as if it were grounded the same way.

## Conveyancing documents

| Document | Locate with |
|----------|-------------|
| Will / Last Will and Testament | `grep -n -i "^WILL"` |
| Power of Attorney / General Power of Attorney | `grep -n -i "POWER OF ATTORNEY"` |
| Agreement for Sale | `grep -n -i "AGREEMENT FOR SALE"` |
| Sale Deed | `grep -n -i "^SALE DEED"` |
| Lease Deed | `grep -n -i "^LEASE DEED"` |
| Mortgage Deed | `grep -n -i "MORTGAGE"` |
| Partnership Deed | `grep -n -i "PARTNERSHIP DEED"` |
| Gift Deed | `grep -n -i "GIFT DEED"` |

To extract a template's full text once you have its starting line, read from that line
up to the next entry's starting line (or ~100–150 lines if adjacent boundary is
unknown), e.g.:

```bash
sed -n '3387,3482p' data/text/coursematerial/LB502_Drafting_Pleading_Conveyance_2025.txt
```

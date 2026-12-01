# Implementation and research evidence

This register summarizes the retained delivery records. It is not a new
historical evaluation. For a first use, start with the [main guide](../README.md).
For outstanding work, see the [production requirements](18-production-readiness.md).
The numbered milestone names below are identifiers used by the project records.

## Delivered work

| Milestone | Implementation and evidence | Status |
| --- | --- | --- |
| [M0: literature and prototype](06-research-method.md) | 132 references; 122 qualifying retained works; general proofs and counterexamples | Delivered |
| [M1: evidence](07-m1-delivery.md) | Versioned schema; 60 CLDF imports; 38 valid and 44 invalid fixtures; six independently transcribed source entries | Delivered |
| [M2: sound changes](08-m2-delivery.md) | Contextual rules and derivation certificates; 20 independently worked examples; 9,284 comparisons with a Python interpreter | Delivered |
| [M3: alignments and correspondences](09-m3-delivery.md) | Row preservation and feasible correspondence partitions; 140 synthetic sites; 67,081 pair and 6,392 partition comparisons | Delivered |
| [M4: reconstruction](10-m4-delivery.md) | Soundness and relative completeness for bounded search; 1,936 inverse sets; joint alternatives and incomplete searches | Delivered |
| [M5: Indo-European](11-m5-delivery.md) | 200 IE-CoR cognate sets, 843 reflexes, a 20-set review sample, published analyses and a Latin control | Computational checks passed; specialist review pending |
| [M6: Kuki-Chin and cross-branch comparison](12-m6-delivery.md) | 100 VanBik sets, 580 reflex records, a 50-set review core and 30 cross-branch dossiers; source-qualified paths and competing analyses | Computational checks passed; specialist review pending |
| [M7: generative protolexicons](15-m7-delivery.md) | Reflex-only inputs, proved compiler, complete inverse-graph certificates, globally shared models, 1,488 exact inverse-set comparisons and a 1,000-row benchmark | Delivered within declared model and word bounds |

M1's source-entry review and M2's worked derivations were completed by separate
AI agents. They assess transcription and rule application. M5 requires a PIE
specialist's assessment of the linguistic analyses; its [review record](../reviews/pie-signoff.md)
is pending. M6's [Sino-Tibetan specialist review](../reviews/sino-tibetan-signoff.md)
is also pending. The M2–M4 test cases are synthetic.

The M5 correspondence baseline reproduces 1 of 79 supported test reflexes;
54 further test reflexes are unsupported by its transcription or rule model.
The report retains every mismatch and unsupported record, together with 1,308
forward certificates and 310 inverse results. It measures agreement with
published reference forms within a declared candidate pool.

## Research library and proofs

- **127 PDFs, representing 122 qualifying distinct works**, retained locally: 5,184 pages and approximately 211 MB. Proposals, reviews/replies and a chapter already contained in a downloaded book do not count toward the 100-work floor. Five unsuccessful acquisitions are documented separately.
- **64 PDFs are included in this public repository** under their recorded redistribution terms. The other 63 are retained in the ignored local library. The manifest and fetcher preserve their original source locations; continued remote availability is not guaranteed.
- **132 annotated references**: 34 focused excerpt readings, 82 excerpt screenings, 10 visual excerpt readings, one decoded-abstract screening, two web-only excerpt readings and three access-gap notes. The reading notes identify the examined pages.
- **204 Lean theorem declarations**: 22 M0 results, five M1 evidence results, 17 M2 contextual-rule results, 35 M3 alignment/correspondence results, 48 M4 reconstruction/ambiguity results, six M5 case-study results, four M6 path/scope results, 20 evidence-analysis/paradigm results, 28 M7 compiler/inverse-graph/protolexicon results and 19 [contextual-pruning results](16-contextual-pruning.md). The audit permits Lean's standard logical axioms and rejects project axioms, proof placeholders and `native_decide`.

The [full local acquisition audit](../reports/library-audit.json) records actual hash and page-count checks. Public CI validates the public PDFs and the acquisition ledger; it cannot verify copies absent from a public checkout. See [verification records](../reports/README.md).

The acquisition and literature cutoff remains **5 October 2026 UTC**. Updating
this guide does not extend that literature search or imply a new specialist review.

The earlier Kuki-Chin correspondence baseline produced 15 of 53 supported test
reflexes exactly; another 24 test reflexes were unsupported. These figures and
the Indo-European figures above evaluate earlier forward models, not the
accuracy of the subsequent generative reconstruction engine. See the
[historical example assessment](../reports/m7-examples/README.md) for denominators
and the [production requirements](18-production-readiness.md) for the next
scientific evaluations.

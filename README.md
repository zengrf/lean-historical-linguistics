# Comparative reconstruction in Lean

[![Checks](https://github.com/zengrf/lean-historical-linguistics/actions/workflows/ci.yml/badge.svg)](https://github.com/zengrf/lean-historical-linguistics/actions/workflows/ci.yml)
[![Application checks](https://github.com/zengrf/lean-historical-linguistics/actions/workflows/exploration.yml/badge.svg)](https://github.com/zengrf/lean-historical-linguistics/actions/workflows/exploration.yml)

**Supply daughter-language forms, select sound-change hypotheses, and find every
reconstruction permitted by your stated constraints.** This repository contains
a browser application for comparative research, a Lean formalization of its
phonological models, and source material for Indo-European and Sino-Tibetan studies.

For example, if a daughter language has **pa** and you posit the sound change
**b → p**, both **\*pa** and **\*ba** are possible ancestors. If another daughter
preserves **b** and has **ba**, only **\*ba** fits both observations. The worked
examples below express exactly this reasoning in Lean.

The application is a **local research release candidate**. You supply the
cognate judgments, segmentation, and alternative sound-change histories. Lean
checks consequences of those assumptions. It does not establish that the forms
are cognate or that the proposed histories actually occurred.

## Start here

- [Open the application](#open-the-application): installation and a first analysis.
- [Read the worked Lean examples](#from-linguistic-analysis-to-lean): no prior knowledge of this codebase required.
- [Try historical material](#examples-from-historical-material): Kuki-Chin and Indo-European, with assumptions stated.
- [Understand the guarantees](#what-is-verified): what a complete result means.
- [Find sources and further documentation](#sources-and-further-reading).

## Open the application

You need Git and Python 3.12 on macOS or Linux. Run these commands in a terminal:

```bash
git clone https://github.com/zengrf/lean-historical-linguistics.git
cd lean-historical-linguistics
./workbench setup
./workbench
```

Setup installs the project dependencies and builds the Lean programs. The last
command starts the application and opens your browser. If Python 3.12 is
installed as `python3.12`, select it with
`WORKBENCH_PYTHON=python3.12 ./workbench setup`.

Already have a checkout? Save your work and stop the application, then run:

```bash
git pull --ff-only
./workbench setup
./workbench doctor
./workbench
```

`doctor` checks that the executable matches the installed sources. Projects
and saved analyses live outside the Git repository. Before upgrading a workspace
containing research data, make a backup using **History & backups**; the
[operating guide](docs/17-research-workspace.md#durability-and-operation)
explains backup and restore.

The application runs on your own computer; this repository does not provide a
hosted service. On a remote machine, `./workbench serve --port 8765` prints a
private launch link. Forward that port over your existing secure shell connection
to use your local browser. The server accepts local connections only.
See the [installation and operating guide](docs/17-research-workspace.md) for
platform details and troubleshooting.

### Your first reconstruction

1. Create a project from the synthetic merger example.
2. In **Wordlist**, inspect the proposed cognate sets. Each row is one set;
   each daughter-language column contains a reflex. Spaces separate segments:
   enter `p a`, not `pa`.
3. In **Sound changes**, inspect the ordered rules for each daughter language.
   In this example, both daughters merge **b with p** and **d with t**.
4. In **Reconstructions**, select the merger hypothesis, the two cognate sets,
   and both daughters. Allow the segments `p b t d a` and set both minimum
   and maximum word length to two.
5. Enumerate the reconstructions. Open a candidate to inspect its derivation
   in each daughter language.

| Cognate set | Daughter A | Daughter B | Allowed protoforms under the merger hypothesis |
| --- | --- | --- | --- |
| First set | `p a` | `p a` | \*pa, \*ba |
| Second set | `t a` | `t a` | \*ta, \*da |

There are **four reconstructed wordlists**: `(pa, ta)`, `(pa, da)`, `(ba, ta)`,
and `(ba, da)`. Each pair uses the same sound-change hypothesis for both sets.
Selecting an additional hypothesis with no sound changes adds another analysis
of `(pa, ta)`: **five analyses, but four distinct wordlists**.

![Comparative wordlist in the research application](reports/workspace/wordlist.png)

This is a capture of the running application with synthetic data. The appearance
uses the original [Kiwari package](https://github.com/zengrf/kiwari-slides) from
the personal website. See also the [reconstruction results](reports/workspace/reconstructions.png)
and [source-reading editor](reports/workspace/reading.png).

### Terms and notation

| Term or symbol | Meaning here |
| --- | --- |
| Cognate set | Forms assigned a common inherited source under a specified analysis. |
| Reflex | A descendant form or sound under that analysis. |
| Protoform | A proposed ancestral form; the asterisk in \*ba marks reconstruction. |
| Sound correspondence | A relation among sounds in compared forms. Recurrent correspondences provide evidence for reconstruction. |
| Sound change | A proposed historical development, with its direction, environment, and language stage. |
| `b > p` or b → p | A change from b to p. The editor uses `>`; the prose uses →. |
| `p > b / V _ V` | p becomes b between vowels. The underscore marks the target position; define the vowel class `V` explicitly. |
| Blank observation | No phonological observation for that daughter form. |
| `?` | Exactly one unknown segment. It is not an arbitrary missing word. |
| `∅` | An observed empty form, or deletion on the right side of a sound-change rule. |
| Hypothesis | One selected set of ordered sound changes for all compared daughter languages. |
| Complete enumeration | Every solution within the selected hypotheses, inventory, word-length bounds, and other supported constraints. |

See [terminology and notation](docs/terminology.md) for source references and
conventions that differ between authors.

## From linguistic analysis to Lean

The examples progress from a single sound change to a whole reconstructed
wordlist. They use the repository's actual definitions. They are synthetic
unless a historical source is explicitly named.

**Read the Lean blocks in order.** Later blocks reuse earlier definitions. You
can concatenate all the blocks into one Lean file, or check them directly from
this document after setup:

```bash
.venv/bin/python scripts/check_readme.py
```

The checker builds the required library and checks every Lean block together.
The automated checks repeat this on both supported Lean versions.

A small amount of Lean notation is enough to follow the examples:

| Lean notation | How to read it |
| --- | --- |
| `def name : Type := value` | Define a named value of the stated type. |
| `List String` | A list of strings; here each string names one segment. |
| `example : statement := by decide` | Ask Lean to prove this concrete, decidable statement by computation. A wrong expected result fails the check. |
| `some value` / `none` | A supplied value / no supplied value. The meaning depends on the field. |
| `{ previous with field := value }` | Copy a structure, changing the named field. |
| `∈`, `∀`, `∧`, `↔` | Belongs to; for every; and; if and only if. |

### 1. Apply a sound change: \*ba → pa

Represent words as lists of segments, not strings of characters. A segment
such as `tʰ` can contain more than one written character. The asterisk belongs
to linguistic notation; it is not stored as a segment.

This rule changes every **b** to **p**, without conditioning. Empty `left` and
`right` lists mean no context restriction; the two `false` values mean no
word-edge restriction. The rule scans from left to right, using the original
input to determine where the rule applies.

```lean
import Historical.Protolexicon

open Historical
open Historical.Rules
open Historical.Certificates

-- Keep each segment explicit: ["tʰ", "a"] has two segments.
def segments (symbols : List String) : Word :=
  symbols.map Atom.segment

def devoice : Rule := {
  target := ["b"]
  replacement := some "p"
  left := []
  right := []
  left_edge := false
  right_edge := false
  direction := .leftToRight
  mode := .simultaneous
}

example : applyRule devoice (segments ["b", "a"]) =
    segments ["p", "a"] := by decide

example : applyRule devoice (segments ["p", "a"]) =
    segments ["p", "a"] := by decide
```

Both \*ba and \*pa give pa. This is why reversing a sound change need not recover
a unique ancestor. The definition of `Rule` and its interpretation are in
[Rules.lean](lean/Historical/Rules.lean).

### 2. Order sound changes: \*ba → pa → fa

With **b → p** followed by **p → f**, \*ba gives fa. Reverse the chronology and
\*ba gives pa: the change p → f has already applied before p is created.
`run` applies each rule to the output of the preceding rule.

```lean
-- This helper labels the stages of each sound change.
def soundLaw (name : String) (rule : Rule) : Law := {
  id := name
  input_stage := "before " ++ name
  output_stage := "after " ++ name
  rule := rule
}

def spirantize : Rule := { devoice with
  target := ["p"]
  replacement := some "f"
}

def devoicingLaw : Law := soundLaw "devoicing" devoice

def spirantizationLaw : Law := soundLaw "spirantization" spirantize

example : run [devoicingLaw, spirantizationLaw] (segments ["b", "a"]) =
    segments ["f", "a"] := by decide

example : run [spirantizationLaw, devoicingLaw] (segments ["b", "a"]) =
    segments ["p", "a"] := by decide
```

The stage labels in this teaching example are illustrative. A historical
analysis should identify its actual language stages and sources. See
[Certificates.lean](lean/Historical/Certificates.lean) for ordered derivations
and the checking of their intermediate forms.

### 3. Condition a sound change: \*apa → aba, but \*pa → pa

For **p → b between vowels**, give one vowel test on each side. The word \*pa
does not satisfy the left context, so its p remains unchanged.

```lean
def vowels : List String := ["a", "e", "i", "o", "u"]

def intervocalicVoicing : Rule := { devoice with
  target := ["p"]
  replacement := some "b"
  left := [.segments vowels]
  right := [.segments vowels]
}

example : applyRule intervocalicVoicing (segments ["a", "p", "a"]) =
    segments ["a", "b", "a"] := by decide

example : applyRule intervocalicVoicing (segments ["p", "a"]) =
    segments ["p", "a"] := by decide
```

These are explicit segment classes. The example does not assume a general
system of phonological features.

### 4. Reconstruct from a reflex: pa → {\*pa, \*ba}

Now work in the inverse direction. Allow the proto-segments **p, b, t, d, a**,
require exactly two segments, and supply daughter A's observation **pa**.

`Compile.compile` converts the unconditional sound changes into a table of
segment outcomes. `observed` constructs an exact observation. In `firstSet`,
`minimum` and `remaining` are the lower and upper length bounds at the start of
search; `shapes := none` adds no word-shape restriction.

```lean
def inventory : List Atom := segments ["p", "b", "t", "d", "a"]

def observed (symbols : List String) : Inverse.Mask :=
  some (symbols.map Cell.segment)

def daughterA : Compile.Table :=
  Compile.compile [devoicingLaw] inventory

def firstSet : Inverse.State := {
  minimum := 2
  remaining := 2
  masks := [observed ["p", "a"]]
  shapes := none
}

example : Inverse.enumerate inventory [daughterA] firstSet =
    [segments ["p", "a"], segments ["b", "a"]] := by decide
```

The equality checks the **entire result list**: \*pa and \*ba are returned, and
no other word in this finite search space is returned. The list order follows
the supplied inventory; it is not a ranking of historical plausibility.

The table compilation is valid for the supported unconditional rules. Do not
use it for the conditioned rule in example 3. The application checks which
interpretation a rule requires and uses a separate, checked search for
contextual histories. See [compilation](lean/Historical/Compile.lean) and
[contextual search](docs/16-contextual-pruning.md).

### 5. Add a daughter language: only \*ba remains

Suppose daughter B has **ba** and preserves the proto-segments unchanged.
The same protoform must now produce **pa in A** and **ba in B**. Only \*ba does.
An empty list of sound changes expresses preservation in this example.

```lean
def daughterB : Compile.Table := Compile.compile [] inventory

def withSecondDaughter : Inverse.State := { firstSet with
  masks := [observed ["p", "a"], observed ["b", "a"]]
}

example : Inverse.enumerate inventory [daughterA, daughterB] withSecondDaughter =
    [segments ["b", "a"]] := by decide
```

Removing B's observation restores the ambiguity in example 4. More observations
can distinguish hypotheses only when their predictions differ.

### 6. Distinguish missing evidence from an observed absence

A missing word, an empty reflex, and an unreadable segment make different
claims. These examples show their exact interpretation:

```lean
example : Reconstruction.formMatches none (segments ["p", "a"]) = true := by decide

example : Reconstruction.formMatches (some []) (segments ["p", "a"]) = false := by decide

example : Reconstruction.formMatches (some []) [] = true := by decide

example : Reconstruction.formMatches
    (some [.unknown "unreadable", .segment "a"])
    (segments ["b", "a"]) = true := by decide
```

Here `none` means no observation, `some []` requires an empty output, and the
unknown cell matches one segment. The label `"unreadable"` records why that
position is unknown; it does not constrain the segment to a particular sound.

### 7. Reconstruct a whole wordlist under one shared hypothesis

Use the observations **pa** and **ta** for two cognate sets. Under **b → p**
and **d → t**, each set has two possible ancestors, giving four wordlists.
The code below uses one daughter; adding a second daughter with identical
observations and rules leaves the results unchanged, as in the application
example above.

```lean
def dentalDevoicing : Rule := { devoice with
  target := ["d"]
  replacement := some "t"
}

def mergerHistory : List Law :=
  [devoicingLaw, soundLaw "dental devoicing" dentalDevoicing]

def mergerTable : Compile.Table := Compile.compile mergerHistory inventory

def secondSet : Inverse.State := { firstSet with
  masks := [observed ["t", "a"]]
}

def mergerFamily : Protolexicon.Family := {
  analysis_id := "both mergers"
  choices := [firstSet, secondSet].map (Inverse.enumerate inventory [mergerTable])
}

def preservationFamily : Protolexicon.Family := {
  analysis_id := "no sound changes"
  choices := [firstSet, secondSet].map (Inverse.enumerate inventory [daughterB])
}

example : Protolexicon.product mergerFamily.choices = [
    [segments ["p", "a"], segments ["t", "a"]],
    [segments ["p", "a"], segments ["d", "a"]],
    [segments ["b", "a"], segments ["t", "a"]],
    [segments ["b", "a"], segments ["d", "a"]]]
    := by decide

example : (Protolexicon.solutions [mergerFamily, preservationFamily]).length = 5 := by decide
```

`choices` is the list of candidate sets for the successive cognate sets.
`product` forms their complete combinations. `solutions` retains the hypothesis
alongside each reconstructed wordlist. Consequently, `(pa, ta)` occurs once
under each of the two hypotheses.

The theorem [`one_model_for_all_words`](lean/Historical/Protolexicon.lean)
ensures that a returned wordlist belongs to one shared hypothesis. It does not
permit choosing a different sound-change history independently for each word.
Within a fixed hypothesis, this construction combines the rows independently;
it does not by itself impose relations between roots in a morphological paradigm.

### 8. State the completeness claim precisely

The previous examples prove particular results. The general inverse-search
theorem states that a candidate is returned **if and only if** its segments
belong to the declared inventory and it meets the length, observation, and
word-shape constraints.

This is an application of that theorem to example 4, for any candidate word:

```lean
example (candidate : Word) :
    candidate ∈ Inverse.enumerate inventory [daughterA] firstSet ↔
      (∀ segment ∈ candidate, segment ∈ inventory) ∧
      Inverse.allows [daughterA] firstSet candidate = true := by
  exact Inverse.inverse_correct inventory [daughterA] firstSet candidate
```

`Inverse.allows` checks those bounds and constraints. The forward implication
is **soundness**: a returned candidate satisfies them. The reverse implication
is **relative completeness**: every candidate satisfying them is returned.
Neither implication says that the chosen sound changes are historically true.

## Examples from historical material

### Kuki-Chin “arm”: a segmental ambiguity

VanBik's Mizo and Thado Kuki forms are both **báan**. The following example
compares only the segments **b a a n**; it leaves tone out. Stipulate **ɓ → b**
in both daughters and permit both b and ɓ in the proto-inventory. Both \*baan
and \*ɓaan then satisfy the observations.

This is a demonstration of the stipulated merger, not a determination of the
historical onset or the Proto-Kuki-Chin tone system.

```lean
def implosiveMerger : Rule := { devoice with
  target := ["ɓ"]
  replacement := some "b"
}

def armInventory : List Atom := segments ["b", "ɓ", "a", "n"]

def armTable : Compile.Table :=
  Compile.compile [soundLaw "implosive merger" implosiveMerger] armInventory

def armEvidence : Inverse.State := {
  minimum := 4
  remaining := 4
  masks := [observed ["b", "a", "a", "n"], observed ["b", "a", "a", "n"]]
  shapes := none
}

example : Inverse.enumerate armInventory [armTable, armTable] armEvidence =
    [segments ["b", "a", "a", "n"], segments ["ɓ", "a", "a", "n"]] := by decide
```

The source and reconstruction level remain explicit in the
[Kuki-Chin material](data/kuki-chin/README.md). The application input is
[kuki.json](data/lexicon/kuki.json). Proto-Kuki-Chin is a branch reconstruction;
it is not interchangeable with Proto-Sino-Tibetan.

### Indo-European “leg”: a result conditional on a fitted model

| Daughter language | Supplied segments |
| --- | --- |
| Old Irish | `k o s` |
| Middle Welsh | `k o ɨ s` |
| Neapolitan | `k ɔ ʃː ə` |

The retained example returns **\*koḱs** under the repository's fitted
correspondence model, an inventory of 23 proto-segments, and maximum word length
six. The [input](data/lexicon/pie.json) records the selected model; the
[retained derivations](reports/m7-examples/examples.json) record its predictions.
For a current run, select the Indo-European example when creating a project.

This result is not an independent confirmation of the etymology. The model was
fitted to comparative data and has incomplete treatment of morphology and
chronology. Its earlier evaluation exactly predicted only **1 of 79 supported
test reflexes**, with **54 further test reflexes unsupported**. Those are
forward-model results, not a measured accuracy rate for the inverse-search engine.
See the [case-study report](docs/11-m5-delivery.md) and
[pending specialist review](reviews/pie-signoff.md).

## What is verified?

A reconstruction result is meaningful together with its assumptions:

- The selected daughter observations and proposed cognate membership.
- The inventory of permitted proto-segments and the word-length bounds.
- The selected sound-change histories and their order.
- Any supported word-shape or other explicitly selected constraints.

For large searches, the application stores a compact graph representing the
solutions rather than printing every wordlist. A native Lean program checks
that graph against the specified search semantics. Each displayed protoform
also receives a forward derivation check. The mathematical basis is in
[Inverse.lean](lean/Historical/Inverse.lean),
[SearchGraph.lean](lean/Historical/SearchGraph.lean), and
[Protolexicon.lean](lean/Historical/Protolexicon.lean).

**Zero solutions** after a complete search means the selected assumptions are
incompatible. **An incomplete search** means the resource limit was reached;
it does not mean that no reconstruction exists.

The current generative search supports single-segment replacement and deletion,
including supported conditioning environments. It does not yet support insertion,
metathesis, a general phonological feature system, or integrated productive
morphological paradigms. Its protoforms contain segments only. Separate analyses
of morphology and tone do not remove these restrictions.

The proofs cover specified mathematical relations. Parsing, storage, the browser,
counts, and pagination also have automated tests, but the entire application is
not formally proved. Specialist assessments of the historical analyses and
researcher usability studies are still outstanding. See the
[production requirements](docs/18-production-readiness.md).

## Sources and further reading

The source catalogue contains **48,694 form records**, including retained
Indo-European and Sino-Tibetan datasets and VanBik's numbered entries.
Having a source record does not mean that a sound-change model has been supplied
for it. Source coverage is substantially broader than executable historical
model coverage.

The research library records **132 annotated references** and **122 qualifying
distinct retained works**. Of 127 retained publication files, 64 are included in
the public repository under their recorded redistribution terms. The remaining
files are local acquisitions. The literature cutoff remains **5 October 2026**;
this documentation update does not represent a new literature search.

| To learn about… | Read… |
| --- | --- |
| Comparative-method terminology and source conventions | [Terminology and notation](docs/terminology.md) |
| Comparative method, computational reconstruction, and formal foundations | [Literature review](docs/01-literature-review.md) and [annotated bibliography](bibliography/README.md) |
| Reading scope, acquisition records, and access gaps | [Research method](docs/06-research-method.md) and [library guide](library/README.md) |
| Editing readings, witnesses, sound changes, and saved projects | [Application guide](docs/17-research-workspace.md) |
| Contradictory observations, distinguishing predictions, rule chronology, morphology, and tone | [Additional comparative analyses](docs/14-research-workbench.md) |
| Source catalogue and hypothesis exploration | [Comparative materials](docs/13-materials-and-exploration.md) |
| Definitions and theorem organization | [Formal architecture](docs/02-formal-architecture.md) |
| Whole-wordlist search and its proof assumptions | [Reconstruction engine](docs/15-m7-delivery.md) and [contextual search](docs/16-contextual-pruning.md) |
| Detailed delivery status, proof counts, and evaluations | [Implementation and research evidence](docs/repository-status.md) |
| Running the automated checks | [Verification guide](docs/19-verification.md) |
| Remaining research and production work | [Production requirements](docs/18-production-readiness.md) |

## Repository layout

| Directory | Contents |
| --- | --- |
| `lean/` | Formal definitions, proofs, and executable checkers. |
| `data/` | Comparative source records, reconstruction inputs, and test examples. |
| `web/` | Browser application and its appearance assets. |
| `scripts/` | Application server, importers, search orchestration, and verification. |
| `docs/` | Research explanations, operating instructions, and delivery records. |
| `bibliography/` | Source metadata, reading notes, and bibliographic records. |
| `library/open/` | Publications permitted in the public repository. |
| `reports/` | Retained verification results, evaluations, and screenshots. |
| `reviews/` | Source-review records and outstanding specialist-review forms. |
| `schema/` | Versioned formats for comparative evidence. |
| `tests/` | Automated checks of the application and supporting programs. |

Original code and documentation use the [MIT license](LICENSE). Publications
and datasets retain their own terms; see the [publication notices](library/THIRD_PARTY_NOTICES.md)
and [dataset attribution](data/THIRD_PARTY_NOTICES.md).

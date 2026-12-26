# PRIMAL result and verification

**Decision.** The ordering proof can share a correction. The [direct insertion construction](difference.md) gives a single signed integer certificate for every $`n\ge3`$ with degree $n$, distinct unit terms and total absolute coefficient size $`2^{(L^2+L)/2+O(1)}`$ for $`L=\log_2 n`$. This is also a real upper bound. It addresses the upper-bound direction of [Potechin and Zhang, ICALP 2024, section 4, question 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13) on the same bit representation, axioms and cost measure. No extension variables or dynamic inference are needed.

At the minimum possible degree $n$, [normalization and uniform averaging](limits.md) show that allowing signed terms matters exponentially. The exact **nonnegative primal** optimum at that degree is $`2^n-n`$, even with refinements. This is a different restriction from nonnegative tournament weights in the dual. With signs the cost at sixteen is at most $`5{,}160`$ versus $`65{,}520`$. At six the new proof costs $56$ and the [reported real optimum](https://arxiv.org/pdf/2205.03577v1#page=15) is $52$. The six-label obstruction in the limits note explains why substituting better local child proofs into that balanced block format cannot close the gap.

## What was verified

| Evidence | Scope |
|---|---|
| [First proof](proof.md) and [enumerator](verify.py) at `bd69bae5f5b897701484e3b7e60b639450b4a55f` | Shared correction using a prescribed pivot. [Independent verdict](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` confirmed this construction, including exact support, the strict comparison from six on and the leading exponent. |
| [Limits](limits.md) and [projection test](projection.py) at `b032da4373ebd584d814385bc14b73558dd6b86c` | Hand arguments for the minimum degree, comparison with nonnegative proofs and limits on local sharing. Repeated projection test through sixteen on the first construction. |
| [Improvement](difference.md) and [test](difference.py) at `64201003c662c7d8c5763c77323ca869dd77e937` | Direct recursion on the change under insertion. All tournaments through seven for both this expansion and a telescoping control. Exact column tests through eighteen. The hand proofs of the new signed counts and sharp growth have no independent verdict here. |
| [Sharing.lean](Sharing.lean) at `84cbf1b1166e155f70666ae25e0a5156eb9ad90a` and [Difference.lean](Difference.lean) at `00eddfe082d72020767062bb1bb062bd3605d78d` | General evaluation identities, recursive existence, signed occurrence costs and degree ceilings. The second module also gives a numerical quasipolynomial bound. |

The [additional replay](moments.py) applies the published [second-moment routine](../ge-check-two/residual.py) at `56464b631f16faf61c752bee85b0ce4d15356ea7` to the **new** construction. It checks both the final identity and the insertion difference against the two arrays of bare stars. The exact squared residual under independent fair comparisons is zero at every size from three through eighteen in both tests. Every tournament has positive probability, so these finite tests cover all assignments without enumerating them. This replay is by the author of the improved proof.

The Lean type `Expansion U m d f` records a static expansion denoting the function $f$ of the comparison matrix. The only nonempty leaves are a star on all of $U$ or a directed triangle. An edge or local star multiplier adds its literal charge. Addition and subtraction add the two occurrence counts. A finite sum pays the common count times the cardinality. Distributing these operations gives $m$ signed unit occurrences before merging, each with at most $d$ literals. Repeated literals or inconsistent terms, if any, could only reduce the Boolean cost. Matrix entries are integers with unit diagonal and complementary off-diagonal entries, so every tournament is included. No claim that the Python enumerators themselves are formalized is needed.

`Sharing.ordering` proves the first recurrence with the split used also at four and five, where it incurs the same charges as the Appendix C bases. `Sharing.deltaSplit` checks (7), `Sharing.payDelta` its recursive cost and `Sharing.improved` the final identity of the improved recurrence. In particular `Sharing.dyadic` and `Sharing.twiceTriangular` give a degree ceiling $n$ and the explicit occurrence bound

```math
n+2^{k(k+1)/2+6}\qquad\text{whenever }2\le n\le 2^k+2,\quad k\in\mathbb N.
```

The comparison at nonpowers of two with the sharper exponent in the hand proof uses more than this dyadic bound. The checked upper bound alone suffices for quasipolynomial growth. The Lean checks do not prove optimality, injectivity after merging, asymptotic equivalence or priority.

## Reproduction

Use Python 3.12 or later, Lean 4.19.0 and the sibling math checkout with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the repository root run

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal
python3 -B "$d/verify.py"
python3 -B "$d/difference.py"
python3 -B "$d/projection.py"
python3 -B "$d/moments.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
ticket="$PWD/$d"
test "$(git -C ../math/.lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
python3 - "$ticket" <<'PY'
from tempfile import TemporaryDirectory
import os, subprocess, sys
with TemporaryDirectory() as build:
    os.environ["LEAN_PATH"] = build + ":" + os.environ["LEAN_PATH"]
    opts = [os.path.expanduser("~/.elan/bin/lean"), "--trust=0",
            "-DwarningAsError=true", "--root=" + sys.argv[1]]
    subprocess.run(opts + ["-o", build + "/Sharing.olean",
                           sys.argv[1] + "/Sharing.lean"], check=True)
    subprocess.run(opts + [sys.argv[1] + "/Difference.lean"], check=True)
PY
```

The eight `#print axioms` reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The Python tests are finite checks without LP search. The largest complete enumeration in these scripts uses $`2^{21}`$ tournaments.

## Comparison and remaining decision

The starting record was `programs/guaranteed-existence/STATE.md` at `bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1`. The [ICALP version](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) of 2 July 2024 supplies Definitions 5–9 and 30, Theorems 4 and 32 and Appendix C. The [preprint v1](https://arxiv.org/abs/2205.03577v1) of 7 May 2022 gives the two-copy proof in section 4 and the small LP results in section 4.2. [Zhang's June 2022 thesis](https://knowledge.uchicago.edu/records/k1sd6-3ej49) distinguishes the unrestricted and winnerless experiments in sections 5.1 and 5.2. The new upper bounds use no LP assumption. The optional sharpening for the two-plus-four split in the limits note uses the published five-label optimum.

Local program, history, academic and semantic searches covered ordering principle and total coefficient size. Citation checks used both the preprint and ICALP DOI, the S2AG CS snapshot of 10 November 2026, Crossref-to-arXiv data from July 2026, arXiv metadata through 23 December and the 25 December citation ledger under `metrics/2026-12-25-circuits/`. S2AG did not resolve the proceedings identifier. The ledger has two citing records for that seed. [The semantic proof paper](https://arxiv.org/pdf/2604.28172#page=5) discusses lower-bound methods. The other record was not assessed beyond metadata. Targeted web checks included graph tautologies, least number principle, unary Nullstellensatz and the ordering principle. The [linear resolution construction, Theorem 14](https://www.ifi.lmu.de/institut/personen/jjohannsen/jj_papers/linres.pdf#page=8) and the preprint's section 5.2 on squares use other proof systems. No cheaper general bound in the same model was identified in these checks. Priority remains unresolved.

The direct-difference recurrence merits an independent check, especially the two guards that coincide on a two-vertex block. For a further reduction, test columns with many external vertices beaten by a single triangle vertex, which survive several winner substitutions at once in (5). Require a pointwise correction on mixed triples and count any compensating terms. A polynomial upper bound, an unrestricted superpolynomial lower bound and the general binary-to-unary simulation question remain open here.

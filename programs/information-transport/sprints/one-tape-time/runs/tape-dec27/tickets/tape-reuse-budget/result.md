# Guessing almost all orientations under one late verdict

**REUSE · candidate.** Yes. Fix $`0\lt\epsilon\lt1`$. For the $`k`$ [hour-four grids](../../reports/2026-12-27-094544-grid.md) of size $`p=k^2`$ each, at most $`B\le(1-\epsilon)k`$ adaptive binary choices per path give

```math
\Pr_{u,b}\big[\text{some accepting path uses at most }a_\epsilon kp^2
\text{ work moves}\big]\le 2^{-\epsilon k/2}+2^{-\Omega_M(p)}
```

eventually, for some $`a_\epsilon\gt0`$ depending on the fixed machine and $`\epsilon`$. The $`kp`$ seed bits are independent uniform, all five ports copy the prescribed seed bits and the independent $`k`$ uniform selectors follow **all** the data. Every sampled word is positive. Count movement from the delimiter through halt, including input stalls and all endmarker work. One prepared start depending only on the header is free. The one local work head, one pausable forward input and one delayed answer suffice. The bound prices a single accepting path for the entire conjunction.

## Three findings

1. [Predicting the selectors](prediction.md) · `29149a4b945ab7e52f966b12ce6f75df042bd7f0`. Except on $`2^{-\Omega_M(p)}`$ of seeds, a history just before the first selector predicts one vector. Every accepting continuation costing $`T`$ moves in total disagrees with it on at most $`A_M kF(T/(kp^2))`$ coordinates, where $`F(x)=x\log_2(1+1/x)`$ and $`F(0)=0`$. A padded binary string determines at most one such history on fixed data. Hamming ball volume yields the stated bound.
2. [Guesses from blank](layout.md) · `246b67851ecfad4019ede5a162c1198b5893edb8`. Guessing $`k`$ bits, one before each block and checked against the late list, takes $`O(p^2)`$ total time on every branch at the prescribed length. With a computable budget as specified there, guess just the first $`B`$ bits and correct $`r`$ wrong defaults in $`O((1+r)p^2)`$ time. Thus $`B=k-o(k)`$ suffices for $`o(kp^2)`$ cost everywhere. For fixed fractional shortage the fast fraction $`2^{B-k}`$ with no corrections matches the leading exponent of the $`2^{B-k+o(k)}`$ upper bound at subscale costs large enough for this construction.
3. [Two-selector test and raw circuit tables](transfer.md) · `dfc7d5d8dd27b4132ceb4067075c0a28450e1683`. For enlarged acceptance sets it suffices to bound the intersection for distant selectors after retaining every seed array and all ports on differing blocks. A small intersection over **all** selectors can coexist with fast acceptance at all but two. In the packed circuit catalogue the same order of movement already follows for one selector from a common start with arbitrary sound local branching. That calculation loses the distinction between budgets and its gain is polynomial in the threshold.

## Where the direct sum enters

In one completed record, a checked port separated from its seed copy forces that coordinate constant among all realizing seeds. Otherwise take the two labels from donors differing there. Exact soundness of the conjunction fails. This uses the selected equalities even when unchecked ports are free. Grid expansion forces the two possible selected split counts plus local crossings to be large in each block. A tile handling most zeroth ports pays for a snapshot at that block's cut. Repeated splits of the same tile are charged repeatedly to different forced coordinates. Sum the costs over blocks and offsets before decoding the cheaper orientations. Global cursor counts charge every movement just once.

Choice times may depend on the computation. All binary alternatives, including any optional timing decisions, count. The proof records cumulative choices to keep a mixed path within budget. A bound on accepting paths per **complete** word is insufficient. The full-guess construction is unambiguous. Conversely a cap on possible histories through the data suffices even with arbitrary later sound local choices.

**Receiving prediction for SYNTH.** At the initial 10:03:45 UTC checkpoint, before consulting any new layout result, I predicted that separate short routes need not supply a short common route. Prior exposure included the one-bit parity and shared-positive tests and the assignment's proposed argument. Here each orientation individually admits $`O(kp)`$ steps per block. These individual routes are subquadratic in $`p`$. The stronger question with individually linear routes is outside this finding. No independent SYNTH result is presumed.

## Verification and comparison

From this directory run

```sh
python3 -B formal.py
python3 -B audit.py
python3 -B layout.py
python3 -B transfer.py
```

[Predict.lean](Predict.lean) proves the finite prediction inequality and Hamming count from the per-block bills using Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. [formal.py](formal.py) checks package revisions against the sibling math checkout. Axioms are `propext`, `Classical.choice` and `Quot.sound`. Replay, the probability bound, expansion input, tape implementations and circuits remain hand arguments. Independent review is open.

[The branch audit](audit.py) tests 711 complete binary tree shapes through height four and 172,032 label and difference cases at grid side two. It includes the external-cap failure of ignoring choice counts. Spend a choice on the first visit if its bit is one, and on the second if its bit is zero, with a fixed separator visible at the crossing. Both equal-bit donors can use the same single zero choice. Their mixture with bits one then zero needs two. The [layout tests](layout.py) include altered ports and incorrect guesses. The [table tests](transfer.py) include 4,793,472 symbolic addresses. I also reran [the supervisor's script](../../reports/grid-cuts.py) at `7d7078d5a8d367c260c9db44b08891918620f642`, recovering intersection size 16 at side two and 5,308,470 projection tests.

* The pinned [single-grid argument](../../reports/2026-12-27-094544-grid.md) proposed the two orientations and the paired-record method. [CHECK order](../tape-check-order/derivation.md) supplies the variance estimate. [REUSE joint](../tape-reuse-joint/result.md) at `0ed8db1fbbe199669814131c4691a4437b903a4f` supplies the common-data and projection arguments. [CHECK bit](../tape-check-bit/review.md) at `3f4b146364bb1ba2002cdf1963844db6309bdb3d` covers its own deterministic parity parent only.
* [Maass, Transactions AMS 292 (1985), Theorem 4.1](https://igi-web.tugraz.at/PDF/25.pdf#page=18) separates deterministic and nondeterministic time with a guessed defect. [Böckenhauer and coauthors, string guessing, Lemma 1 and Theorem 1](https://citeseerx.ist.psu.edu/document?doi=e56ff36f96e6eeb467e0957920e6ec2ce657188a&repid=rep1&type=pdf#page=6) give the Hamming-volume argument for advice without feedback. The tape result derives the prediction and its errors from movement despite having no compulsory prediction output. Contemporary [multi-window replay](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L97-L173) and [adaptive splicing v1.0.2](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L57-L113) are antecedents for independent donor choices.
* Searches covered the shared semantic index, limited nondeterminism, work tapes, string guessing and grid expansion. S2AG CS v2 of 10 November 2026, arXiv release 316 with updates through 25 December and Crossref-to-arXiv of July 2026 have partial coverage. Citation checks included the Maass conference and journal identifiers, the expander survey and the [string guessing journal DOI](https://doi.org/10.1016/j.tcs.2014.06.006). Some local vectors were stale, the Maass journal identifier did not resolve locally and some reference lists were empty. Theorem numbering for string guessing follows the accessible manuscript. Full edition equivalence and priority remain open.

**Decision.** Keep the budget separation for structural comparisons. For a transfer first seek a family with a small projected intersection for far-apart selectors and a genuinely cheap verification strategy when the selector is known. The tested raw packing fails the second requirement. No threshold-uniform or complexity-class implication follows.

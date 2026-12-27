# Verification of the paired terminal step

The [candidate hand proof](proof.md) at `9d2a042ca014227960b6ca9a2b84ef120a6c7afb` removes the ambient length term for full Boolean Index rectangle DAGs. These checks concern its new terminal argument. The supervisor suggested balanced tables and projected row density. The supervisor and GADGET independently found the bound on rows that have no short witness after planting. The supervisor's separate proof uses uniform balanced blocks, shifting and a hypergeometric completion. This ticket uses fixed complementary pairs and independent orientations throughout the graph. The latter choice makes the existing decision-list estimate applicable without a change of column law.

## Why the order of choices matters

Take $N$ free letters and $M$ pairs per letter. Let $B$ contain exactly the orientation tables with at least one block of $M$ zeros. Its density is

```math
1-(1-2^{-M})^N.
```

This tends to one when $`N2^{-M}\to\infty`$. Each corresponding table of actual Index bits still has equally many zeros and ones in every block.

* On the **full row product**, every word can be realized on each of these tables. Pick any pair index per letter and choose the signs for the desired bits. Yet for any one fixed row of signs $b$, the word $`\mathbf 1\oplus b`$ is missing on that row. It would require an orientation one in every block. Thus even density one on the row side does not justify selecting a common row for all terminal words.
* On the **rows with all signs zero**, pair indices remain $M$-spread, but the fixed all-ones word is now missing throughout the rectangle. These rows have density $`2^{-N}`$. Dropping the row-density hypothesis from the terminal lemma fails even with the strongest possible pair-index spread.
* In the proof, a sink needs its label to be valid for every extension. A different witness pair per extension suffices. At an internal step the next remembered set must be chosen before its bits are queried. There the request is short, so the proof uses one row for the entire request via the short-demand argument.

These are counterexamples to stronger intermediate claims. Neither gives an upper bound for an arbitrary search graph. They also explain why the [earlier Lean theorem](../lift-localize/Project.lean) with a common full-range row cannot simply be instantiated on the new column law.

## Machine-checked statement

[Terminal.lean](Terminal.lean) proves `Posterior.fullImage` for arbitrary finite sets of coordinates and pair indices, including zero free coordinates. Write $A$ for any family of signed rows, $B$ for any family of orientation sets and $`M\ge16`$ for the number of pairs. Set

```math
k=9t+4d+10,\qquad E=2^{9t+3d+6}=1/\eta,\qquad R=r/4 .
```

Take the constant $K$ in the hand proof to be an integer, increasing it if needed, so $`R=96K(t+d)`$ is integral. Assume the two density bounds and the spread bound

```math
\begin{aligned}
(2M)^N &\le 2^{d+2}|A|,\qquad 2^{NM}\le E|B|,\\[0pt]
|\{x\in A:D'\subseteq\mathrm{selected}(x)\}|\,(2R)^{|D'|}&\le |A|\qquad\text{for every set of cells }D'.
\end{aligned}
```

Together with $`\mathrm{Small}(k,R,E)`$ as specified below, they imply

```math
\forall z\ \exists x\in A\ \exists W\in B,\quad
z_i=\mathbf 1_{(i,j_i)\in W}\oplus b_i\quad\text{for all }i .
```

Here $`x=((j_i,b_i))_i`$ and $`\mathrm{selected}(x)=\{(i,j_i)\}_i`$. The second line follows from signed address spread $r$ by summing over signs. Requiring two distinct cells in a single letter is impossible. Both density thresholds are non-strict. The preceding Lean theorem `Posterior.terminal` gives the quantitative conclusion $`4E|B|\le3\cdot 2^{NM}`$ for any family missing a fixed word under the row and spread assumptions.

The explicit premise `Small` is the uniform list form of [de Rezende and Vinyals, CCC 2025, Lemma 13, equation (7)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=7), **EXTERNAL-PUBLISHED**. It says that for a nonempty $R$-spread list of sets of size below $k$, a product sample of density $`1/3`$ misses all entries with probability at most $`1/(4E)`$. The reduction to distinct sets with private tags and the numerical check $`R\ge3K\log_2(4Ek)`$ are in the hand proof. The ambient graph induction, the internal short requests, and the substitution from the original address count into the costs also remain hand arguments. The new Lean result uses no assumption about invalidity certificates and no assumption of a common row for all words.

## Proof coverage

1. [Agreement.lean](Agreement.lean) indexes the polynomial expansion by subsets. The one-letter kernel equals one at agreement and $`-1/3`$ otherwise. Its Gram identity gives nonnegative energies. The cancellation for fewer than $k$ diagonal positions and the absolute coefficient bound yield `Posterior.four`.
2. [Mixtures.lean](Mixtures.lean) replaces the circle argument by integer weights. For total weight $`4s`$ and each weight at most $s$, choose four distinct positive letters including all letters of weight $s$. Decrease their weights by one and iterate. Scaling arbitrary integer weights by four first permits this decomposition in every coordinate. The resulting `Posterior.weighted` proves the probability bound on products with individual atom masses at most $`1/4`$.
3. [Plant.lean](Plant.lean) counts the possible first draws at a given observed union. With $U$ the cell universe, a first draw $W$ has weight $`3^{|U|-|W|}`$ out of $`4^{|U|}`$. The fiber over the planted union $Q$ has relative weights one for a negative sign and four for a positive sign on a cell of $Q$. The count is zero at any other positive sign.
4. [Fragments.lean](Fragments.lean) uses a slightly more restrictive test for the witness. It asks for fewer than $k$ **total** agreements, which in particular gives fewer than $k$ shared positive cells. The bad family is still pairwise $k$-agreeing. The failure bound pays once for restricting the ambient row law to $A$.
5. [Second.lean](Second.lean) passes spread to the short remainders and combines samples. On the first draw the failure budget is $`1/(2E)`$, and the second draw contributes at most $`1/(4E)`$. The weight of each union is $`6^{|U|}`$ out of $`12^{|U|}`$.
6. [Compress.lean](Compress.lean) proves that each bit shift preserves cardinality and cannot increase any projection size. Each old missing-pattern set injects into the new one. [Terminal.lean](Terminal.lean) implements this replacement simultaneously on all tuples, preserving the row count and spread. For a target $z$ the code shifts row signs by $z$, equivalent to translating the column orientations on each letter.

## Checks and replay

Run from the repository root with Elan on the path and a Lake workspace with the pinned Mathlib build.

```sh
d=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-certificates
python3 -B "$d/controls.py"
python3 -B "$d/replay.py" ../math
```

[replay.py](replay.py) passed with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, a fresh temporary output directory and warnings treated as errors. It excludes the workspace's project modules. `Posterior.fullImage` reports only `propext`, `Classical.choice` and `Quot.sound`. The hypothesis `Small` is an argument of the theorem.

[controls.py](controls.py) uses exact integer counts. Of the 65,536 orientation families on two letters with two pairs each, 65,368 changed under compression. No tested projection grew. All 254 one-block posterior cases through seven pairs and 166 mixture sizes for $`M\in\{16,17,31,32,65\}`$ passed. Over all nonempty subfamilies on two four-symbol coordinates, the maximum sizes at minimum agreement zero, one and two were 16, 4 and 1. The zero-block examples used $`(N,M)=(2,2),(3,2),(2,3),(4,2)`$, giving 7, 37, 15 and 175 tables. The script also checks a family of disjoint two-cell demands with the same observed union, where individual planted rows may use different witnesses. The small examples test identities and the quantifiers, separate from the asymptotic parameter condition.

## Comparison and priority

[The full version of de Rezende and Vinyals, Theorem 2.1 (5)](https://derezende.github.io/index_files/colourful-sunflowers.pdf#page=6) already tunes the width, as identified by SYNTH. [The prior GADGET estimate](../lift-localize/bound.md) requires $`m\ge C(\log_2(2n)+t+d)2^{d/t}`$ on arbitrary relations. [TRACE's short-request bound](../lift-sparse/spread.md) sidesteps the ambient length on clause search. Here the paired terminal proof uses the density of each projected group to obtain the width-only address threshold for arbitrary total Boolean relations. This proof does not yield a growing exponent from width alone for a fixed address count. No sparse-domain or triangle result is claimed.

The planting comparison is [Mossel, Niles-Weed, Sun and Zadik, October 2022 preprint v2, Section 2 and equation (3)](https://arxiv.org/pdf/2209.11347v2#page=2), published as [A Bayesian Proof of the Spread Lemma, 2025](https://doi.org/10.1002/rsa.70008). Their proof samples a second posterior member and bounds its overlap. Here the posterior is first calculated for the ambient row law. The event of interest is the absence of *any* eligible low-agreement witness, which permits a diameter bound. The elementary four-symbol estimate is weaker than [Ahlswede and Khachatrian's exact diametric theorem, 1998, page 433](https://www.math.uni-bielefeld.de/ahlswede/homepage/public/132.pdf#page=5). These are comparisons. The counting statements used here are proved directly.

The local program and semantic indexes were searched for dense spread families, entropy and hitting estimates. Web searches included posterior planting, Hamming anticodes, global hypercontractivity and small Index lifting for arbitrary relations. The local partial S2AG CS v2 snapshot is dated 2026-11-10, with arXiv metadata through 2026-12-25 and Crossref links from 2026-07. The planting preprint and journal identifiers gave three S2AG citations each and nine and eight references respectively. Four Crossref citing records appeared for the preprint. The [diametric theorem DOI](https://doi.org/10.1006/aama.1998.0588) was absent in the local slice. The CCC edition had eleven S2AG citations and 43 references, plus eighteen OpenAlex citing records in the December 27 snapshot. The paper versions linked above were used to check the relevant arguments. Coverage is incomplete and priority remains open.

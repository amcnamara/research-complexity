# Exponential lift cost with one space of separating normals

**Confirmed.** Both assertions in `cc-check-dimension` hold. This is an independent review of [the common encoding argument](../cc-adversary/reservoir.md) for `cc-adversary` under [transfer](../../../../../../OBLIGATIONS.md). The pin is `5a1c3017222ecbd6267711dcd65498134c97ef32`. All 17 file digests agree with the Git objects at that revision. The SHA-256 of `reservoir.md` is `d86de0486e8c5b89cc1a22fa835a09a08ce90ccebf882786e175d49c07270f3c`. The verdict concerns the dimension statement alone. Other claims in the directory and work after the pin receive no verdict here.

## Exact scope

Use the [registered promise](../../../../MODEL.md#the-registered-test) with

```math
\begin{aligned}
 r&=\lfloor n/12\rfloor,\quad k=3r,\quad d=\binom{k}{2},\quad H_0=d!\,2^{k(d-1)},\\[0pt]
 U&=2^{\lceil d(d+1)/4+d\log_2(8H_0)\rceil},\qquad
 w=d\lceil\log_2(4H_0U+2)\rceil,\qquad N=2dw.
\end{aligned}
```

Each edge is an unsigned $w$-bit field minus another. The set $X$ includes exactly all encodings of nonnegative combinations of $r$-clique edge vectors, including all encodings of zero. The set $Y$ includes exactly the negative-edge cases and the nonnegative nonzero arrays with a negative [homogeneous loss](table.md#normal-spaces-and-readings) on some set. Multiplying the normalized test by its positive mass gives this loss. Other corners are free. Write $`s(B)`$ for the least inequality count in a real polyhedral lift of $B$, with affine projection, free equations, no coefficient bound and possibly unbounded fibers.

There are absolute $`c,\eta\gt0`$ such that, for all sufficiently large $r$ and all integers $`a\ge1`$ with $`a^2(\log_2 k)^3\le cw`$, the following conclusions hold.

1. Let $`X\subseteq P\subseteq[0,1]^N`$ with $P$ a polytope. Given a single space of dimension at most $a$ containing a valid strictly separating normal for each forbidden word, $`s(P)+1\ge2^{\eta r}`$. The normal and intercept may vary with the word.
2. For an affine map $A$ of linear rank at most $a$ and a polyhedron $Q$ containing $`A(X)`$ and disjoint from $`A(Y)`$, both $`s(Q)+1`$ and $`s([0,1]^N\cap A^{-1}(Q))+1`$ are at least $`2^{\eta r}`$.

Each lower bound concerns one exact lift for all required columns. The argument charges no sampling, running time or bit complexity to a proposed separator. The probabilistic selections in the proof yield deterministic witnesses.

## Independent test and result

Before disclosure I recorded exposure from `cc-check` and `cc-check-scale`. I knew the grid, the earlier reductions to lifts, the optimized reflection and moment arguments, sprint material, and the general unique disjointness strategy. I had no known exposure to this dimension proof. The first adverse test was injective or ill-conditioned observations. A single positive linear form with consecutive powers of two distinguishes all words. Nevertheless the two required constant words map to its extrema, so a convex test on that scalar accepts every forbidden word as well. Euclidean proximity alone also gives no contradiction with strict separation at unrestricted precision.

The independent derivation uses the pinned proof's idea of varying equivalent encodings. It changes how the common encoding is obtained and how it forces the entries.

* [Selecting the background](selection.md) first bounds interaction between blocks by truncating each ratio at one. If every block can be isolated, deletion produces a strictly diagonally dominant system too large for the observation dimension. Random multiplicities of tight cliques make both low fields jointly uniform on each edge. Three families of disjoint switches and a fixed list of rays suffice for every functional. This works even when the exact decoder is present and some switch directions vanish.
* [Forcing the table](table.md) uses two fixed neutral labels, quadratic interpolation on at most two swaps at a time and a conditional moment estimate. It gives $`\eta=1/256`$ eventually. The proof uses $`O(a^2(\log_2 k)^2)`$ bits per field, so it also works under $`a^2(\log_2 k)^2\le c' w`$ for a sufficiently small absolute $`c'\gt0`$. This last saving is a separate deduction in the review. No priority claim is made.

## Audit of the pinned proof

**The bit budget and common starting point.** In the parent's notation $`1\le C_e\le d\lt2^b`$ because each edge gets a clique containing a complete pair, with at most one further nonneutral label. Every row hits that clique once or twice. For the carry move at level $h$ the negative field changes from $`2^h-C_e`$ to the same integer plus $`2^h`$. Its lower bits stay fixed. The positive field exchanges the two adjacent bits, including when the last bit is at the top of the block. Thus the two switch formulas are exact on corners. The difference of the two formulas cancels the negative field, and the sum of absolute errors in (2) is bounded even when all unsigned digits are used together.

There is one potential quantifier problem if a different starting point is used for each reading. The pinned construction avoids it. In a maximum-volume basis, replacing one vector by any candidate multiplies the volume by the absolute corresponding coordinate, at most one. This works in the current span even after its dimension drops. A remaining block belongs to every earlier candidate pool. Zero residual span implies every remaining switch vanishes by differencing signed sums. Otherwise the groups are disjoint and the best oriented discount in each is at least $`w_i(f)/(aq)`$ for active block $i$ and $`q=4(t-b)`$.

For fixed $f$, the maximizing choices are designated before sampling. Each designated block matches with probability $`1/q`$, independently across groups. First fixing all switch signs makes all discounts linear. Within each sign region, comparison signs and fixed tie breaking determine the entire designation list. At either stage, choosing at most $a$ independent vanishing forms and then counting open regions in their common flat includes lower-dimensional ties. With polynomially many forms the two counts multiply to $`\exp(O(a\log k))`$. The exponentially many signed sums used for volumes never enter the arrangement.

With $`M=\lceil K a\log^2 k\rceil`$ groups the failure probability per list is at most $`\exp(-M/(8q))`$. Since $`q=O(\log k)`$, one large absolute $K$ makes the union bound strict and gives $`M/(2q)\ge2aq`$. The polynomial exponents in the sign count can be fixed before $K$ since $`a\le k^4`$ eventually and fixed multiplicative constants are absorbed for large $k$. Choose $c$ small enough after fixing $K$. Then $`(aM+1)(t+1)=O(a^2(\log k)^3)`$ fits in each field. The chosen bits work simultaneously. Only the alternative equivalent encoding used to lower a reading depends on that reading.

**Strict violation.** The two additional tight masks in the parent's list cover the two positive edges of the four-edge trade. The active digits of $`LV-\Delta`$ lie between zero and $`L(d+3)+1\lt T`$. Their loss is minus one in the active units. At the fixed starting point the affine slack $`\alpha`$ is at least twice the maximum digit error bound, since every equivalent encoding is accepted. Thus the strict inequality (3) follows with coefficient $`T/2-mL\ge L`$. The gain on the right is positive and is a signed sum of four column slacks with two positive terms. Normalizing by the maximum over the baseline, tight and disjoint columns is legal. The gain is then at most two. The maximum-volume basis of **augmented** tight vectors also controls the intercept. It gives every tight slack below $`2/L`$ using nonnegativity and the sum bound on the list.

Two neighboring disjoint cliques share at least two labels. Swap those for two row labels in addition to the original neighboring swap. The resulting function on three bits is quadratic, so the alternating sum vanishes. The six other cliques are tight. The loss per step is at most $`12/L`$ and at most $r$ steps connect any two disjoint cliques. The maximum of one can occur only on a disjoint column. With $`L=100r`$ this gives the asserted constant gap.

**All three costs.** In the observed space take a violated halfspace of $Q$, orienting a failed equality if needed. Translation changes only the constant. Its pullback has normal in one common row space, so it also works on the cube intersection. For $Q$ take the original reading on one preimage of each **observed** column in a lift of $Q$. For the input sets take preimages of the bit columns in their own lifts. Affine validity supplies $s$ nonnegative slack products and at most one constant product in each application. This avoids transferring a lower bound through an extra cube charge.

For the pinned final step the padded columns and pair selections give the two uniform intersection events on $l$-subsets of $`4l-1`$ indices. Each product is at most one on those events by nonnegativity and the normalization. [Braun, Fiorini, Pokutta and Steurer, v3, 16 May 2014, Lemma 4, equation (5), p. 10](https://arxiv.org/pdf/1204.0957v3#page=10) with parameter one half applies separately to the products. The exponential error has a uniform constant. Only the two events enter its norm. The mean gap is at least $`(1-12r/L)/2-2/L`$, positive uniformly for large $r$. This checks the pinned use of the [published result](https://doi.org/10.1287/moor.2014.0694). The independent moment calculation in [the table proof](table.md#an-elementary-check-of-the-exponential-estimate) uses the paper's partition experiment and proves the needed weaker bound directly.

## Prior comparisons and limits

[Hrubeš and Talebanfard, Theorem 1](https://arxiv.org/pdf/2105.11996v1#page=2) give general upper and existential lower bounds for complete Boolean colorings. [Hrubeš, Theorem 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=8) relates total Boolean separation to shifted Hamming rank. The present statement fixes a partial coloring and restricts the shared space of separating normals. The [earlier grouped check](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) starts from common points and prescribed disjoint and singleton slack levels. Here the common points must be produced and the entries may vary in intervals. At the pin the sprint model and that grouped review have SHA-256 digests `8a44bb0aca026336d09dd6d348f00e4dceab0cfcbfefc7059cd048aaa67ac79b` and `f7c9309273e4a09042095ffc49fcde49de54247a9042bdfd39b979722c2a8ee9`, respectively.

I checked program and historical matches on observation dimension and common slack columns, semantic paper matches on Boolean separation and unique disjointness, and academic references and citations under available arXiv and journal identifiers. The historical index reported staleness. S2AG computer science coverage through 10 November 2026, arXiv updates through 29 December 2026 and Crossref links through July 2026 leave gaps. The cited versions govern the theorem comparisons. I did not reconcile every edition. Priority remains open.

**First missing implication.** A small arbitrary lift need not display all its separating normals in the allowed space. Elimination of shared auxiliary variables may yield additional directions. A further test could ask whether several low-dimensional spaces can use the same lifted columns when the space can change with the forbidden word. The proof here fixes one space before selecting the background. No unrestricted growth bound follows.

## Replay

From the repository root use

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check-dimension
p=${d%/*}/cc-adversary
rev=5a1c3017222ecbd6267711dcd65498134c97ef32
python3 -B "$d/verify.py"
node graph/github_math.cjs "$d"/*.md
git show "${rev}:$p/reservoir.py" | python3 -B
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Block.lean" || exit 1
  git show "${rev}:$p/Reservoir.lean" |
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
)
```

[Block.lean](Block.lean) verifies selection for all finite switch lists given the dimension and block count. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` for both printed declarations and the five pinned scalar checks. The common random encoding, interpolation, affine validity and rank argument remain hand proofs.

[Exact controls](verify.py) cover 21,840 uniform residue pairs, both orientations of each switch and 21 quadratic interpolation lengths. At clique size four, a four-block example uses an injective ordering of the tested bits, a second measurement sheared by $`2^{512}`$ with differences on separated levels, and the signed decoder. All 16 sign rays pass. The decoder vanishes on switches, so it adds no further sign cases. At clique sizes four and five the tests check 104,016 row-column pairs, including 78,272 tight and 2,032 anchored disjoint pairs. The small block count is a test instance. The asymptotic guarantee uses the proved budget. The pinned Python replay separately passed 24,096 common pairs, 20,180 carry cases and 441 functionals.

# CHECK on the entropy of a basis of column masks

**Confirmed.** For the arrays in the assignment, the first inequality in [aligned-columns (25)](../aligned-columns/fibers.md#a-necessary-dimension-on-whole-gates) holds for every indicated basis. [The Lean theorem](Columns.lean) proves it from the array assumptions. The proof below counts paths in a tree of coordinate prefixes. In particular it does not require an entropy estimate for a single ordered coordinate.

## Statement and scope

Let $`a,q,G`$ be positive integers, $`\mathcal U=\{0,\ldots,q\}^a`$ and

```math
 L_j(u)=\sum_{i=1}^a2^{i-1}\mathbf1\{u_i\lt j\},\qquad
 T_g((k,v),(j,u))=\sum_{l=1}^2 y_{g,l}(k,v)x_{g,l}(j,u).
```

The factors are arbitrary reals. Here $`1\le j,k\le q`$, $`u,v\in\mathcal U`$ and $`1\le g\le G`$. Each $`s_g`$ maps words to $`\{-1,0,1\}`$. Assume

* $`x_{g,1}(j,u)x_{g,2}(j,u)=0`$ at every input.
* Each product $`y_{g,l}(k,v)x_{g,l}(j,u)`$ is zero when $`s_g(u)=s_g(v)`$, for all remaining indices.
* $`\sum_g T_g((k,v),(j,u))=\mathbf1\{k=j\}(L_j(u)-L_j(v))`$.

Let $`O_g`$ be $`T_g`$ with its matched blocks $`k=j`$ set to zero. Let $E$ index any basis of the real span of these matrices. Put $`Z(u)=(s_g(u))_{g\in E}`$, and take $`h=H(Z(U))`$ in bits for uniform $U$ on the whole grid. The empty record has entropy zero. Then

```math
 8(G-|E|)\ \ge\ a\left((q+1)2^{-h/a}-1\right).
```

The [result record](../../results/aligned-columns.json) and complete linked parent are pinned at `f3b947c9fa4466bb130342dbd6fb838bc00831b8`. This verdict starts with the stated arrays. Realizing them by a graph, bounding the dimension or the entropy of a particular basis, and consequences for more general gates or groups are outside it.

**Independence.** This was a reused reviewer with prior exposure to comparison records, ranks, signed cancellation, the paired slack model and separate dense-mixture estimates. The frozen challenge included joint record classes of very unequal size, cancellation within a gate and correlated coordinates. The scalar median and geometric distribution route in that freeze also occurs in the parent proof. I completed the four Lean modules using the distinct prefix argument before opening the parent evidence. The overlap in the scalar test should be kept in mind when assessing independence.

## Counting a single record class

Put $`d=G-|E|`$, $`N=(q+1)^a`$. Take a largest class $F$ of words with the same record, of size $m$. Each word has record probability at most $`m/N`$, so mean surprise gives

```math
 h\ge\log_2(N/m),\qquad N2^{-h}\le m. \qquad (1)
```

Restrict **both** axes of each matrix to words in $F$, retaining all labels. Every product for gates in $E$ vanishes there. Restriction is linear, so the same holds for every mask $`O_g`$. This applies to each gate separately. In any unmatched entry at most one product of that gate can be nonzero by disjointness of the two input factors. Their sum is zero there, so each product vanishes.

Call a branch $`(g,l)`$ live at $j$ if some matched entry of that product is nonzero on $F$. A branch live at two labels would give a nonzero unmatched entry by taking the input factor of one and the output factor of the other. Thus the counts $`b_j`$ of live branches satisfy $`\sum_j b_j\le2d`$.

At each label $j$ give a word one bit for each live branch indicating whether $`x_{g,l}(j,u)`$ is nonzero. If two words $`u,v`$ agree on these bits, every product on $`((j,v),(j,u))`$ vanishes. Indeed a nonzero input at $u$ implies a nonzero input at $v$, so the output at $v$ is zero by self-vanishing. The sum identity now forces $`L_j(u)=L_j(v)`$. No independence of the bits was used.

For a nonempty subset $A$ of $F$ define

```math
 P_j(A)=\{L_j(u):u\in A\},\qquad W(A)=\prod_{j=1}^q |P_j(A)|.
```

Binary expansion recovers the threshold vector at each label. All labels together recover the word, because two different values in a coordinate are separated by a threshold. Thus

```math
 m\le W(F)\le\prod_j 2^{b_j}\le 2^{2d}. \qquad (2)
```

## Paying for the rank of the next value

Fix the coordinate order. At any node $A$ of the prefix tree retain its nonempty children $`A_k`$, partitioned by the next coordinate value $k$. For $`l\lt r`$ the two sets $`P_j(A_l),P_j(A_r)`$ are disjoint whenever $`l\lt j\le r`$. The next bit differs. On such labels the two sizes sum to at most $`|P_j(A)|`$, so their product is at most $`|P_j(A)|^2/4`$. On every other label use containment in $`P_j(A)`$. Multiply to get

```math
 4^{r-l}W(A_l)W(A_r)\le W(A)^2 . \qquad (3)
```

Order children by decreasing $`W(A_k)`$, breaking ties by increasing $k$. A child of zero-based rank $t$ has $`t+1`$ children including itself at least as heavy. Their smallest and largest coordinate values differ by at least $t$. Applying (3) at those extremes yields

```math
 2^t W(A_k)\le W(A). \qquad (4)
```

For rank zero, containment alone suffices. Along a word the factors telescope and the leaf weight is one. The sum of the $a$ ranks is at most $`2d`$ by (2). The ranks decode the path from the root, since the next list depends only on the prefix. For ranks $`t_1,\ldots,t_a`$, the $a$ positions $`i+\sum_{k\le i}t_k`$ are strictly increasing in $`\{1,\ldots,a+2d\}`$. Consequently

```math
 m\le\binom{a+2d}{a}. \qquad (5)
```

These arguments use an arbitrary nonempty class, including disconnected sets and classes in which the coordinates determine each other.

## Constants

If $`d\le a`$, convexity of $`4^x`$ on $`[0,1]`$ gives $`m^{1/a}\le4^{d/a}\le1+3d/a`$ by (2). If $`d\ge a`$, use $`a^a/a!\le\exp(a)`$ from the exponential series and (5). Then

```math
 m^{1/a}\le \mathrm e(1+2d/a)\le3+6d/a\le1+8d/a.
```

Together with (1) these bounds give the claimed inequality. If $`q=1`$ every mask is zero and the empty basis case applies directly. If the record is injective, the right hand side is zero. Even for a spanning set with $`d=0`$, (2) forces $`m=1`$.

## Audit of the pinned derivation

The needed inputs in [fibers.md](../aligned-columns/fibers.md) are the projection argument (24) and the passage to the first line of (25). For [the code in groups.md (4)](../aligned-columns/groups.md#the-group-inequality), only the one-bit rank-one case is used. When applied to separate branches, each live branch has one nonzero diagonal block of rank one and zero off-column part on the class. The factor for a one-gate group is one. This recovers exactly the budget in (2) without requiring disjointness on the output side.

Here is my check of (24). For an integer coordinate $T$ let $S$ sum the bit entropies over its $q$ thresholds. Then $`S\ge H(T)`$ by decoding and subadditivity. At an integer median, the sum of the smaller threshold probabilities equals the mean absolute distance $M$ to that median. The lower chord bound on binary entropy gives $`S\ge2M`$. For $`M\gt0`$ the two-sided geometric weights of ratio $`M/(1+M)`$ centered at the median sum to $`1+2M`$ before normalization. Nonnegativity of relative entropy therefore gives

```math
 2^{H(T)}\le(1+2M)(1+1/M)^M\le\mathrm e(1+S).
```

It suffices to split at two bits. For $`H(T)\le2`$ the chord gives $`2^{H(T)}-1\le3H(T)/2`$. Otherwise $`S\ge2`$ and $`\mathrm e(1+S)-1\le2+3S\le4S`$. Zero distance gives a constant variable. The parent's split at four bits also works.

On a uniform class the entropy of each threshold vector is at most the logarithm of its image size. In its coordinate chain rule, conditioning on earlier **full** coordinates can only lower the terms relative to conditioning on their bits. Apply the scalar bound at every history of positive probability and use convexity first over histories, then over coordinates. The sum of conditional coordinate entropies equals $`\log_2 m`$ for the largest class. Thus $`\sum_j\log_2|P_j(F)|\ge a(m^{1/a}-1)/4`$, sufficient together with (1)–(2). Equivalently, averaging over records as in the parent works since $`\mathbb E\log_2|F_Z|=\log_2 N-h`$. This checks the conditional directions and the use of joint entropy. The wider group claims, marked changes of basis and circuit realization are unnecessary here.

## Verification and replay

**Formal coverage.** [Branches](Branches.lean) proves the span restriction, separation of the two products, at most one active label per branch and bit counts. [Ranks](Ranks.lean) proves (3)–(5), including tie resolution, path decoding and the bound by the full projection product. [Estimate](Estimate.lean) proves (1) and the two numerical cases. [Columns](Columns.lean) connects these results, including uniqueness of the actual binary readings, in `ColumnCheck.columns`.

* `Word a q` is the space of functions from `Fin a` to `Fin (q+1)`. The binary powers start at exponent zero. The labels range from one through $q$. The natural number reading is cast to the reals. The two factors are indexed by a gate and a Boolean branch.
* The code uses the entropy of the record as the uniform average of $`\log_2(N/|F_{Z(u)}|)`$. Grouping equal terms gives the stated Shannon entropy, including for the empty record. Since $`E\subseteq\{1,\ldots,G\}`$, natural subtraction for $`G-|E|`$ agrees with real subtraction after casting.
* The theorem assumes spanning directly. A basis supplies this, and `Fin 3` or the integers can be used for the sign type. It takes the full sum identity and only needs its matched entries. No theorem about realizing the hypotheses is assumed.
* Lean 4.19.0, with `--trust=0` and warnings as errors, printed only `propext`, `Classical.choice`, `Quot.sound` for the final theorem and each listed helper. The scalar entropy alternative is a hand check. The connected formal proof uses the integer ranks.

From the repository root with the checkout's math dependencies built, run

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-columns
python3 -B "$d/lean_check.py"
python3 -B "$d/checks.py"
```

[The Lean runner](lean_check.py) builds the imports in a temporary directory. [The independent tests](checks.py) use integer arithmetic.

* All 67,324 nonempty subsets at $`(a,q)=(1,9),(2,2),(3,1),(4,1)`$, 240 further sampled subsets, a long diagonal and a punctured square passed the path checks. At every visited node the test checks every child pair and the actual tie-broken ranks.
* The punctured square shows why a tempting stronger projection estimate fails. Remove $`(0,0)`$ from $`\{0,\ldots,8\}^2`$. Only the first threshold loses a pattern. Thus $`\log_2 W=14+\log_2 3\lt15.6\lt 2(\sqrt{80}-1)`$. Replacing the coefficient in (24) by one would fail here.
* There were 3,133 integer mass laws, including rare atoms and large gaps. The tests compare entropy powers by clearing denominators and check the median tail sum.
* Five real-array examples cover 119 basis choices in total. Triples with coefficients $`1,-3,2`$ share a single off-column position per triple and cancel globally. Signs away from that position can encode either a rare event or a ternary digit. The same array admits bases with very different record classes, up to singleton classes. Other gates include two distinct live labels. Each basis was tested on its actual classes.
* As a check on the cancellation step, dropping input disjointness allows the outer products of $`(1,1)`$ and $`(1,-1)`$ with themselves to sum to $`2I`$ with both off-diagonal parts nonzero. This breaks the branch argument in that modified setting. It gives no counterexample under the assigned hypotheses.

I replayed the parent's [single-branch lemma](../aligned-columns/Fiber.lean) and [finite checks](../aligned-columns/grid.py) at the pin. They passed with the standard three axioms for `oneColumn`, 65,535 nonempty subsets, 5,907 interval boxes and 1,474 support pairs, of which 36 reach two labels. To repeat using the shell variable above, run

```sh
s=f3b947c9fa4466bb130342dbd6fb838bc00831b8
parent="${d%/*}/aligned-columns"
git show "$s:$parent/grid.py" | python3 -B -
git show "$s:$parent/Fiber.lean" | (cd lean && \
  LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin)
```

## Published comparisons and remaining decision

There is no external research premise in `ColumnCheck.columns`. These comparisons address attribution.

* The one-bit code is the familiar separation by bipartite graphs. See [Mubayi and Vishwanathan, v1, introduction](https://arxiv.org/pdf/0903.3048v1#page=1) and [the 2009 journal version](https://doi.org/10.37236/272). Selecting one representative per reading produces a complete graph to cover. [Alon, v1, p. 1](https://arxiv.org/pdf/2307.16784v1#page=1) reviews Hansel's related bound counting total vertex incidences. Here the charge is the number of active branches summed over labels. Restricting both axes and using disjoint inputs justifies that charge.
* [Littlestone, Algorithm 1 and Theorem 1, p. 290](https://ai.stanford.edu/~pabbeel/depth_qual/littlestone1988.pdf#page=6), [journal](https://doi.org/10.1007/BF00116827), use halving of a finite consistent class to count binary mistakes. Here the child rank is paid by the product of projection sizes. Its decrease by $`2^t`$ for a rank $t$ uses the intervening thresholds in (3).
* [Weiß, §2, equation (5)](https://www.mdpi.com/1099-4300/24/1/42) gives precisely $`S/q`$ with cumulative probabilities through values zero to $`q-1`$. See also [Klein, Mangold and Doll, §2.3](https://www.mdpi.com/1099-4300/18/7/248) on ordinal dispersion. The parent uses the unnormalized sum, conditional on coordinate histories.

**Priority open.** I searched the shared program history and the public semantic and academic indexes for comparisons, column projections, halving, biclique covers, ordinal regression and cumulative entropy. [The local graph](../../../../../../../../graph/knowledge/README.md#coverage-and-attribution) includes the 2026-11-10 S2AG CS v2 snapshot with both endpoints filtered, citing years from 2020 and abstracts from 2018, arXiv release 316 with changes through 2026-12-29, and July 2026 Crossref/DataCite links to preprints. I sampled incoming and outgoing edges for the cited works, including both identifiers for Mubayi and Vishwanathan. Their preprint did not resolve to a local S2AG identifier. Some older references were absent, live updates were pending and I did not verify a separate journal edition for the Alon preprint. The searches leave open earlier related counting arguments.

**Next decision.** The inequality constrains which records could permit a small gate count. The missing input for an application is control of the entropy of some spanning record. A concrete test is to minimize joint entropy over bases on exact small graph examples, comparing bases of the same cardinality. The rescaled triples show why testing only the first basis found can miss a much larger class.

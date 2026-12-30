# A segment makes one subtour layer cheap

**Decision for numerical slack.** Even with every tree column, all columns distinct and exposed, two extra inequalities suffice to change the near-cubic test into a table with $`n(n-1)`$ nonnegative factors. The weighted surplus used in the comparison **increases**. The loss is in the connected rows that must annihilate individual factors. The same lifted columns recover the original test after translating the prices. Consequently this example defeats a direct transfer of the numerical test, while leaving the cost of the full positive lift high.

This is a structural comparison for `priority`. The [brief](../../../../SPRINT.md) and [prior comparison](../../../../PRIOR-ART.md) are read at `d4db31edbfa303d83a1a78e3e0998a5a488641fb`. No independence or priority verdict is intended.

## Which bound belongs to which version?

Let $`P`$ be the spanning-tree polytope of $`K_n`$. Write $`w_S`$ for the indicator of the edges internal to $`S`$, and $`x_T`$ for tree incidence. For $`2\le s=\lvert S\rvert\le n-1`$ the exact support slack is

```math
M(S,T)=s-1-w_S\cdot x_T.
```

One can span $`S`$ internally and attach the remaining vertices. The zero entries are precisely the trees inducing a connected graph on $`S`$.

| Pelleriti and Pokutta | Actual cost and restrictions |
|---|---|
| [arXiv v1, 9 December 2026, Theorem 1.1](https://arxiv.org/pdf/2612.14834v1#page=2), retained as [v2, Theorem 1.3](https://arxiv.org/pdf/2612.14834v2#page=3) | Double brooms give at least $`\lfloor\binom n2(\lfloor(\log_2 n)/4\rfloor-3)/25\rfloor`$ inequalities for $`n\ge 2^{20}`$. The support argument uses multiple row sizes. |
| [arXiv v2, 14 December, Theorems 1.1–1.2](https://arxiv.org/pdf/2612.14834v2#page=2) | For $`\ln n\ge 10^4`$ the unrestricted real extension cost and the single-layer nonnegative rank are strictly above $`n^3/(10^{90}(\ln n)^7)`$. |
| [Hexagon v1, 18 December, Theorems 1–6 and Corollaries 1, 3](https://hexagonmath.org/pdf/2612.04008v1#page=2) | Repeats the seven-logarithm result and gives the stronger strict bound $`n^3/(10^{430}(\ln n)^3)`$ when $`\ln\ln n\ge500000`$. The layer's self-scaled bound is at most $`e n(n-1)`$. The opening note explicitly distinguishes the refinement from the arXiv paper. |

In both numerical versions, use any **one** $`n/16\le s\le n/8`$, retain every tree column and optionally drop the rows tight on at least one of $`m`$ specified trees with $`4m\le s`$. The entries retained are unchanged. Costs are inequalities of a real polyhedron projecting affinely onto $`P`$, with arbitrary dimension, free equations and possibly unbounded fibers. These are one line of work, treated as external preprints. The [authors' formalization record](https://lemmata.iol.berlin/spanning-tree-xc-lower-bound/) concerns their statements. I did not replay it.

## What changes with two inequalities?

Fix $`s`$ first and let $`\delta=1-s/n`$. Take the segment $`Q=[0,\lambda\mathbf1]`$ in edge coordinates with $`\lambda=\delta/\binom s2`$, and $`R=P+Q`$. Its interval parameter costs two inequalities with a repeated rational of $`O(\log n)`$ bits per coordinate. Choose $`x_T+0`$ once per tree for all prices, hence one preimage per tree in any lift of $`R`$. They are distinct exposed vertices. Indeed $`x_T-2\mathbf1`$ as a price uniquely selects $`x_T`$ on $`P`$ and zero on $`Q`$. Also $`-\mathbf1`$ exposes the entire copy $`P+0`$.

At $`w_S`$ the slack is $`M(S,T)+\delta`$. Orient each tree toward a uniformly averaged root. Let $`b_{ij}(T)`$ be the fraction of the $`n`$ roots for which $`i`$ has parent $`j`$. Then

```math
M(S,T)+1-\frac{s}{n}
=\sum_{i\ne j}\mathbf1_{\{i\in S,\ j\notin S\}}\, b_{ij}(T).
\qquad (1)
```

For each root there are $`s`$ possible tails in $`S`$, minus one if the root lies in $`S`$. Each internal edge consumes one tail. Averaging gives (1) exactly with deterministic rational coefficients. No sampling or approximation enters the factorization. Deleting any rows preserves the upper bound. The parent count is classical. Compare [Faenza, Fiorini, Grappe and Tiwary, §5.2, Proposition 2](https://arxiv.org/pdf/1105.4127#page=9) where the root must be in the row, and [Pokutta, v2, Proposition 5.4](https://arxiv.org/pdf/2606.17017v2#page=15) on the orientation relaxation. Here averaging removes the need for a row-dependent root at an exact additive cost.

In [arXiv v2, §3.2, (3.5)–(3.6) and Lemma 3.2](https://arxiv.org/pdf/2612.14834v2#page=8) single omissions with multiplicity have total weight $`4k-2`$ and adjacent doubles have weight $`3k-1`$. Before the size probabilities in (3.6), the raw difference therefore changes from $`1`$ to $`1+(k-1)\delta`$. Yet on every connected size-$`s`$ row the new value is $`\delta\gt0`$. The step from zero slack to vanishing of every active term in (3.4) fails. For instance, a connected proper $`S`$ has an outgoing parent edge for every root outside $`S`$. A proof using just the positive surplus cannot work even in this example.

**Recovery on the very same columns.** Price by $`w_S-2\mathbf1`$. On $`P`$ every tree loses exactly $`2(n-1)`$, with all ties preserved. On $`Q`$ zero now uniquely wins. The slack is $`M`$ again. This gives a useful test for fixed-cardinality controls. In general, a direction constant on the target and exposing the chosen point of a polytope summand uniquely allows a sufficiently large common translation of any finite list of prices. There is a positive gap to each other vertex unless the summand is a singleton, where no change is needed. The correlation hull in its singles and pairs coordinates has no nonzero constant direction, as testing the empty word, singletons and pairs shows.

## A sharp boundary under a restriction on factors

**Deduction using the signed cycle in [Pokutta, 12 October 2026 v2, §5.4, (5.7) and Lemma 5.6](https://arxiv.org/pdf/2606.17017v2#page=16).** That argument uses three marked positions to bound multiplicative approximation by symmetric LPs. Below the signed weights are on the rows of a fixed path column. We give the calculation for every $`3\le s\le n-3`$ and allow a nonuniform defect. For $`s=3`$ the weights reduce to (5.7).

Take the full layer, without deletions. Suppose $`M+D`$ has a nonnegative factorization in which each row factor depends only on membership in $`S`$ of at most two fixed labels of its own choice. The tree factors are unrestricted. For any Hamilton path $`T`$, complete it to the cycle $`C`$. Write $`k(S)=\lvert E(C[S])\rvert`$ and let $`\mathbb E`$ be uniform on the layer. Define

```math
L_C(f)=\mathbb E\!\left[
\left(1+\frac{(n-1)(n-2)}{(s-1)(n-s-1)}
\left(k(S)-\frac{s(s-1)}{n-1}\right)\right) f(S)\right].
```

Then necessarily

```math
L_C(D(\cdot,T))\ \ge\ 1-s/n.
\qquad (2)
```

In particular, for a constant shift this is the exact minimum. Equality follows from (1), and larger shifts use at most one additional constant factor. For a defect common to all columns its **uniform mean** must be at least $`1-s/n`$, by averaging (2) over relabelings of the path. The weights can be negative, so pointwise bounds on a general defect require care.

**Proof.** The centering term is the mean cycle edge count. Thus $`L_C(1)=1`$ and by rotation each membership indicator has mass $`s/n`$. For adjacent labels, conditional on both belonging to $`S`$, the expected edge count is

```math
1+2\frac{s-2}{n-2}+(n-3)\frac{(s-2)(s-3)}{(n-2)(n-3)}
=1+\frac{(s-2)(s-1)}{n-2}.
```

Substitution gives both-in mass $`s/n`$. For a nonedge, exactly four cycle edges meet one selected label and $`n-4`$ meet neither, so the conditional mean is independent of the nonedge. Summing the both-in masses through a fixed label gives $`(s-1)s/n`$. Removing its two neighbors and dividing by $`n-3`$ gives the remaining entry in this table.

| Pair | Both in | Each mixed pattern | Both out |
|---|---|---|---|
| Cycle edge | $`s/n`$ | $`0`$ | $`(n-s)/n`$ |
| Other | $`s(s-3)/(n(n-3))`$ | $`s(n-s)/(n(n-3))`$ | $`(n-s)(n-s-3)/(n(n-3))`$ |

All pattern masses are nonnegative. Thus applying $`L_C`$ to the factored column gives a nonnegative number. Each of the $`n-1`$ path edges contributes $`s/n`$ to the internal count, so $`L_C(M(\cdot,T))=s-1-(n-1)s/n=s/n-1`$. This proves (2).

**Symmetric consequence.** Suppose $`n\ge13`$ and the symmetric group acts on fewer than $`\binom n3`$ factor indices, with row factors satisfying $`f_{\pi j}(\pi S)=f_j(S)`$. By [Pokutta, Theorem 2.3](https://arxiv.org/pdf/2606.17017v2#page=7) with parameter three, the stabilizer of each index contains all even permutations outside a set of at most two labels. Sets agreeing on these labels lie in one such orbit. A permutation matching the remaining subsets can have its parity corrected by a transposition within the image subset or its complement. Hence (2) applies. Conversely (1) permutes the ordered pairs equivariantly, and $`n(n-1)+1\lt\binom n3`$ in this range. This conclusion uses the cited small-index theorem. An arbitrary small nonnegative factorization need not carry the hypothesized action. No unrestricted threshold follows.

## Sign of the matroid shift

[Bergamo, Hexagon v1, 29 December 2026, Theorem 1.1](https://hexagonmath.org/pdf/2612.11143v1#page=2) gives a complementary example. In the specified binary matroid on $`N`$ elements, set $`I_y=G\setminus H_y`$ and $`A_{B,y}=\lvert B\cap I_y\rvert`$ for bases $`B`$. Both ranks of $`A`$ are $`N`$. Reserving a strictly positive outer product in $`A`$ forces superpolynomially many remaining nonnegative terms. In particular $`A-\epsilon J`$ has nonnegative rank $`2^{\Omega((\log N)^2/\log\log N)}`$ for every admissible $`\epsilon\gt0`$, where $`J`$ is all ones. Part 2 also requires strict positivity of each outside sum throughout the larger image containing the base polytope.

This sign has an actual geometric test. Price the base polytope by $`-\mathbf1_{I_y}`$. Its support is $`-1`$ since the hyperplane spans codimension one and can be extended to a basis. Use the negative coordinate simplex $`Q=\mathrm{conv}(\{0\}\cup\{-e_i:i\in G\})`$, with $`N+1`$ inequalities. At the common columns $`\mathbf1_B+0`$ the unshifted slack is $`A^\top-J`$. The summand contributes $`+1`$ in every cell, giving $`A^\top`$, with one term per element. The larger image now attains outside sum zero. Entrywise domination of $`J`$ does not require any particular factorization to set it aside. Repricing by adding $`2\mathbf1`$ restores all original base ties and forces the simplex to zero. The claims about high rank use the external preprint. The sign and simplex calculation are direct.

Contrast [Braun, Fiorini, Pokutta and Steurer, Theorem 5](https://arxiv.org/pdf/1204.0957#page=16), which fixes both levels $`\rho`$ and $`\rho-1`$ on disjoint and singleton intersections and allows a constant $`\rho\ge1`$. An arbitrary added slack need not keep those levels. The tree example also rules out a general inference from the existence of a numerical gap of one.

## Reproduction and limits

Run from the checkout root.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/comparison-scope
python3 -B "$d/layer.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j 1 --trust=0 -DwarningAsError=true "../$d/Shift.lean")
```

[Exact enumeration](layer.py) checks all $`9{,}480`$ rows of the $`29`$ layers for $`6\le n\le12`$ in range and $`(n,s)=(24,3)`$, using one labeled path per order. It checks each pair pattern, the signed sum and the averaged roots. [Lean 4.19.0](Shift.lean) checks `Shift.column`, the passage from the mass, path moment, nonnegative pattern sums and a decomposition to the lower bound on the signed defect. `#print axioms` reports `propext`, `Classical.choice` and `Quot.sound`. The moment calculation, group action, geometric realizations and external rank statements remain outside Lean.

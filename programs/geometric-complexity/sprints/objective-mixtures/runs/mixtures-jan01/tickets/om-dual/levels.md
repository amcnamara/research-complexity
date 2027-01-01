# A sharp count for the zero patterns used by the signed witness

**DUAL · [slack](../../../../../../OBLIGATIONS.md) · structural consequence and limit.** The [prefix test](prefix.md) at `bbfd4ed2fa631d030ac1e80fcbba52c364e445d3` distinguishes as many target tight sets as possible in the order of their logarithm. Even allowing **all maximal two-level configurations** at the bit dimension gives the same order. This second count sharpens both estimates in [Fiorini, Macchia and Pashkovich, arXiv v1, Corollary 16](https://arxiv.org/pdf/1806.06011v1#page=7) and [Theorem 19](https://arxiv.org/pdf/1806.06011v1#page=9), as an author argument. Priority and independent review are open.

## Where the direct support count stops

In the [given family](../../../../MODEL.md), let $Z$ run over target zero sets on **all** words for individual mixtures. Then

```math
       \log_2 \#\{Z\}=\Theta(D\log D).
```

The lower bound uses only the displayed words of the prefix test. Each mixture vanishes exactly where every positively weighted pure deficit vanishes. Choose a linear basis among the underlying prices in this support, at most $D$ of them. Their **sum** has the same zeros by nonnegativity and spanning. The signed coordinates of the sum belong to $`\{-D,\ldots,D\}`$ since the pure coefficients have absolute value at most one. This gives at most $`(2D+1)^D`$ possibilities even for continuous weights.

For a fixed $Q$ with lift cost $a$, the full zeros are the product of the target zeros with the maximizing vertices of $Q$. There are at most $`2^a`$ choices of this second set. Indeed the preimages of distinct exposed faces are distinct faces cut out by tight inequalities in any lift. Thus comparing just the **number** of zero sets to $`2^b`$ cannot force $`b=\omega(D\log D)`$ at $`a=O(D\log D)`$. This leaves room for incidence constraints between zero sets, the actual values on losers and a joint obstruction involving the lifts. In particular it gives no upper bound on $`B(n)`$.

## A broader counting test

For dimension $h$ take spanning sets $`A,B\subset\mathbb R^h`$ with all pairings $`a^\top b\in\{0,1\}`$, each set maximal with the other held fixed. Both sets are finite by evaluation on any basis of the other. Identify $`(A,B)`$ with $`(M^{-\top}A,MB)`$ for invertible $M$. With $`N_h`$ the number of such linear equivalence classes, the claim is

```math
                       N_h=2^{\Theta(h^2\log h)}.                    \qquad (1)
```

Equivalently this counts maximal binary matrices of real rank $h$ without repeated rows or columns, up to separate row and column permutations. Indeed a rank factorization gives spanning sets. Any two full rank factorizations are related by a basis change, since the two left matrices give bases for the same column space. Any rank-preserving enlargement therefore extends the factors after alignment, and conversely a new vector on either side extends the matrix with a distinct row or column by spanning. This is the configuration model of [Section 2 of the preprint](https://arxiv.org/pdf/1806.06011v1#page=3). Requiring a simultaneous polytope or cone description is stronger. No new lower bound on their numbers follows here.

### Lower bound from the mixture comparisons

Use $`m=\lfloor h/4\rfloor`$, $`t=h-2m`$, and the two alternating banks of $m$ items with $t$ independent modes as in the prefix proof. The coordinate count here omits the fixed bits and inert padding. These comparisons can all occur in the mixture test by taking $`r=t+2`$ and $`n=12r`$. On the displayed words change the coordinates of the right bank back to ordinary membership bits. A column has the form $`(e_\ell,y)`$ with one active mode and $`y\in\{0,1\}^{2m}`$.

Take the coordinate unit vectors as initial rows, and for each cross pair of left $i$ and right $j$ include the row

```math
       (d_{ij},e_i-e_j),\qquad
       d_{ij,\ell}=1_{\{i\text{ follows }j\text{ in mode }\ell\}}.
```

Its pairing is the actual hit count minus one. Being zero or one requires $`y_i\ge y_j`$ when $i$ is earlier, and $`y_i\le y_j`$ when $j$ is earlier. Since the order alternates, all adjacent comparisons occur. So in each one-mode slice the compatible columns are **exactly** the prefixes, including the empty and full prefixes.

Take $B$ to be all real columns compatible with the initial rows. They are binary by the unit rows. They span by the empty prefixes and the successive differences along one mode. Now take $A$ to be all rows compatible with $B$. It contains the initial rows, so it spans and no further column can be added. Moreover $`A\subseteq\{-1,0,1\}^h`$ by the same empty prefixes and differences. This proves maximality on both sides without needing to specify the other slices.

The labeled $B$ sets distinguish the $`(m!)^{2t}`$ arrays, since one can tell successive prefixes apart by length. Within one equivalence class fix an ordered basis from a representative $B$. The images of these $h$ vectors in another displayed $B$ are binary and determine the basis change. Thus at most $`2^{h^2}`$ displayed pairs lie in a class. Consequently

```math
          \log_2 N_h\ge 2t\log_2(m!)-h^2
                     =\big(\tfrac14+o(1)\big)h^2\log_2 h.
```

The lower bound in order holds even with the stated ternary and binary coordinates. The independent-order idea already appears in the [earlier face review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. Here each individual comparison has just two allowed levels. Closing these comparisons and controlling basis changes are both needed for (1).

### Upper bound in the original coordinates

Change basis so that $A$ contains the coordinate unit vectors. Now $B$ is binary, and $A$ may still have arbitrary real entries. Associate two pieces of data to $B$.

1. Take a maximal $`C\subseteq B`$ with distinct subset sums. For $`s=|C|`$ one has $`2^s\le(s+1)^h`$ by counting possible coordinates of the sums. Thus $`s=O(h\log(h+1))`$. For example $`s/\log_2(s+1)`$ is increasing and exceeds $h$ at $`s=4h\log_2(2h)`$ for $`h\ge2`$. Every $`b\in B`$ is a difference of two subset sums of $C$. For $`b\notin C`$ this follows from the collision upon adding it, which must put $b$ on precisely one side. Store $C$ in binary.
2. Choose $`S\subseteq B`$ such that $`\{bb^\top:b\in S\}`$ is a basis for the span of the binary outer products from $B$. Store just $`L=\sum_{b\in S}bb^\top`$. Its entries are integers between zero and $`H=h(h+1)/2`$.

The crucial point is that these two data determine the same set $A$ in **dimension $h$**. Write $`\mathrm{diag}L`$ for the diagonal vector. A real vector $x$ belongs to $A$ if and only if

```math
 \begin{aligned}
          x^\top c&\in\{0,1\} &&(c\in C),\\[0pt]
          x^\top Lx-x^\top\mathrm{diag}L&=0. &&
 \end{aligned}                                                      \qquad (2)
```

The first condition makes $`x^\top b`$ integral for every $`b\in B`$. The second expression is the sum over $S$ of $`(x^\top b)(x^\top b-1)`$, since the diagonal of $`bb^\top`$ is $b$. Each summand is now nonnegative. If the sum vanishes each summand vanishes. The expression $`x^\top U x-x^\top\mathrm{diag}U`$ is linear in $U$, so it vanishes also on every $`bb^\top`$ from $B$. Thus all pairings are binary and maximality gives membership in $A$. Conversely every $`x\in A`$ passes both tests. In turn $A$ determines $B$ by maximality. Merely using a sum without ensuring integrality could lose this implication. For instance at $`x=(1/2,1/2,1/2)`$ the sum over the three unit vectors and the all-ones vector vanishes by cancellation. Their four outer products are independent. The same cancellation occurs over the full three-bit cube since all other summands vanish.

The first datum uses $`O(h^2\log h)`$ bits including its length. The second uses at most $`H\lceil\log_2(H+1)\rceil`$ bits. This proves the upper half of (1). The first test uses the elementary dissociated-set fact recalled in [Lev and Yuster, p. 1](https://arxiv.org/pdf/1005.0155v1#page=1). The quadratic sum parallels [Fiorini, Macchia and Pashkovich, Theorem 18](https://arxiv.org/pdf/1806.06011v1#page=8). In their general Theorem 19, the dimension for the quadratic count grows to the length of an integral spanning list. By using the short list as a separate **restriction on the tested points** we can keep the quadratic in the original space. This saves the two logarithmic factors relative to their $`O(h^2\log^3 h)`$ exponent. Their Corollary 16 gives an $`\Omega(h^2)`$ lower exponent.

## Evidence and gaps

The [journal abstract](https://doi.org/10.1007/s00454-020-00181-4) gives a polylogarithmic upper factor. Numbered comparisons above use the 2018 preprint, without assuming the journal proofs are identical. Local semantic and text checks for two-level configurations and maximal binary matrices found no closer scoped result. The local semantic index marked itself stale. The offline scholar index (S2AG CS v2, 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv 316 with metadata through 2026-12-29, Crossref to arXiv 2026-07) gave three incoming S2AG matches and one outgoing Crossref match under the preprint and journal identifiers. OpenAlex listed five citing works for the journal article. A visible later result, [Kupavskii and Tsarev, Theorems 1–2](https://arxiv.org/pdf/2404.17933#page=1), concerns the product of the sizes of the two sets. These checks and public title searches have incomplete coverage. For the dissociated basis comparison the same offline checks under both identifiers ([journal](https://doi.org/10.37236/604)) gave four incoming S2AG matches and no outgoing references. No priority claim.

[Levels.lean](Levels.lean) verifies the closure identity, the one-pair comparison, integrality from subset differences, the sign of the integer penalty and the equivalence (2) given those difference and quadratic span identities at the point. Lean 4.19.0 with zero trust reports only `propext`, `Classical.choice` and `Quot.sound`. The choices and sizes of the sets, lifting identities, counting, quotient and asymptotics remain hand proofs. [levels.py](levels.py) checks both closures, the prefix slices and all 64 and 36 labeled examples for $`(m,t)=(2,3),(3,1)`$. It checks (2) at 562,432 subset and point pairs in three coordinates, plus the cancellation example. These are author checks.

```sh
t=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual
python3 -B "$t/levels.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Levels.lean")
node graph/github_math.cjs "$t/levels.md"
```

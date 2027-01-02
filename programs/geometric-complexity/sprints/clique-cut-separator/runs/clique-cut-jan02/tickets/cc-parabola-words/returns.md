# When a compulsory increase must distinguish the star

Use the [whole real table](mass.md) and the [star definition of compulsory](anchor.md#result-on-the-same-full-table), with one arbitrary selection $c$ of nonnegative payments. Write $k$ for the number of entries that vary with the word at some vertex. Count the star as a word. All of the other entries, the whole support and the body lift can have unrestricted complexity here. Zero sets need not be convex. This gives a test separate from the [parent's convex-cover charge](../cc-parabola-defect/switch.md#allowing-a-convex-cover) at `11092bb5714a9af66cdc59d9941c3f18783b3b80`.

## Two different comparisons

There is a universal refit at the **same** lift cost and at most twice the joint width if one asks just for constancy among ordinary words. Give each product two identical row coefficients. Make its first entry zero outside the star columns, and the second zero on the star columns. The entries sum to the old one at each column. Only the first can have compulsory zeros in the stated sense, and it is constant on all ordinary words at every vertex. It can differ from the star. This works at all prices and on every interpolation, including after arbitrary support-only additions. An entry carrying a large negative difference against the star can therefore carry **no** difference between any two ordinary words.

The stronger question includes the star. Suppose $q$ wins at $A$ and $`F_i(\ast,q)\gt F_i(x,q)`$ for at least one word $x$. The entry must be zero at $A$. For a paid price $Y$ with $`c_i(Y)\gt0`$, consider the following possible witness to an increase. Use any endpoints $`A',B`$ and $`0\lt t\lt1`$ such that
```math
 \begin{aligned}
   &Y=(1-t)A'+tB,\qquad (1-t)h(A')+t h(B)\gt h(Y),\\[0pt]
   &q\text{ wins at }A',\qquad
          \text{some winner }r\text{ at }B\text{ has }F_i(\ast,r)\gt0 .
 \end{aligned}                                                       \qquad (1)
```
The two endpoint payments on this entry are zero for **all** selections. Their other entries and the choice of $r$ are free. The same price $Y$, vertex $q$ and entry $i$ work across every comparison with that star column. Different entries are allowed different endpoints.

## An alternative with a quantitative cost

Take any list of $M$ real polynomial tests of degree at most $D$ on the observed unit pairs, tested by their signs including equality. Consider this condition on the list.

> Whenever $`A,Y`$ have identical test signs, $q$ wins at $A$, some word has $`F_i(x,q)\lt F_i(\ast,q)`$ and $`c_i(Y)\gt0`$, the increase (1) is possible for this $`i,Y,q`$.

In other words the tests need only distinguish the prices at which the specified star is active from the paid prices lacking (1). There is no rule for any other pair. In particular a list separating those two sets separately for each entry can be combined by taking the union, provided the exceptions it permits satisfy (1). The condition can be imposed just in a chosen neighborhood with both endpoints there as well.

Take integers $`s\ge2`$, $`u\ge3`$ with $`2s^D u\le m`$ and $`M\lt u^{s-1}`$. For the local version replace $m$ by the number of free labels at the anchor. Then either

* the list fails this condition, giving an active star and a paid price indistinguishable by the tests with no such chord, or
* the condition holds and the following conclusions apply.

If all compulsory increases are word-constant including the star, then
```math
                           k\ge\tfrac85\binom u3 .                    \qquad (2)
```
More quantitatively, if $`k=o(u^3)`$, there is a common target and one entry paid there with the two compulsory zero endpoints (1) which makes a negative difference against the same star on **exponentially many** ordinary words. They can be required to have pairwise distinct strictly positive losses. For some common scale $`\rho\gt0`$, each of the indicated words satisfies
```math
            c_i(Y)\big(F_i(\ast,q)-F_i(x,q)\big)
                                \ \ge\ \rho/(4k).                     \qquad (3)
```
Here $`\rho`$ is the moving word scale before the small positive background is added, adjusted for its mixing fraction. It is unrelated to the size of the support drop. The differences in (3) need not differ numerically from one another, as shown by the refit above. The same conclusions with the exponential word count and (3) can use ordinary words **tight** at the target instead, omitting the small background.

For orientation, if $M$ is polynomial in $m$ and $D$ is constant, a sufficiently large constant $s$ leaves $`u=\Theta(m)`$. Even $`D=O(\log\log m)`$ allows $`u=\Omega(m/\log^c m)`$ for a constant $c$ depending on the two bounds. Conversely at subcubic width and without any word-varying compulsory increase, for each $`s,u`$ with $`k\lt(8/5)\binom u3`$ and $`2s^D u\le m`$ every successful list needs at least $`u^{s-1}`$ tests. These are conditions and costs for the comparisons. They do not charge each sign test as a physical inequality of the given lift.

## Proof

Use [the degree descent](degrees.md) to keep the signs fixed on a copy of all signed triple readings on $u$ bits. Fix any $q$ winning at a point $A$ of the copy. No common winner on the copy is assumed. For every paid row of that copy and every negative difference from this star, identical signs give (1). In the absence of word-varying compulsory increases there can be no such negative term on a paid coordinate. Replacing the word differences by their positive parts now gives a nonnegative factorization of the actual word losses on this whole copy with at most $k$ products.

Take the four sign patterns of each moving triple up to reversal and all $`2^u`$ words. Apart from the common positive scale there is exactly one positive pattern per triple per word. In a positive rectangle each connected component of the row triples imposes relative signs on all its labels. With nontrivial component sizes $`v_j`$, the rectangle has at most $`\sum_j\binom{v_j}3`$ rows and $`2^u/\prod_j2^{v_j-1}`$ words. Use $`\binom v3\le(5/8)2^{v-1}`$ for $`v\ge3`$ and bound the sum of powers by the product. Every product can cover at most $`5\cdot2^u/8`$ positive entries. This proves (2) by [the DENSE count](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/walls.md#the-cubic-charge) at `bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf`. There was no assumption on the number of changes in the support-only entries.

### A common target with many ordinary words

For the quantitative statement keep just the all-positive pattern of each triple. Use either the exact copy, or the interior version of [degree descent](degrees.md#if-the-comparisons-are-required-in-the-interior). Each moving triple $e$ now gives losses of the form
```math
                   \rho M_e(x)+\delta U_Z(x),\qquad
                     0\le\delta/\rho\le 1/1000,
```
with $`M_e`$ its monochromatic indicator. In the interior case take $Z$ generic so ordinary test words have positive and distinct losses there up to simultaneous complement. Indeed the labels include both signs of each final free bit, so none of these words is constant. Positive weight on every triple gives positive loss for $`m\ge6`$. Two words unrelated by complementation have different cut vectors and thus different losses as linear forms since triple indicators span the pair space. This last assertion follows also from the [exchange argument](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/cells.md#1-what-a-pure-subdivision-buys). These are finitely many genericity requirements including over every possible signed labeling, so $Z$ can be fixed before the restriction.

Fix $`v=\lfloor u/2\rfloor`$ bits, allowing any choice of the subset, and fix the other $`u-v`$ colors arbitrarily. Use the rows for triples of the $v$ free bits and average over those bits only. By [the clipped estimate](mass.md#clipping-before-summation), with $`\eta=1/10`$, all but $`O(k)`$ of these triples have a mixed word on this subcube with total negative difference at least $`\rho/4`$. Indeed if $E$ is the failing subset, at the ones the clipped positive products after division by $`\rho`$ still cover one. At the zeros their sum is at most $`1/4+1/1000`$ since the excess of the positive sum over the negative sum is at most $`1/1000`$. Thus
```math
      |E|\left[\tfrac14-\tfrac{11}{10}\tfrac34
                 \left(\tfrac14+\tfrac1{1000}\right)\right]
                                   \le C_{1/10} k ,
```
and the bracket is positive.

For just one fixed subset of $v$ bits, average this count over assignments to the remaining bits. As $`k=o(u^3)`$, at least one triple succeeds for at least half these assignments. This already gives $`2^{u-v-1}`$ different words at one target. Choose an index contributing at least $`\rho/(4k)`$ for each word. Some one index works for at least $`2^{u-v-1}/k`$ of them. After keeping at most one word per complementary pair there are at least $`2^{u-v-2}/k`$, still exponential. These words are all mixed on $e$, so the positive leakage in the interior version distinguishes their actual losses. The test condition gives (1) for that one index, independently of which of these words is used.

The same proof without any comparison condition still forces (3) with the high word count. The missing step then is the **second compulsory zero** with the required interpolation. An unrestricted lift need not provide short lists classifying such failures. The preceding estimate is invariant under word-independent additions, while its conclusion about (1) requires the stated condition.

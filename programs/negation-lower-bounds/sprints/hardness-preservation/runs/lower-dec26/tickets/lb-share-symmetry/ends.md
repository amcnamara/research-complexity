# First and last crossings in a mixed control

Here tree inputs may select arbitrary increasing graph sections. Only the middle section of this note needs vertex symmetry. The last section tests the stronger requirement of invariance under **all edge permutations**, equivalently cutoffs in the edge count, with the cutoff a completely free function of the tree subject to monotonicity.

## Two counts forced by the global pins

Use [the fixed graph parameters](rigidity.md) $`w,k,Q,e,N`$, and [the tree parameters](six.md) $`j,m,r`$. Ignore the padding, whose pins force independence. Let $`t_+,t_-`$ be the smallest number of ones and of zeros, respectively, in a tree assignment on which the K3 branches disagree. Both are at most $jm$ by path fixing. Write $`B_+,B_-`$ for the respective numbers of minimizing assignments. Their logarithms are at most $`jm\ln r=o(w)`$.

In the graph block, HC first wins on the $N$ clique edge sets of weight $e$. To describe the last losers, put
```math
b=w-2(k-1),\quad a=k-1-b,\qquad
u=a+3b,\qquad R=\frac{w!}{2^a6^b a!b!}.
```
Here $b$ is one or two, and $u=w/2+O(1)$. The last losers have $u$ missing edges and are the $R$ complete multipartite graphs with $a$ pairs and $b$ triples as parts.

For completeness, in a maximum-edge graph without a $k$-clique, two nonadjacent vertices must have equal degree. Otherwise replace the lower-degree vertex by a duplicate of the higher-degree one, gaining edges safely. Nonadjacency with equality is transitive. Indeed if two adjacent vertices both miss a third, all three have equal degrees and replacing the adjacent pair by two duplicates of the third gains one edge. Thus the parts are independent with all cross edges. There must be exactly $`k-1`$ parts since a split gains edges if fewer, and their sizes differ by at most one by transferring a vertex. Every missing edge of these graphs is pivotal.

Sum the graph crossing counts from the named pins, indexing either by total **ones at the winner** or by total **zeros at the loser**. For an increasing function these counts are differences of the two pinned counts, shifted by one. For K3 the two first nonzero entries, specified as index and value, are
```math
\big(t_++e,\ B_+eN\big),\qquad
\big(t_-+u,\ B_-uR\big). \qquad (6)
```
A first winning endpoint must be a minterm on the **whole cube**. Any strict winning subset keeps that same graph edge pivotal, contradicting minimality of the index. Dually the last losing endpoints are maximal losers. Each endpoint contributes at most $Q$ graph incidences. Consequently any matched control has at least
```math
B_+eN/Q=2^{w+o(w)}\quad\text{minterms},\qquad
B_-uR/Q=\exp((w/2)\ln w-w/2+o(w))\quad\text{maximal losers}.
```
These are lower bounds on the respective **sound** literal support and absolute mass even with cancellations, by the [intersection argument and its dual](folds.md#what-the-orbit-buys-in-a-circuit). For unrestricted signed sums a term may cover two extrema without forcing their color. No such inference is made.

## A structural alternative with only vertex symmetry

For all sufficiently large lengths **some** first positive endpoint has one of the following forms.

* Its graph has a vertex cover of size $`o(w)`$. The tree alone supplies $`e-o(w^2)`$ or more ones.
* Its graph has a complete twin class on $`k-o(w)`$ or more vertices and a disjoint independent twin class on $`w-k-o(w)`$ or more, with no edges between the classes. The tree supplies $`o(w^2)`$ ones.

To see this, select a prime $`p\le w-k`$ with $`p/k\to1`$ avoiding $`eB_+`$. Such a choice exists because the primes in each fixed left-hand fractional interval have product of log size $`\Theta(w)`$ by the prime number theorem, and $`\ln(eB_+)=o(w)`$. One can always choose the largest admissible prime. As in [the two-cycle argument](rigidity.md#two-independent-cycles), $`p\nmid N`$. Act by the two cycles on the set of **crossings**, each marked by its pivotal edge. By (6) some crossing is fixed. Its graph has at most $`e+jm`$ edges. The same proof forces no cross edges and two homogeneous blocks. Indeed $`p^2`$ and $`2\binom p2`$ each exceed the edge bound, and the factorial lower bound for labeling a nontrivial block exceeds the **whole** crossing count $`\exp(O(w))`$. If both blocks are empty the outsiders cover every edge. Otherwise one block is complete. In either case the weight in (6) gives the stated tree contribution.

Here the count is over all tree words together. One cannot divide (6) by the number of tree words to infer the weight profile of a section, or apply the single-orbit uniqueness statement at the wrong graph weight.

## A test of arbitrary mixtures of edge-count thresholds

Assume now that each nonconstant section is a threshold on the number of present edges. A graph crossing at a first positive endpoint with $s$ graph ones supplies $`s\binom Qs`$ incidences just at that tree assignment. By (6),
```math
s\binom Qs\le B_+eN,\qquad
s\le(\ln2+o(1))w/\ln w. \qquad (7)
```
Indeed $`s\le e+t_+\lt Q/2`$, and for any fixed $`c\gt0`$ the log of $`\binom{Q}{\lfloor cw/\ln w\rfloor}`$ is $`cw+o(w)`$. Thus **every** first crossing needs at least $`e-(\ln2+o(1))w/\ln w`$ tree ones.

At the last losing endpoints let $s$ instead count missing graph edges. The analogous bound is $`s\binom Qs\le B_-uR`$, with $`s\le u+t_-`$. Stirling's estimate gives
```math
\ln\binom Qu=\tfrac w2(\ln w+1)+o(w),\qquad
\ln R=\tfrac w2(\ln w-1)+o(w).
```
Decreasing $u$ by $`\lfloor cw/\ln w\rfloor`$ decreases the first log by $`cw+o(w)`$, by the successive binomial ratios. Thus $`u-s\ge(1-o(1))w/\ln w`$ and **every** such crossing needs at least this many tree zeros. In particular a realization via selectors that always have representatives with few ones and few zeros fails, independent of the cost of computing the selectors.

**There must also be many different cutoffs.** The following test allows arbitrary tree mixing. In fact one can locate a necessary graph crossing in each of order $`\log w`$ disjoint intervals of missing-edge counts even without vertex symmetry. Choose
```math
100w\le\mu\le(Q-1)/16,\qquad p=1-\mu/(Q-1).
```
For the HC mean $C$, $`p^e\le C(p)\le 2^w p^e`$, so $`C(p)\ge\exp(-0.30\mu)`$ and $`C(p)\lt1/2`$ eventually throughout the range. Moreover $`p(1-p)C'(p)\ge C(p)(1-C(p))`$. Replace the bits of one random graph successively by independent fresh bits. The chance the two endpoint answers differ is at most the sum of the chances of a change at each replacement, giving this inequality by pivotality.

The disagreement probability of the two branches is at least $`(p(1-p))^{jm}=\exp(-o(w))`$ by the same path argument. Consequently the probability of crossing at a uniform chosen edge for the control is at least $`\exp(-0.32\mu)`$ for large lengths, using the pinned sum of derivatives divided by $Q$. The number $Y$ of missing edges **other than the chosen one** has binomial mean $`\mu`$. Using the expectations of $`2^{-Y}`$ and $`2^Y`$ gives
```math
\Pr[Y\lt \mu/10]\le 2^{\mu/10}\exp(-\mu/2),\qquad
\Pr[Y\gt 3\mu]\le 2^{-3\mu}\exp(\mu).
```
Their sum is smaller than the crossing lower bound. Some crossing therefore has $`\mu/10\le Y\le3\mu`$. Take successive $`\mu`$ in ratio 32. A count threshold crosses at only one value of $Y$, so $`\Omega(\log w)`$ distinct nonconstant graph rules are necessary in this class. Sharing a table across many thresholds remains possible. No superpolynomial circuit cost follows from their number.

**Checks.** [Boundaries.lean](Boundaries.lean) proves the first-crossing minterm argument, which also applies after dualizing. [ends.py](ends.py) enumerates both extremal ranges on five through eight vertices. At six vertices the product with two three-bit majority branches gives 360 incidences at each end by counting directed crossings directly. These are checks of the counting identities, with no inference of asymptotic hardness from small examples.

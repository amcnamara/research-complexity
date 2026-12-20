# Independent review of the three-corner support test

CHECK · `j20-check-corner` · 20 December 2026 · start `8271ff2d9`

**Confirmed.** The [MIX equivalence](j20-mix.md) at `5f4153ee4` holds with the stated graph, fixed finite alphabets and fixed law. Sublinear log deficit of the largest tied set implies vanishing uniform relative error on every supported word with subexponential component count and zero leakage in closure. I reconstruct the exact barycenter by adding a small residual of point masses, which also bounds label entropy. This exact representation can use exponentially many labels. The implication from small Gram cost to small deficit in equation (1) remains open.

I knew the title, assignment and earlier graph reviews. Before reading I froze failures from asymmetric maximizing sets, synchronized repairs, forbidden interactions, tiny support probabilities and the cost of recording all choices. My test uses whole-vertex overwrites, a joint field and schedule draw, and a finite asymmetric graph with a missing edge.

## Necessity and inputs used

Write $`U=\{00,10,01\}`$. The binary pair family on graph $F$ has only linear bit scores within vertices and bilinear scores on edges, with arbitrary constants. On a general block the allowed terms are functions of proper subsets inside one vertex or of one proper subset at each end of an edge. The graph is common to all labels. There are no other hidden sites. Closing the family is done separately at each finite size.

For a law in this closure, write approximating scores as elements of the allowed finite-dimensional subspace, normalized by subtracting their value at one support point. Restrictions to the support converge by ratios. Subtract a bounded lift of the restrictions, obtained by fixing a linear right inverse on the restriction image. The new scores vanish on the support and tend to minus infinity everywhere else. One late score exposes the support on the **full** domain. Conversely scaling an exposing score gives the uniform law on its zero set when the maximum is zero. This agrees with the finite closure treatment of [Rauh, Kahle and Ay, v2, Theorem 10](https://arxiv.org/pdf/0906.5462v2#page=8), whose circuit equations give a different closure test.

In an exact barycenter of the uniform product on $`U^n`$, almost every component is supported there. Thus conditional entropy is at most $`\log A(F)`$ for the parent's maximum cardinality $`A(F)`$. Information is at least $`D=n\log3-\log A(F)`$. This proves necessity and applies to nonatomic labels too. The universal statement includes this fixed law.

Assume now $`D=o(n)`$ and fix an attaining set $B$. Uniform measure on $B$ has affinity $`\sqrt{|B|/3^n}=\exp(-D/2)`$ to the uniform product. The latter one-block support cannot be exposed by a linear bit score since tying all three corners forces a tie at $11$. Thus the [single-component Gram necessity theorem](../information-dec20/i20-mix-zeros.md#necessary-condition) at `4d7cdb7c7` supplies a unit Gram $`G=V^\mathsf{T}V`$ zero on distinct nonedges with $`\log\det(I+G)=o(n)`$. I use that prior theorem, including its spectral argument, as an input. This step goes from a tied set to a Gram. The reverse direction is the open question.

## A fixed set of whole vertices suffices

For each pair $`(x,y)`$ use the three output slots $`(x,y),(1-x,0),(0,1-y)`$, in uniform random order independently across vertices. Each valid pair gives the three corners exactly once. Consequently for any valid input the whole array of outputs has the same law, and each of its three rows is separately uniform on $`U^n`$.

Here is an alternate distance estimate. For a uniform row let $Z$ be Hamming distance to $B$. Its exposure martingale has conditional increment ranges of length at most one by coupling the unexposed letters identically. The bounded exponential moment inequality for a centered variable of range one gives $`\mathbb E\exp(t(\mathbb EZ-Z))\le\exp(nt^2/8)`$. Since $`\Pr(Z=0)=\exp(-D)`$, optimizing over $`t\gt0`$ yields $`\mathbb EZ\le\sqrt{nD/2}`$, also when the mean is zero. No independence among rows is used.

By Markov, with probability at least one half, the sum of the three distances is at most $`b=\min(n,\lceil6\sqrt{nD/2}\rceil)`$ when uncapped. With the cap one can always repair all rows by changing at most $n$ **vertices**. In either case use the union of positions changed in the three nearest words and overwrite all three entries there, including unchanged entries. The number of possible fixed repairs is bounded by
```math
N'=\sum_{j=0}^b\binom nj 27^j=\exp(o(n)).
```
Indeed $`b/n\to0`$ and the binary entropy bound controls the binomial sum. Some fixed repair has success probability $`\alpha\ge1/(2N')`$ for getting all three rows into $B$. This exact probability is independent of the valid input because the array before the fixed repair has that property. Write $R$ for the repaired vertex set. Its identities and overwrites can be fixed once for the entire construction.

Let the general block law $p$ have support $S$ in $`\Omega=\prod_{j=1}^s\Omega_j`$, $`s\ge2`$. For each missing letter $a$ form two bits testing agreement with its first site and with all remaining sites, respectively. They are both proper features. Test each such pair word with fresh permutations, using the same repair. For every supported input the success probability is
```math
\beta=\alpha^{|\Omega\setminus S|}=\exp(-o(n)).
```
With no missing letters use success probability one and omit the pins. Otherwise enumerate the assignments of supported letters on $R$, giving at most $`|S|^b`$ slices per schedule. Any word outside $`S^n`$ has a missing letter. At an unrepaired vertex the identity slot presents $11$ to one test and precludes success. At a repaired vertex the pins preclude that word.

For each fixed schedule sum the pullbacks of the original score after subtracting its maximum, then subtract single-site mismatch penalties for the fixed pins. Every summand is nonpositive on the entire alphabet. Its sum vanishes exactly on the slice. Every bit entering a pullback is constant, a proper indicator or its complement. Cross terms therefore remain supported on the original edges and take proper inputs at both ends. No multiplication of two indicators within a vertex is needed. For a given word the pin choices are disjoint, avoiding any multiplicity in the next step.

## Joint finite sampling and exact repair

Set $`P=p^{\otimes n}`$. Extend $`\log p`$ by finite values off $S$, obtaining a real function $q$ on all letters. For clarity, expand $q$ in indicators of individual letters $a$, splitting each as the product $`u_a v_a`$ of the two proper tests above. Let
```math
T_a=\sqrt{|q(a)|}\,(u_a+\mathrm{sgn}(q(a))v_a).
```
Then $`q-\|T\|^2/2`$ is proper. Use the [Gaussian envelope](../information-dec20/i20-mix-blockgram.md#construction-on-every-supported-gram) from `7ea6486de`, reviewed at [`8d33ab1f2`](../information-dec20/i20-check-blockgram.md). For concatenated features and $`h=|\Omega|`$, put $`A=V\otimes I_h`$. Let $`W_x(y)`$ be the density ratio of the Gaussian of mean $`AT^{(n)}(x)`$ and identity covariance to a centered proposal of covariance $`I+cAA^\mathsf T`$. Its proposal expectation is one and
```math
\log W_x(y)\le \tfrac h2\log\det(I+cG)+\tfrac{n}{2c}\max_w\|T(w)\|^2=:J .
```
For any nonzero singular value $r$ of $A$, completing the square bounds the field exponent $`-(y-rt)^2/2+y^2/(2(1+cr^2))`$ by $`t^2/(2c)`$ along that mode. Null modes cost zero. Choosing $`c=\sqrt{n/\log\det(I+G)}`$ gives $`J=o(n)`$ since $`\log(1+cu)\le c\log(1+u)`$ for $`c\ge1,u\ge0`$. For a fixed field the score $`\sum_i q(x_i)+\log W_x(y)`$ is legal on the full alphabet. The unit diagonal cancels the full features, and nonedge zeros preclude forbidden cross terms.

Draw the field from its proposal and an independent schedule. On every supported word, multiply $`W_x`$ by the success indicator divided by $`\beta`$. The result has expectation one and is bounded by $`B_*=\exp(J)/\beta=\exp(o(n))`$. Take $`M=\lceil n^4 B_*\rceil`$ iid draws. After scaling into the unit interval the multiplicative Chernoff bound gives failure probability at most $`2\exp(-n^2/3)`$ per supported word for relative tolerance $`e=1/n`$. A union bound over the $`|S|^n`$ supported words therefore fixes one collection of draws.

Each draw contributes the unnormalized legal weight above on each nonempty exposed slice, divided by $`M\beta`$. A diverging multiple of the exposing score implements each restriction in closure. The mixture coefficients are the individual masses, so normalization is performed only after summing. The resulting table $a$ is zero off support and satisfies
```math
(1-e)P(x)\le a(x)\le(1+e)P(x).
```
In particular no bound divides an absolute error by the probability of the support under a full extension. Normalizing gives relative error at most $`2e/(1-e)`$, with at most $`M|S|^b=\exp(o(n))`$ labels. At each finite size the closure components can be approximated sufficiently accurately by positive factors for vanishing global TV.

For an **exact** barycenter divide $a$ by $`1+e`$ instead of by its mass. The remainder $`P-a/(1+e)`$ is nonnegative with total mass $`r\le 2e/(1+e)`$. Realize this remainder by point masses in closure via individual site pins. The full label then satisfies
```math
I(X;L)\le H(L)\le \log 2+\log(M|S|^b)+rn\log|S|=o(n).
```
This completes the three-way equivalence. It does not bound the exact number of labels by a subexponential function.

## Quantifiers and hostile control

The [fixed-field parity example](../information-dec20/i20-mix-zeros-field.md) at `7de4cc359` restricts a specific interaction family. Here the support score is separately chosen and the field handles a finite extension. A graph-level failure of (1) would need linear log deficit over **all** allowed exposing scores on a subsequence with small Gram cost. For each fixed failing graph the [disjoint-copy converse](../information-dec20/i20-mix-zeros.md#disjoint-repetition-forces-an-exact-decomposition-test) lower bounds limiting log count per copy by exact information, hence by the deficit. Taking enough repetitions graph by graph preserves normalized Gram cost by direct sums. This step concerns universal sufficiency. No necessity of sublinear deficit from TV approximation on just the original sequence is inferred.

[Python](j20-check-corner.py) tests three vertices with a single edge between the first two. The score is
```math
-(x_1+x_2-1)^2-y_1(1-x_2)-y_2-x_3-y_3.
```
It ties exactly three valid words. Vertex two never has its second bit set, so no unedited triple succeeds. Overwrite the second vertex with $`00,10,10`$ and the third with three copies of $00$. On triples with missing letters $`000,111`$, 36 schedule pairs on the first vertex leave 288 nonempty slices after pinning. Each of 216 valid words is counted four times, and 168 distinct false positives appear without pins. All pulled scores pass a multilinear coefficient test over the entire nine-bit domain. A separate arithmetic test with extension support probability below $`10^{-14}`$ and simulated one-percent perturbations restores the exact target using residual mass $`10591/1075448`$. The perturbations test normalization only.

[Lean](j20-check-corner.lean) checks the fixed repair selection and residual bound with standard axioms at trust zero. The parent checks also passed. Transport, exposure, the Gram input, Gaussian sampling and the entropy argument remain hand proofs. No priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-corner.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-corner.lean)
```

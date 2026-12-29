# What a successful common weight must conceal in its factors

On the [control with small constant-transcript rectangles](limits.md), append $T$ independent conflicting-enable answers by [the padding argument](reduction.md#independent-extra-probes-on-the-actual-print). Here $`T=\Theta(r/\log\log r)`$ is the number of original answers. The total remains sublinear, with linear physical cost before free mixing. Keep every selectable path, tree choice, diagonal subset and every common weight $G$. Write $K$ for the number of labels. The **actual sum** of the new frequency ranks for this weight is at least

```math
3^T\mathrm{rank}_4 H,\qquad H=G\circ[Q=0] ,
```

because every added answer is zero on the product. The original centered answers are $Q$. Here $H$ has unit diagonal and is zero off the reached relation. Every principal square on which $H$ has no zeros has order at most $`m_0=r^{o(1)}`$, by [the original rectangle argument](../bit-linear-bank/joint.md#no-large-rectangle-even-on-the-full-family) at `6117baad0c91dedea147bdefa071f52f1bb01af0`. We can take the same positive integer $`m_0`$ for all the choices. No factor of $H$ individually has to respect the support.

**Consequence.** If the actual sum is at most $K$, then in **every** factorization of $H$ of width at most $`2^{o(T)}\mathrm{rank}_4 H`$ the average number of nonzero entries per factor vector is at least

```math
\Omega(T/\log r)=\Omega\left(\frac{r}{(\log r)\log\log r}\right) .
```

The average includes both the left and the right vectors. There is a sharper statement for factors with very unequal supports. This tests arbitrary cancellations in a decomposition of the **sum of the matrices**. It applies after changing basis, or after refactoring that sum in any way within the indicated width. Factoring each frequency separately and concatenating the lists could use a much higher width or many more incidences.

## A bound for asymmetric factors

Suppose $H$ is any unit-diagonal matrix over four elements on $K$ labels with principal nonzero squares of order at most $`m_0`$. Factor

```math
H(x,y)=\sum_{i=1}^d u_i(x)v_i(y).
```

Define quantities that can be computed from the two supports of each summand. Write $`a_i,b_i`$ for the **smaller and larger**, respectively, of their cardinalities, and $`c_i`$ for the size of their intersection. Put

```math
a=\frac{\sum_i a_i}{K},\qquad b=\frac{\sum_i b_i}{K},\qquad
c=\frac{\sum_i c_i}{K}.
```

Then $`1\le c\le a\le b`$ by the nonzero diagonal, and

```math
\log_2(K/d)\le O\left(a\log_2(2b/a)+c\log_2(2m_0c)\right).
\qquad (8)
```

We give a proof to keep the dependence on all growing parameters explicit. The first term allows different summands to put their larger supports on different sides.

### Extract odd intersections

For a label $x$ classify each nonzero pair $`(u_i(x),v_i(x))`$ by one of eleven types. There are the left-only and right-only types ignoring the nonzero value, and nine types specifying both nonzero values exactly. The all-zero pair imposes no requirement.

At each index choose one global type independently. Give the larger side's exclusive type probability $`1-a_i/(2b_i)`$, breaking ties arbitrarily, and each of the other ten types probability $`a_i/(20b_i)`$. Skip zero summands. If $`a_i=0`$ the only needed type is automatic. Retain labels whose requirements agree everywhere. Let $`L_x`$ be minus the binary logarithm of the probability to retain $x$. On index $i$ at most $`a_i`$ labels need one of the rarer types, and at most $`b_i`$ need the favored type. Since $`-\log_2(1-z)\le 2z`$ on $`[0,1/2]`$, concavity gives

```math
\frac1K\sum_x L_x
 \le\frac1K\sum_{i:a_i>0}a_i\log_2(40b_i/a_i)
 \le a\log_2(40b/a)=L.
```

At least half the labels have both $`L_x\le4L`$ and at most $`4c`$ indices with both values nonzero, by the two average bounds. Fix a choice retaining at least $`K2^{-4L-1}`$ such labels by expectation.

Use the binary linear functional $`\tau(a'+b'\omega)=a'`$ on the field. For each retained label let $`A_x`$ be the set of indices with $`\tau(u_i(x)v_i(x))=1`$. The global types ensure

```math
\tau(H(x,y))=|A_x\cap A_y|\bmod 2
```

for all retained pairs. Indeed a contribution from an index between these labels requires both labels to have that same two-sided type there. Thus each $`A_x`$ has odd cardinality, and any subfamily with pairwise odd intersections has at most $`m_0`$ labels. Repeated sets are permitted.

Keep one size $`q\le4c`$ at loss at most $`4c`$, and color the ground set with $q$ colors so each surviving set meets each color once. More precisely a uniform random coloring makes each set rainbow with probability $`q!/q^q\ge e^{-q}`$. Keep the rainbow sets in a coloring attaining the average. Each is now a tuple of $q$ entries in $`[d]`$. Pairwise intersection size is exactly the number of agreeing slots.

## Deleting a cycle of agreements

Here is a direct bound for any list of tuples on an odd number $q$ of slots over $`[d]`$, in which any sublist having pairwise odd numbers of agreements has size at most $`m_0`$. Its length is at most

```math
d m_0 B^{2(q-1)},\qquad B=q^3m_0 .
\qquad (9)
```

Keep $B$ fixed while shrinking the slot set. At one slot a tuple value occurs at most $`m_0`$ times. Suppose $`s\ge3`$ slots remain, with $s$ odd. For each slot $i$ and each value $v$ there, choose a maximal list of tuples with that value and **no agreements in any other slot** between different tuples of the list. The tuples agree in exactly one slot, so there are at most $`m_0`$ of them. Fix an enumeration of each such list.

For any tuple, at each slot $i$ it agrees in some other slot $`j\ne i`$ with a listed tuple for its value at $i$. This follows from maximality, including the case of a listed tuple itself. Choose one such arrow $`i\to j`$ tagged by the listed tuple's index. Each tuple thus supplies a directed cycle of length $`2\le f\le s`$, with a tag at each step. Choose one cycle per tuple. First keep the most frequent length, then the most frequent ordered cycle and tags at that length. The loss is at most

```math
s(s m_0)^f\le B^f.
```

On the retained tuples any agreement at a cycle slot forces agreement at its successor. Both tuples look up the same list and the same index there. Thus all slots of the cycle agree together or none do. Delete an even number $`e=2\lfloor f/2\rfloor`$ of cycle slots. This preserves the parity of every agreement count, even if tuples become identical. Since $`2e\ge f`$, the total loss down to one slot is at most $`B^{2(q-1)}`$. This proves (9).

Combining the losses gives

```math
K\le 2^{4L+1}(4c)e^q d m_0(q^3m_0)^{2(q-1)}
```

where $`e^q`$ denotes the natural exponential. This implies (8). The result concerns any given factorization over the field, including those with massive cancellation outside the reached relation.

## Application and scope

In the padded control, a successful weight would have $`\log_2(K/d)\ge T\log_2 3-o(T)`$ for the stated widths. If $`b\le r`$ then (8) requires $`a=\Omega(T/\log r)`$ since $`m_0=r^{o(1)}`$. The same conclusion holds for $b$ polynomial in $r$, with constant depending on the exponent. If $`b>r`$ the opening lower bound on $`(a+b)/2`$ already holds. More generally, any sequence of weights with a near-minimum width factorization having

```math
a\log_2(2b/a)+c\log_2(2m_0c)=o(T)
```

has actual sum at least $`K3^T2^{-o(T)}`$. The padding keeps the same separately proved [lower bound on the actual bit](limits.md#what-the-bit-actually-costs) since every witness setting used there enables only disjoint paths, even when the tree is chosen after the replies. This argument leaves open dense factors for $H$ and a fresh list of observations. The counts of nonzero entries in factors are not physical gate counts.

[Janzer, Jin, Sudakov and Wu, Theorems 1.2 and 1.4](https://arxiv.org/pdf/2504.15264v2#page=3) study precisely the related restricted-intersection Ramsey problem. Their modular bound also suffices for the order of loss used here, with better dependence on clique size. For odd uniformity take the forbidden residue to be odd, remove duplicate sets at loss at most $`m_0`$, then bound a pairwise even subfamily by $d$ using the binary identity Gram matrix. See their [dependence on uniformity](https://arxiv.org/pdf/2504.15264v2#page=22) and [journal version](https://doi.org/10.1007/s00493-026-00222-1). The cycle proof gives explicit constants for this use without relying on a hidden uniformity factor. The application here reduces directed field factorizations to that setting and charges both types of incidence in (8).

[Collapse.lean](Collapse.lean) verifies propagation along the cycle, the parity-preserving deletion, and the induction bounding the tuple list under the stated shrinking step. The maximal lists, extraction and size of a cycle class, random restrictions, field reduction, application and asymptotics are hand proofs. The three axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. Replay with [the same installation](reduction.md#the-change-in-asymptotic-target).

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-common-weight
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Collapse.lean")
```

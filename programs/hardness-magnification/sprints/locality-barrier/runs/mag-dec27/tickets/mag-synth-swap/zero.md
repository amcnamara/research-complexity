# Two occupied first ends in one parity class, with zero extremes

**Exact adverse test for unequal initial values on the pair.** Take any one address parity class for $U$. There is a polynomial path of backgrounds allowing all supports of at most $`1000n`$ paired contexts in a pool of size $`\Theta(N/n^{41/20})`$. The two extreme rows are identically zero. Each selected context toggles **both** mixed entries. Each support has a stage of minimum paid size exactly $`s=n^2`$. Nevertheless a support of three contexts has **no** positive stage with the required rigidity. At every stage two of its first entries can be toggled at unchanged minimum cost. Both tests can preserve every first parity.

There is also a stage where the equal-row XOR and the unequal-arm table are both positive, at least one of them has minimum cost exactly $s$, and their difference consists of two first entries of the selected support. We cannot infer which one is at the threshold.

## Three contexts

Use address bits $`a,b,c,d,e`$ followed by a string $r$. The first end is $`01`$ in $`a,b`$. Reserve the same $`w,y,u`$ and $`h=\lceil(41/20)\log_2 n\rceil`$ further bits $`x_i`$ in $r$ as in [the common path](orbit.md#a-common-family-including-the-bad-support). Eligible contexts $`(c,d,e,r)`$ satisfy $`w=y=u=0`$, all $`x_i=1`$, and membership of both mixed addresses in $U$. There are $`\Theta(N/n^{41/20})`$ such contexts. Choose $`r_*`$ with the required bits and parity so that all three contexts

```math
 p=(100,r_*),\qquad q=(010,r_*),\qquad l=(001,r_*)
```

are eligible. Let $`S_*=\{p,q,l\}`$ and $`T=\{p,l\}`$. The permutation exchanging $c$ and $d$ exchanges $`p,q`$ and fixes $l$.

Fix a common sequence of functions $`J_j(r)`$ on $`w=1`$ independent of $`a,b,c,d,e`$. In every table use zero on $`00,11`$. On both mixed rows on $`w=1`$ use $`J_j`$. On $`w=0`$ use the following indicators, indexed by the chosen support $S$.

| Table | First row $`01`$ | Second row $`10`$ |
|---|---|---|
| $`X_{j,S}`$ | $`1_S`$ | $`1_S`$ |
| $`H_{j,S}`$ | $`1_{S\triangle T}`$ | $`1_S`$ |

These are **two** common sequences. In the second one, the initial first bits at $T$ are ones. Flipping both entries of a selected pair preserves their XOR, including at $T$. Outside $U$ all entries are independent of $S$ and the choice of sequence at the given stage.

At $`S_*`$ the low row $`01`$ of $H$ is supported on $q$ only. Exchanging $`c,d`$ moves this support to $p$ and preserves row $`10`$. It also preserves the high slice and the extreme rows. A permutation and its inverse are free on the input references of any optimum. Thus the only two changes, on first ends $`p,q`$, preserve the minimum size **at every stage**. In particular no choice among the positive stages for this support works.

At this distinguished support write $R$ for the row $`10`$ and $`Q=w\lor d`$. Then

```math
 X=(a\oplus b)\land R,\qquad
 H=R\land\neg(a\land b)\land(a\lor(b\land Q)).
```

The latter is the supervisor's unequal arm with the orientation chosen to make a subset on $`01`$. The identity is only needed at $`S_*`$. Both changed addresses for the permutation lie on selected pairs. The change from $X$ to $H$ instead toggles first ends $`p,l`$, also selected. Put all six paired addresses in one first part and keep every remaining pool pair together in the first partition. Put all first ends in separate second parts from all second ends. Packing to capacity $`B=\Theta(n^4\log n)`$ gives $`O(N/B)`$ parts in each partition. All supports and both edits preserve the first parity record relative to the common stage. The second answers need not agree. This is an inner decision test alone.

## Pricing the maximum

Use [the same substitutions](majority.md#common-backgrounds-and-exact-costs) with $w$ as selector, $y$ as accumulator and $u$ as scratch input. Start with $`J_0=y`$. The low supports $S$ and $T$ are protected under all substitutions, including individual intermediate steps. The disjoint high slice remains common and invariant under exchanging $`c,d`$. Initial costs are $`O(n^2/\log n)`$ by the shared chunk tests, including the two extra marked contexts. Fix the term family and its order once to make the endpoint on $`w=1`$ of cost above $s$, with fewer than $`n^3`$ stages. The same lower bound applies to each endpoint by restricting to $`10`$ and $`w=1`$.

Each step increases each minimum by at most one since it is one gate at an input port, shared over all occurrences. This also holds of

```math
 m_j(S)=\max\{C(X_{j,S}),C(H_{j,S})\}.
```

Both individual costs and their maximum therefore cross $s$ exactly. The first crossing of the maximum occurs at the earlier of the two individual first crossings. At the first crossing for $`m_j(S_*)`$ the two-entry change between $X$ and $H$ connects two positives, at least one fully saturated. No assumed overhead for a mask is needed.

**Boundary.** The sequence $H$ by itself meets the support and price requirements when mixed background values can differ. It fails the unilateral test. It does not have equal mixed rows. If equality is required, $X$ is the relevant base. The joint crossing above permits $`C(X)\lt s=C(H)`$. A different stage for $X$ may still work. The [permutation exclusion](rewiring.md) applies to $X$ and explains why exchanging $`c,d`$ cannot by itself settle that case.

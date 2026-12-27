# Why pooling and a single count per list can fail

Use the [price conventions](proof.md#statement) with $`b\ge1`$. Both controls have total increasing targets. The second lower bound restricts the information made available to a decoder.

## Every mixture can hide the missing list

Take a base bit $h$ on $m$ inputs with $`M_0=S_0(h)\ge1`$. Use $`k=O(m+1)`$ paired tag bits as in [the earlier split, (11)](https://github.com/amcnamara/research-complexity/blob/7c6110c78ed9f30bf3b3d58cc8c5a6253526890b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse-box/tags.md#input-from-the-earlier-tag-construction), meaning $k$ pairs carrying a $k$-bit word $v$ when valid. Add two more pairs as a group address $`r\in\{0,1,2,3\}`$. A valid tag has exactly one high rail per pair. Write $A$ for the OR of all double occupations and $C$ for the AND of all pairwise ORs. The total bit is

```math
H(x,r,v)= A\lor(C\land h(x)).
```

An invalid input is forced to one by any double occupation and to zero otherwise. Each base extremal word at any valid tag remains extremal. Restriction and the displayed circuit give $`S_j(h)\le S_j(H)\le S_j(h)+4(k+2)`$ for $`j=0,1`$.

There are three fixed lists. Each uses the exact positive test $H$ with weight one. For $`i=1,2,3`$ put $`c_i(r,v)=v`$ at address $i$ and $`0^k`$ elsewhere. In list $i$ include each bit of $`c_i`$ and its opposite with weight $`4b`$ each. Implement both on valid tags by positive tests using the paired rails, including equality and inequality to the two-bit address. Wrap every such test $Q$ as $`A\lor(C\land Q)`$. Thus the invalid inputs receive their correct labels in every test. With $`a=S_1(H)+1`$ we have

```math
a+S_0(H)\le T_i\le a+S_0(H)+8bk(a+O(k)).
```

A valid winner and loser have $`g_i=1`$ and $`B_i=4b`$ times the Hamming distance between their $`c_i`$ words. Any two addresses leave at least one of the three lists inactive at both points. Pairs with an invalid endpoint have $`B_i=0`$ for all $i$ and still have gap at least one. Consequently **no pair** is eligible for the three lists together.

But for any convex combination, choose $i$ of coefficient at least $`1/3`$. Use address $i$ on both sides and split the valid $v$ words into the two classes $`T_+,T_-`$ from the pinned construction. The whole product of base minimal winners tagged by $`T_+`$ against base maximal losers tagged by $`T_-`$ has pooled gap one and reverse weight at least $`4b/3`$. Its price on these inputs is $`M_0`$. Indeed fixing the address reduces any positive separator to a separator on the pinned split, where the simultaneous cofactor counting argument forces at least $`M_0`$ gates. Ignoring the tags suffices on any product of valid endpoints. Thus

```math
R_{\mathrm{common}}=0,\qquad R_{\mathrm{pooled}}=M_0
\quad\text{for every nonzero nonnegative mixture}.
\qquad (10)
```

Scaling all coefficients by the same positive factor leaves the reverse comparison unchanged. The exact atom already contributes at least $`M_0`$ to each $`T_i`$. This tests the change of quantifiers in pooling and supplies no price violation.

## Counts alone can require exponentially many product answers

Consider the following restricted model for combining local comparisons. The decoder receives one integer count per list and the answers of fixed eligible-product queries. The latter must be correct on the two specified sides and may return *arbitrary* bits elsewhere. The decoder must be correct for all these completions. Allow even unrestricted computation on those observations.

For $t$ lists take one data bit $x$, one paired marker $`\ell`$ and $t$ paired index bits $v$. Use the same validity rule with $x$ as the base answer. On valid tags put $`c_i=v_i+\ell`$ as an integer. List $i$ contains the exact positive target with weight one, and both signs of each of $`[c_i\ge1]`$ and $`[c_i\ge2]`$ with weight $`w\gt b`$. These are OR and AND on the rails, with their opposites supplied by the opposite rails and the dual gates. Use the validity wrapper on every test. As above all pairs have gap at least one. Among valid pairs we have $`g_i=1`$ and $`B_i=w|c_i(y)-c_i(z)|`$.

Take as the observed count $`N_i`$ the sum of the exact test and the two uncomplemented comparisons. At valid tags $`N_i=x+c_i`$. It strictly orders every pair for which $`B_i\le bg_i`$, including invalid endpoints since their counts are three or zero. The ratio on the other valid pairs can be made arbitrarily large. The following are extremal points of the total bit, written with their valid tags,

```math
y_v=(1,0,v),\qquad z_v=(0,1,v),\qquad N_i(y_v)=N_i(z_v)=1+v_i.
\qquad (11)
```

Each diagonal pair is eligible, but no eligible product can contain two of them. For $`v\ne v'`$ choose a differing coordinate. In the orientation with index bit one at the winner and zero at the loser, the two $`c_i`$ values are both one. This cross pair has $`B_i=0`$.

For the decoder to distinguish $`y_v`$ from $`z_v`$ there must be a query containing their diagonal pair. Otherwise every query can give the same bit on both, respecting every required answer. Hence at least $`2^t`$ queries are necessary for these counts, even on just the endpoints of (11). This is a limitation on this observation model. On the promised endpoints the data wire alone suffices. The full input length is $`2t+3`$ and the total positive target costs at most $`4(t+1)`$ gates. Other choices of sampled counts are also allowed by the ticket. In (6) the many shared comparisons and their gates are explicitly paid for.

## One small example for the scope distinction

On a base AND of two bits in (10), three pairs for $v$ suffice to realize $`M_0=1`$ on the split. Take the even-parity tags on one side and the odd-parity tags on the other. No tag rail separates the classes. Neither base input is zero on both maximal losers. Thus a wire or constant cannot work, and one AND does. This is the case checked by [the finite tests](controls.py).

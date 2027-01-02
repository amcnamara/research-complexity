# One set of statistics per label for the fixed-mass switch

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · candidate on the [same signed inputs](../../../../MODEL.md). The [bit reconstruction](fold.md) uses one square per edge. For the earlier fixed-mass two-mask benchmark one can do better in shared dimension. This construction recognizes exactly zero and all measures supported on at most two masks at fixed mass $`1\le M\le 2^W-1`$, meaning their pair arrays, with **at most $`1+8k`$ shared numbers** and $`O(N)`$ physical inequalities. Here $`k=3r`$, $`d=\binom k2`$, $`W=dJ`$, and $`N=2dW`$. Take $M$ integral, including [the previous integer mass](../cc-marginal-coupling/coupling.md#one-deficit-for-all-blocks). This is a second construction. No private block recovers the whole input by design.

## What is shared

For an unordered pair of distinct masks $A,B$ assign weight $`q_A q_B`$, counting the pair once. Let $t$ sum all such weights. For each label $i$ let $`\alpha_i`$ sum the weights for $`i\in A\cup B`$, and $`c_i`$ for $`i\in A\cap B`$. Partition labels into groups of at most 12, filling all but possibly the last. For each pair within one group share $`f_{ij}`$ summing the weights for $`\{i,j\}\subseteq A\cap B`$. These are fixed homogeneous quadratic statistics with a constant-size event description per coordinate. There are at most $`11k/2`$ within-group pairs.

For two distinct masks with masses $a,b$ we have $t=ab$. The other coordinates are $t$ times the corresponding membership indicators. For a pure or zero law all are zero. A soundness proof must deal with a real vector that need not have any such meaning.

## Physical tests

Use decoded pairs $`Y_{ij}`$ and singleton readings $`h_i=\sum_{j\ne i} Y_{ij}/(r-1)`$. Impose

```math
 \begin{aligned}
 0\le h_i&\le M,\qquad \sum_i h_i\le rM,\\[0pt]
 0\le Y_{ij}&\le M,\qquad h_i+h_j-M\le Y_{ij}\le\min(h_i,h_j),\\[0pt]
 Y_{ij}+Y_{ik}-h_i&\le Y_{jk}\qquad(i,j,k\text{ distinct}),\\[0pt]
 0\le t&\le M^2/4,\qquad 0\le c_i\le\alpha_i\le t,\qquad\alpha_i\le M h_i,\\[0pt]
 \sum_i(\alpha_i+c_i)&=2rt,\qquad 0\le f_{ij}\le t,\\[0pt]
 \sum_{i\in G} c_i&\le t+\sum_{\{i,j\}\subseteq G} f_{ij}
                              \qquad\text{for each group }G.
 \end{aligned}                                                     \qquad (1)
```

A private block on an edge of value $`y=Y_{ij}`$ imposes all applicable rows of the following table. Endpoint requirements apply to both ends.

| Condition on this edge | Requirement |
|---|---|
| $`y\gt0`$ | $`\sum h_i=rM`$, $`\alpha_i=t`$, $`t-c_i=y(M-h_i)`$ |
| $`y=0`$ | $`c_i+\alpha_j\le t`$ and $`c_j+\alpha_i\le t`$ |
| $`y\lt M`$ | $`c_i+c_j\le t`$ |
| $`0\lt y\lt M`$ | $`t=y(M-y)`$ |
| Within a group | $`f_{ij}=t`$ when $y=M$, and zero otherwise |

These tests are linear after the local bit implementation below. For completeness, an exclusive label has singleton mass equal to the weight of its unique mask and that is the value of every positive incident pair. A common label has singleton mass $M$. A partial edge reads exactly one component weight. A missing edge incident with a common label must have its other endpoint absent. The total membership identity counts each mask once, and the group bound follows from $`j\le1+\binom j2`$ on $j$ common labels. The first three lines of (1) are ordinary inclusion inequalities. Pure inputs and zero also satisfy every condition.

## Excluding fractional common labels

If all readings are zero we are done. With no partial edge, every active label has singleton mass $M$ and the singleton sum forces exactly $r$ of them. The pair lower bounds give their entire clique. Otherwise $`t\gt0`$ is forced by any partial edge. Call a label active if $`h_i\gt0`$ and let $s$ count them. Its $`\alpha_i`$ is $t$ by the positive-edge rule. Inactive labels have both coordinates zero. Thus

```math
                  \sum_i c_i=(2r-s)t .                            \qquad (2)
```

Suppose $`0\lt c_i\lt t`$. It has positive pairs with **every** other active label by the zero rule, and $`h_i\lt M`$ by the positive rule. All its incident positive pairs have one value $p$, since $`p(M-h_i)=t-c_i`$. This value is partial, so $`t=p(M-p)`$ and $`c_i=p(h_i-p)`$. In particular $`h_i\gt p`$, giving $`s\gt r`$ by its row sum.

No other label can have mass $M$, since that would force the pair with $i$ to be $`h_i\gt p`$. Every other active label therefore has all its positive pairs equal to the value on its edge to $i$. All positive edges read $p$. Summing the positive rule over labels, then comparing with (2), gives

```math
       p(rM-sp)=(2r-s)p(M-p),\qquad p(s-r)(M-2p)=0 .
```

Hence $`p=M/2`$. No edge is full, so every group contributes at most $t$ to (2). There are $`\lceil r/4\rceil\lt r/2`$ groups for $`r\ge3`$. This gives $`s\gt3r/2`$. Every label with $`c_i\gt0`$ now has all $s-1$ active neighbors and therefore

```math
        \frac{c_i}{t}=\frac{h_i-p}{p}=\frac{s-r}{r-1}\gt\frac12 .
```

The rule for edges below $M$ permits at most one such label. A single fractional value cannot give the integer multiple of $t$ in (2). This contradiction proves $`c_i\in\{0,t\}`$ in every feasible witness in the partial case.

## Recovering a genuine measure

Exactly $`u=2r-s`$ labels are common, meaning $`c_i=t`$. Their singleton mass is $M$ and every pair to another label $j$ reads $`h_j`$. Every other active label has $`c_i=0`$. All positive pairs incident with it have the same partial value $y$, and $`t=y(M-h_i)=y(M-y)`$ gives $`h_i=y`$. Thus each has degree $r-1$. There are $`2(r-u)`$ such exclusive labels. At least one exists because of the partial edge, so $`r-u\ge1`$.

Among the exclusive labels the degree is $`r-u-1`$. Two neighbors of an exclusive label must be adjacent by the triangle row in (1). Hence the components there are complete, each with $r-u$ vertices, giving exactly two components. Singleton readings agree within each, say $a,b$, and $`\sum_i h_i=rM`$ gives $`a+b=M`$. Adjoin the common labels to each component and give the resulting masks those two weights. Every pair is reproduced, proving exactness and exclusion of every forbidden input. This argument does not constrain untested larger-support laws to have a sparse representative.

## Inequalities and precision

Use the external $2N$ cube inequalities. Within an edge compute the nonnegative difference in $W$ bits by ripple subtraction. The bounds in (1) already exclude negative entries. At one digit, two XORs compute the digit using the borrow. The new borrow is the OR of negative bit AND complemented positive bit with the old borrow AND the complement of the first XOR. Each XOR uses an AND and the affine output equation. Equality to zero or $M$ and the partial flag bring the count to at most $`7W`$ two-input gates per edge. Each needs at most four inequalities by [the gate rules](switch.md#physical-count).

For $`x=M-h_i,M-h_j,M-y`$, form $yx$ using both signed fields. Multiply each raw bit by $x$ with the [four weight inequalities](switch.md#physical-count) at bound $M$, and use the signed weighted sum. This costs $`24W`$ inequalities per edge. Each conditional equality with residual $L$ uses $`|L|\le4rM^2(1-b)`$ for its enable bit $b$. Use one side for an inequality. The inactive bound suffices by (1) and the forced products at binary inputs. The table costs at most 19 additional inequalities per edge. Counting (1) separately gives a loose total of

```math
                     28N+30d+8k+k^3+3 .
```

All coefficients have $`O(W+\log k)`$ bits after clearing denominators. The local descriptions use $`O(N+k^3)`$ sparse entries with copies of the singleton sum and products retained. They can be generated in $`O((N+k^3)(W+\log N))`$ bit operations plus polynomial time to determine the widths and mass constants. There is no enumeration of pairs of masks. The construction assumes the fixed integer $M$ is supplied. The [other linear-size construction](switch.md) handles varying mass with more shared coordinates.

## Adverse cases and checks

Removing the group test admits the complete graph on four active labels at $`r=3,M=2`$ with all pair values one and $`c_i=t/2`$. This array is genuine via four equally weighted masks and does not have a two-mask representation. Removing the triangle rows instead admits a six-cycle of ones at the same parameters, with all $`c_i=0`$. This one is forbidden. Three alternating labels have unnormalized loss $-1$.

[common.py](common.py) tests both deletions and compares the complete conditions against every weighted two-mask possibility on 483,161 bounded arrays at $r=3$ and $`M=2,3`$, using the first three to six labels as active. Exactly 95 pass. The test also checks 183 larger or unequal-weight cases. [Common.lean](Common.lean) checks the constant incident value, half-weight identity, strict half threshold and triangle implications. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. The integrality of the assembled indicators and the cost proof are manual. The inherited benchmark is [the two-mask comparison](../cc-marginal-selected/edge.md#the-cost-of-switching) at `444d1c3faa4b2356e69dde18490cc2284ad648cb`. This use of scaled membership statistics is a separate author deduction. Priority and independent review are open.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-quadratic
python3 -B "$D/common.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Common.lean")
```

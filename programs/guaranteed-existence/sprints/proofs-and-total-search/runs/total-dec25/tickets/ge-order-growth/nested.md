# Exact threshold for consistent nested row laws

This comparison isolates why the overlap check in [the growth proof](growth.md) is needed. For $1\le s\le m$, give each set $A$ of at most $s$ labels a signed mass-one law on observations of all comparisons meeting $A$, denoted $E(A)$. Impose the following conditions.

* Each observation with nonzero weight extends to a total order in which none of $A$ is first.
* Forgetting rows from $A$ to any $B\subseteq A$ gives the law for $B$.

**Claim.** Such a family exists exactly when $`m\ge 2^s`$. At equality, for every such family two sets of size $s$ sharing $s-1$ rows have a discrepancy of at least $`2^{-\binom s2}`$ on some event fixing all common rows and **one** additional common edge. Thus even this small part of the consistency needed to glue laws on tournaments is a real extra condition.

This is the nested problem only. The supervisor independently found the double-contraction necessity in studying the stronger full tournament problem. The argument below records my derivation for nesting and an explicit discrepancy at saturation. It does not rely on a threshold for full tournament measures.

## What nesting forces

Average over all label permutations. This preserves the hypotheses. For $`|A|=t`$, lift each observed pattern uniformly to its compatible permutations. The patterns of all rows of $A$ determine the order and ranks of $A$ and the gap containing each remaining label. Symmetry under permutations preserving $A$ setwise implies that the weight of a permutation $\pi$ depends only on the sorted ranks of $A$. Denote it by $`w_t(\pi(A))/m!`$ and number ranks from zero. We have $`w_0=1`$ and $`w_t`$ vanishes on tuples containing zero for $t\gt 0$.

For a fixed pattern on $t-1$ rows, with sorted ranks $S$, take any unmarked label in a nonempty gap $I$. It can occupy each rank of $I$ with the same multiplicity in the permutations realizing this pattern. Forgetting its row therefore forces

```math
\sum_{x\in I} w_t(S\cup\{x\}) f(x)
=w_{t-1}(S)\sum_{x\in I} f(x)
\qquad (5)
```

for $f=1$. This holds for every gap and tuple, since the original pattern can be chosen freely and a zero mass is permitted.

Suppose (5) holds at level $t\ge2$ for degrees through $D$. Fix $t-2$ ranks $R$ and a gap $I$ of $R$. For integers $0\le a,b\le D$, sum $`w_t(R\cup\{x,y\})x^a y^b`$ over $x\lt y$ in $I$. Applying (5) first in one coordinate and then separately in the opposite order shows that

```math
\sum_{z\in I} w_{t-1}(R\cup\{z\}) P_{a,b}(z)=0,\qquad
P_{a,b}(z)=z^b\sum_{x\in I,\ x\lt z} x^a
-z^a\sum_{y\in I,\ y\gt z} y^b .
```

The unweighted sum of $`P_{a,b}`$ is zero too. On $I$ these are restrictions of polynomials of degree $a+b+1$ with leading coefficient $1/(a+1)+1/(b+1)$ by taking discrete differences. Every degree from one through $2D+1$ occurs. Together with the constant, these formal polynomials span all degrees through $2D+1$, including after restriction to a short gap. Thus (5) holds there at level $t-1$ through that degree. Starting at $s$ with degree zero forces degree $`b_t-1`$ at every level, with $`b_t=2^{s-t}`$.

Now $`w_s`$ excludes the first $`b_s=1`$ ranks. If $`w_t`$ excludes the first $`b_t`$ ranks, any shorter tuple with a forbidden rank has zero weight by (5) on a nonempty gap. For a shorter tuple whose first rank $j$ satisfies $`b_t\le j\lt 2b_t`$, apply (5) on its first gap with

```math
f(x)=\prod_{i=b_t}^{j-1}(i-x).
```

Its degree is less than $`b_t`$. It vanishes on all allowed ranks in the gap and is positive on every excluded rank there. Thus $`w_{t-1}`$ excludes the first $`2b_t`$ ranks. For the final step from one marked label to none take $j=m$. If $`m\lt b_1`$, already (5) for the constant is impossible. If $`b_1\le m\lt 2b_1`$, the same product contradicts $`w_0=1`$. Hence $`m\ge2^s`$.

Conversely, [ordered completion](ranks.md) with $d=s$ works for every $`m\ge2^s`$, keeping $`b_t`$ fixed and extending the ambient interval. The only initial length requirement is $`m\ge 2b_1`$. The degree-zero part of (5) gives nesting by the same equal-multiplicity calculation. This proves the threshold.

## A forced disagreement on a single edge

Take $`m=2^s`$. Starting with the empty tuple, insert the first available rank $`b_t`$ at each level $t$ up to $s-1$. At that step the full first gap is $`[0,2b_t)`$ and the allowed interval is $`[b_t,2b_t)`$. On the latter the polynomial $`\binom{2b_t-1-x}{b_t-1}`$ is one at $`b_t`$ and zero elsewhere. Its sum on the full gap is $`\binom{2b_t}{b_t}`$. Thus for $`S=(2,4,\ldots,2^{s-1})`$ in increasing order,

```math
w_{s-1}(S)=\prod_{j=1}^{s-1}\binom{2^{j+1}}{2^j}.
```

Fix the $s-1$ common rows with these ranks and all their incident comparisons, putting exactly the labels $u,v$ in the initial gap. For $s=1$ the common observation is empty and $u,v$ are both labels. The permutations compatible with this pattern only permute labels within gaps. Its mass is

```math
\frac{2\prod_{j=1}^{s-1}(2^j-1)!}{(2^s)!}
\prod_{j=1}^{s-1}\binom{2^{j+1}}{2^j}
=2^{-\binom s2}.
```

The law marking $u$ additionally must give zero mass to $u$ preceding $v$ there, since $u$ would be first. The law marking $v$ additionally must give the **whole** displayed mass to $u$ preceding $v$. Both determine this event, which involves exactly one edge outside the common rows. This calculation is for the symmetrized family. Its discrepancy is the average of discrepancies of relabeled tests in the original family. Some original test must therefore have discrepancy at least this large. Any single tournament measure approximating both row laws on all such tests has maximum error at least half that amount.

[Exact replay](crossing.py) checks the forced event for $s=1,\ldots,5$, with inverse discrepancies $1,2,8,64,1024$. It also counts all injections of the union of two two-row sets at $m=4,8,16$ and compares the two laws and the intersection law on every common observation. With a common row, grouping unmarked labels by the number preceding that row loses no tests by symmetry. At four labels, for disjoint pairs $A,B$, the event that all edges go from $A$ to $B$ has masses zero, one and $1/6$ respectively. The higher depths pass that comparison. The finite tests do not establish the universal threshold.

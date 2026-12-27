# Universal bound with a vanishing error per tested address

In the exact model of [the order bound](bound.md), for any fixed projection upper factor $C$, write $`a=\log_2 m`$, $`b=\log_2 a`$, $`k=\lceil m/a\rceil`$. If $`w(F)\ge 3k`$, then for sufficiently large $n$,

```math
\boxed{\log_2 D_A(F)\ge k\left(b-\log_2 b-\frac{20}{b}\right).} \qquad (1)
```

This strengthens the bounded error per address in the earlier calculation. It applies to all the rows in the question, all clauses and all binary rectangle DAGs, with no loss per incoming path. It still leaves open a linear exponent in $m$.

## A variable restriction rate for the joint column deletion

Let $`P_i`$ be an ordered list of cylinders of width at most $t$ on the full table cube. Write $`F_i`$ for its first-hit events and $`p_i`$ for their uniform masses. For $`0\lt\lambda\lt1`$, fix each bit independently at rate $`\lambda`$ to a fair value, leaving the others free. Let $`q_i`$ be the probability that some completion is in $`F_i`$. Then

```math
p_i^\lambda\le q_i,\qquad
\sum_i q_i\le (2/\lambda)^t . \qquad (2)
```

The first inequality is a projection estimate for any event. For positive $`p_i`$ take $X$ uniform on $`F_i`$. Given the randomly fixed index set $R$, the success probability is the fraction of patterns on $R$ attained in $`F_i`$, at least $`2^{H(X_R)-|R|}`$. In a fixed ordering, the entropy chain rule and conditioning on all earlier coordinates rather than just the earlier selected ones give $`\mathbb E_R H(X_R)\ge\lambda H(X)`$. Use Jensen and $`H(X)=N+\log p_i`$ for $N$ bits.

For the second inequality force the cells of $`P_i`$ to their prescribed values whenever first hitting $i$ is possible. There is still a first-hit completion and every completion hits $`P_i`$. Hence $i$ is recovered as the earliest cylinder true on every completion. For fixed $i$ and fixed restriction outside those cells, the possible original restrictions there have total conditional probability at most one. The forced code has conditional probability at least $`(\lambda/2)^t`$. Sum over the disjoint code images. This is the variable-rate version of [the first-hit argument](https://github.com/amcnamara/research-complexity/blob/4b97a4a662721f65f5d7e658a887d7d958346c74/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-localize/checks.md). Compare [Lovett, Wu and Zhang, Lemmas 2.7 and 2.12](https://arxiv.org/pdf/1909.10658v2#page=8). Both inequalities above are proved here to make the constants explicit.

For any common surrounding set $V$, take the list of all cylinders with $`\nu(V\cap P_i)\le\eta`$. Their intersections with $V$ have union of ambient density at most

```math
\sum_i \min(\eta,p_i)\le\eta^{1-\lambda}(2/\lambda)^t. \qquad (3)
```

The same proof works for decreasing surrounding sets in list order by charging to the first hit. It is essential that (2) uses the unrestricted uniform table law.

[Rates.lean](Rates.lean) checks (3) at restriction rates $`1/(d_0+1)`$ for all natural $`d_0`$. Its proof of the first part of (2) uses induction on the slices of the cube. Its input threshold is $`h^{d_0+1}`$ for rational $`h\ge0`$, with output factor $`h^{d_0}`$. For a real threshold take rational upper approximations of its root tending to that root. This last limiting step is on paper.

## Simultaneous child requests

Put

```math
\begin{aligned}
d&=\lceil k(b-\log b-20/b)\rceil,\qquad
l=\lceil32kb/a\rceil,\qquad t=k-l,\\[0pt]
B_0&=\lceil b\rceil,\qquad\lambda=1/B_0,\qquad D=\frac{d+4+t\log(2B_0)}{1-1/B_0},
\qquad \eta=2^{-D},\qquad r=(1+1/b^2)D.
\end{aligned}
```

Here $D$ is a log density cost and $`D_A(F)`$ is a physical vertex count. The estimates below give $`C(r/m)^t\le 2^{-d-3}`$ and $`kb/2\le D\le2kb`$. Suppose there are at most $`2^d`$ vertices.

Use the global live sets, assigned row supports and stored cells of [the order bound](bound.md). Specifically, process children before parents. At each vertex clean the current row side by deleting unsupported rows with memory limit strictly below $t$ and spread $r$ through order $l$ off the memory. The cap $`t+l\le k`$ and [Cap.lean](Cap.lean) give the stated row cost. Assign the support per remaining row independently of its column. Delete from the live columns the whole union in (3) for the current live column side, costing at most $`2^{-d-4}`$ by the choice of $D$. Thus every surviving pair has a stored column cell of density greater than $`\eta`$ fixing its decoded bits at its assigned support's fixed addresses. This cell and support are taken just before the vertex's deletions. Both were live just after either child was processed.

Start with the final live product at the root and no memory. Its rows have spread $r$ through $l$ since $`r/m=o(1)`$ and the projection upper factor is fixed. At any current state the row group fixes addresses on memory $J$ and has this spread outside $J$. All its columns agree there and the column density exceeds $`\eta`$.

For each current row $x$ take the union of its two assigned child memories outside $J$, omitting a child if the row does not belong to its row side. If a row belongs to a child side it survived that child's cleanup, so the assignment exists. The union has size at most $`2k`$. The corresponding requests for table cells satisfy the hypotheses of [the integral exceptional-cell bound](integral.md). A requirement at distinct compatible cells entails the corresponding address pattern. An incompatible requirement has zero probability. Thus one row realizes **all** patterns on that union with columns in the current cell.

Keep the old memory while querying that union. For each branch choose a witnessing column. One child contains the pair by the cover. Its assigned memory is included in the known coordinates, and the pair survived there. Enlarge to that child's stored support and column cell, forgetting all other bits. This may use different children on different branches. It avoids losing a factor two in the row spread, which matters in (1). At a sink test a free literal by a singleton request if necessary. The resulting subcube DAG answers every source word with a false input clause. One-child enlargements may be bypassed as usual.

Keeping the old memory and both new ones incurs width below $`3t\le3k`$. This contradicts the width hypothesis. The earlier [bounded-error estimate](bound.md) works already at width $k$. At linear width the distinction is immaterial.

## Arithmetic

The definitions give $`D/(kb)\to1`$. In particular the hypotheses in [the integral bound](integral.md) hold. For large $m$,

```math
D\le\frac{k(b+1+\log(B_0/b))+5}{1-1/b}\le k(b+3),\qquad
r\le k(b+4).
```

The term $`t\log b`$ in the list cost was offset by the subtraction in $d$. Since $`m/k\ge a/(1+a/m)`$, we obtain

```math
\log(m/r)\ge b-\log b-7/b .
```

Also $`lb=o(k/b)`$ since $`b^3/a\to0`$. Thus for large $m$,

```math
t\log(m/r)\ge k(b-\log b-8/b)\ge d+3+\log C .
```

It follows that $`D_A(F)\gt2^d`$. This establishes (1).

## Price of the unconditional range requirement

The particular test in this proof asks a cleaned support to handle **every** column set of density above $`2^{-D}`$, even on a singleton request. It already meets a sharp obstruction in the last example of [the cluster comparison](mass.md). Indeed take $`k+1`$ positions and $`A=\lceil m/(kb)\rceil+1`$ coarse symbols in that modular-sum construction. Then the number of equal-mass clusters has logarithm

```math
k\log A=k(b-\log b)+O(kb/a)=k(b-\log b)+o(k/b).
```

In each position of each cluster there are at most $`m/A+A\le kb`$ available cells for large $m$. Here $`D=kb+(2+o(1))k`$. After fixing at most $k$ positions, fix every accessible table cell at one other position of the prefix to zero. The resulting density exceeds $`2^{-D}`$, yet no row can supply a one there. Conversely lists of size at most $kb$ at $k$ positions force cluster mass at most $`C(kb/m)^k`$. Thus this price is tight up to $`o(k/b)`$ in log size for the stated cluster cover. This comparison concerns a proof requirement and a row split. It provides no upper bound on a complete graph.

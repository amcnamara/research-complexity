# A quantitative obstruction to using one-way implications

Here $D$ counts ordinary XOR clause search as in [the restriction test](shifts.md). Write $w(l)$ for the number of occurrences of signed literal $l$ as a **satisfying** literal in $F$. Both signs occur, with $`w(l)+w(\neg l)=4`$. For distinct underlying variables draw an arrow

```math
l\longrightarrow m
\quad\text{when}\quad
D(F|_{l=1,m=0})\le d.
```

Both the arrow and its contrapositive are present. A sublist of $r$ clauses forcing the implication gives such an arrow with $`d\le 2\cdot4^{3r}`$, by reading both players' bits of its variables on the restriction and reporting a failed clause. More generally the test is about actual cost, even if no small sublist proves the implication.

Let $`B=16d+63`$, for $`d\ge1`$. The following hold with the same degree and minimality hypotheses as in [the model](split.md).

1. If $`g_5(V)\gt B+64N`$, every arrow goes from a sign of weight **one** to a sign of weight **three**. No two arrows can be consecutive. In particular any one arrow suffices for an upper bound $B+64N$ on a formula where both signs of every variable occur twice.
2. If $`g_4(V_\oplus)\gt B`$, every arrow goes from weight at most two to weight at least two. No walk of four arrows and no directed cycle is possible. In particular a local equality or complementation between any two variables suffices for an upper bound $B$ on the mixed class. For the full model at four a separate argument about the other profiles is necessary.

## Paying for a branch

Partition by the value of a literal $l$, by querying its row and column bits. For the branch $l=1$ there are two useful choices of fixed extra prohibitions.

* Take a clause containing $`\neg l`$. Its falsifying tuple already has $l=1$. Add the other three tuples of that half on the same scope. Reading the other two XOR bits now gives a failure label. This costs at most fifteen nodes after fixing the address pair of $l$.
* Given $`l\to m`$, take **every** occurrence containing $m$ and add its falsifying tuple with just the variable of $m$ flipped. This costs $w(m)$ extra tuples. Run the cheap restricted graph fixing $l=1,m=0$ even when the actual $m$ is true. Each reported restricted occurrence has all its other literals false. If $m$ was deleted there and is actually true, the added tuple gives a valid answer. Otherwise the original label works. Read the two bits of $m$ once at entry to select the output rule on this branch. A binary query tree with three internal nodes and four copies of the graph costs at most $3+4d$.

The same choices work with $`\neg l`$ for the other branch. Take the union of the paid lists **before** seeing either input. The partition and the two branches together cost at most $`3+4\max(15,3+4d)`$ by disjoint copies. This is at most $B$. The copies keep the queried address pairs fixed, including the address pair of $m$ when needed. No union of nonrectangular branches is used. Apply the fixed-list upper direction of [the shift comparison](shifts.md) with the appropriate budget.

An arrow and a direct branch cost at most $`w(m)+3`$ losses. The contrapositive gives $`w(\neg l)+3`$. At five, escaping both forces $`w(m)=w(\neg l)=3`$. At four, escaping both forces $`w(m),w(\neg l)\ge2`$. Every internal literal of an arrow walk then has weight exactly two. For a walk

```math
l_0\longrightarrow l_1\longrightarrow l_2\longrightarrow l_3\longrightarrow l_4
```

use the arrows $`l_2\to l_3`$ and $`\neg l_2\to\neg l_1`$. The cost is $`w(l_3)+w(\neg l_1)=4`$. A cycle can be traversed repeatedly. This proves both assertions.

## Other inexpensive restrictions

A prescribed value on a single variable can always be imposed for three losses by paying for the opposite half. Two prescribed values on the same available scope can be imposed for five. Pay three for the opposite first half, then two tuples for the quadrant agreeing with the first prescription and missing the second. Read both XOR bits on the accepting quadrant and invoke the restricted graph. All other branches already have a direct answer, after reading the other addresses on their chosen scopes.

For an arbitrary partial assignment $`\rho`$ another sufficient budget is

```math
\sum_{c\text{ not satisfied by }\rho}
(2^{|S_c\cap\mathrm{dom}(\rho)|}-1).
```

On each remaining clause pay for all extensions of its restricted falsifying tuple except the original one. Simulate the restricted graph ignoring the fixed coordinates. At each terminal read the actual XOR bits of deleted variables in that clause and give the corresponding original or extra label. This costs at most 127 nodes per replaced terminal even with all three positions deleted. In particular two balanced variables with no common clause can be fixed for four losses. These arguments use the freedom to place extra answers on existing scopes. They do not assign any special meaning to a reverse difference.

The arrow test permits slack on a one-way copy. It does not require either copy to be a function of the other on satisfying assignments. It also gives a joint obstruction to a six-pattern design at five. Each adjacent pair might individually permit three out of four bit pairs, compatible with six allowed tuples after adjoining one free bit. Already two consecutive locally forced implications give a cheap circuit by the degree count. A large projection at each individual scope alone cannot certify hardness.

# One common parity removes the per-terminal read bound

Use [the residual placement](residual.md) at weights $w,w+g$, including all mixed inputs there. Fix a common setting of any selector flags that have these same values throughout the two tested layers in the residual. The main decision is positive AND/OR on the raw ports with those flags fixed. It can reuse any of the individual reviewed regional answers as their actual constants on the test. Allow the additional conjuncts described in the placement. Require the correct output on $`U\cap Z`$ and $`V\cap Z`$ at the two weights only. The circuit is nonuniform and deterministic. Count every physical binary AND, OR and unary NOT once, including input complements, flags, any supplied evaluations and shared producers. Inputs, wires, constants, fan-out and depth are free. Let $s$ be this total and put $S=s+P+2$.

A proof on a true input unfolds one successful branch at each OR and both branches at each AND. Its reads are occurrences at leaves. This is a structural condition on the proof. The gate cost is for the physical circuit. When a guaranteed regional answer is used as a constant, do not expand that occurrence. Other reads of its internal computation still count in the usual way.

## Claim and parameters

For each sufficiently large order and each integer $`1\le R\le(\log_2 n)/128`$ use

```math
 \delta=1/(128R),\qquad B=256R^2+1,\qquad T=64B,\qquad
 m=\left\lfloor\frac{n}{32\cdot 2^{32R}}\right\rfloor .
```

There is a common list of $T$ perfect matchings to use in the placement. Suppose a fraction $p$ of the coherent singleton tests at $w$ each have **some** main proof with at most $Rn$ occurrences in total at the $n$ ordinary parity terminals. Even the common parity terminal may be read arbitrarily often, as may the information terminals and every other row. Then

```math
 p\binom mk\ \le\space
 T\,2^B B (B S)^{B-1}(1+n/2)^{\lfloor k/2\rfloor}
 \qquad (1)
```

for every integer $`1\le k\le m`$ with $`4k\le g`$. No limit on any one row is imposed. A hypothesis on each minimal true set of the realized monotone function suffices, because each accepting input contains such a set and its proof still works. A bound $C(n+1)$ including the common terminal suffices with $`R=\lceil 2C\rceil`$ for $`C\ge1`$.

## Pieces of one proof

Every ordinary parity terminal must occur. Otherwise reverse its pinned bit alone, obtaining the negative at weight $w$ in [the placement](residual.md#the-negative-test) with all other leaves and any constant regional observations preserved. The allowed extra checks pass there.

Choose one qualifying proof per covered input $x$. Mark all ordinary parity occurrences and no others. Cut it into pieces by the [earlier method](https://github.com/amcnamara/research-complexity/blob/8ca6c8c7c21d59eb055601c5376cb350d1c1b347/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-two-uses/pieces.md#a-small-cut-with-several-pieces). With $`t=\lceil\delta n/2\rceil`$, repeatedly remove a deepest residual subtree containing at least $t$ marks, leaving a zero-mass hole. Every removed piece has at most $`2(t-1)\lt\delta n`$ marks by binary fan-in since $`t\ge2`$. At most $`Rn/t\le B-1`$ pieces are removed. Keep the remaining root piece, allowing a single hole as root.

Number pieces by removal order and put the root last. Record the count, each removed piece's parent number, and the **physical producer** of its root wire. There are at most $`B(B S)^{B-1}`$ patterns. For equal patterns, one can take any donor for each piece independently. The holes in a chosen parent are labelled by their child numbers. Each child proves exactly the required producer, wherever that hole occurred in the chosen parent. Induct in removal order. The resulting proof forces acceptance on any test containing all its chosen raw leaves. It can use different OR justifications of the same wire. No count of proof addresses, unfolded gates or repeated fan-out is added to $s$.

Write $`A_x(i)\subseteq[B]`$ for the pieces touching ordinary position $i$. These sets are nonempty. The sum of their sizes is at most $Rn$, and any one number occurs in at most $`\delta n`$ of the sets.

## Many pairs separated by the same two colors

The list of matchings must work **before** any choices of proofs. For an arbitrary assignment of sets satisfying the last two bounds, call a position light if its set has at most $16R$ numbers. There are at most $n/16$ other positions. Call a pair good if both are light with disjoint sets.

Expose the first $n/4$ ordered pairs of a uniformly permuted list of the positions. At every exposure of a position at least $n/2$ candidates remain. The first member of a pair fails lightness with probability at most $1/8$. Given its lightness, the second is excluded by heaviness or intersection at at most $`n/16+16R\delta n=3n/16`$ positions. Thus the conditional probability of a good pair is at least $1/2$ after any earlier pairs. If $Y$ counts the good pairs, successive conditioning gives $`\mathbb E[2^{-Y}]\le(3/4)^{n/4}`$. Hence

```math
 \Pr[Y\lt n/32]\le 2^{n/32}(3/4)^{n/4}\le \exp(-n/32).
```

Draw $T$ independent matchings this way. Even after a union over at most $`2^{Bn}`$ assignments the failure probability is below one. Fix the successful list. This use of probability chooses test masks and entails no randomness in the separator.

For each proof choose a matching with at least $n/32$ good pairs. Color the piece numbers independently red or blue. A good pair has probability at least $`2^{-32R}`$ of having all occurrences of its first position red and all of its second blue. Fix a coloring attaining at least the expectation, and retain exactly $m$ such pairs. Both the matching and coloring can change with the proof.

## Two donors and one common equation

For a covered $x$ and any $k$-set $F$ of its retained edges record

```math
  (\text{piece pattern},\ \text{coloring},\ \text{matching index},\ z=x\oplus{\bf 1}_F).
```

The center $z$ is a vector of all $N$ information bits, used only for counting. For another pair $(y,D)$ with the same record, $x,y$ differ on exactly the edges in $`F\mathbin\triangle D`$. They all lie in one matching. Let $`l=|F\setminus D|=k-|F\cap D|`$. There are $2l$ changed information bits. The common parity agrees in both words.

Take the **red pieces of the first proof and the blue pieces of the second**.

* On $`e\in F\setminus D`$ choose the endpoint whose first-proof occurrences are all blue. No occurrence there comes from the first proof. Pin its ordinary parity to $`u_i(y)=u_i(z)`$.
* On $`e\in D\setminus F`$ choose the endpoint whose second-proof occurrences are all red. No occurrence there comes from the second proof. Pin its ordinary parity to $`u_i(x)=u_i(z)`$.

These prescriptions still work with no occurrence at a chosen row, or with every excess read of the other proof concentrated there. Equality with the center follows since each position is incident to only one edge of the chosen matching. This is where the [previous argument](https://github.com/amcnamara/research-complexity/blob/8ca6c8c7c21d59eb055601c5376cb350d1c1b347/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-two-uses/pieces.md#a-collision-gives-one-forbidden-mask) would have needed a bound on the other proof at the changed block.

Pin the common terminal to $h(x)=h(y)$. At all remaining leaves use the forced tuples, taking a singleton from $x$ where none is forced. At most the changed information leaves and the **other** endpoint of each changed edge can be doubled. This costs at most $`4l\le4k`$ extra ports. Pad to $w+g$ on the exterior. The shared pattern forces main acceptance and all checks pass. Both original proofs can be entirely different from the resulting proof.

Sum the common equation and the $2l$ ordinary equations just pinned. Each changed information bit occurs in the common equation and **exactly once** at a selected endpoint, so its coefficient vanishes. Each surviving information leaf has the bit of $x$. All selected ordinary parities have the values from $z$. Equivalently, relative to the coherent assignment $x$, the only changes with nonzero coefficient are the $l$ selected outputs for $`F\setminus D`$. Each of them flips. Thus if $l$ is odd, the [odd-sum certificate](residual.md#the-negative-test) forces rejection inside $Z$, contradicting the splice. Consequently

```math
 k-|F\cap D|\ \text{is even for every pair in a common record}.
 \qquad (2)
```

It would be wrong to conclude that the record determines the flip set. Two disjoint two-sets pass (2). The next count suffices.

## Counting a record by its intersections

Put $`q=\lfloor k/2\rfloor`$. Each record determines the matching and center, so its pairs are identified by their $k$-subsets of $n/2$ edges. For distinct members, (2) restricts their intersection sizes to $k-2j$ with $`1\le j\le q`$. This is the uniform intersection setting of [Ray-Chaudhuri and Wilson, Theorem 3](https://www.i-repository.net/contents/osakacu/sugaku/111F0000002-01203-15.pdf#page=6). Here is a direct proof of the slightly looser estimate used in (1), also covering $q=0$.

Index a rational matrix on both sides by the members of this record. Its entry for $F,D$ is

```math
 \prod_{j=1}^{q}\big(|F\cap D|-(k-2j)\big).
```

The matrix is diagonal with nonzero diagonal $`\prod_{j=1}^{q}2j`$. Each factor is a dot product on the edge set plus one extra coordinate. Use the incidence vector of $F$ extended by $2j-k$ and that of $D$ extended by one. Expand the product by choosing a coordinate independently in each factor. Each of the $`(1+n/2)^q`$ summands is a column times a row, so the rank and thus the number of members are at most this many. For $q=0$ the product is one and at most one member is possible.

There are $`p2^N\binom mk`$ encoded pairs. The number of records is at most $`2^N T\,2^B B(B S)^{B-1}`$. Apply the rank bound and cancel $`2^N`$ to obtain (1).

## Growing gaps at one fixed exponent

Let $`a\ge1`$ and $`b\ge0`$ be fixed, $`s\le P^a`$ and $`p\ge P^{-b}`$. Uniformly for the stated range of $R$ we have

```math
 g=O_{a,b}(R^2).
 \qquad (3)
```

Indeed $`m\ge n^{3/4}/64`$ eventually, and $B,T$ are at most polylogarithmic. Take $`k=\lceil20(a+b+3)B\rceil`$, which is at most $m$ for large orders. Then

```math
 \frac{\binom mk}{(1+n/2)^{\lfloor k/2\rfloor}}
 \ \ge\ \left(\frac{m}{k\sqrt n}\right)^k
 \ \ge\ P^{k/20},
```

since $`n=\Theta(P^{1/4})`$ and $k$ is polylogarithmic. On the other side $`T\,2^B B(BS)^{B-1}\le P^{(a+2)B}`$ eventually. This contradicts (1) if $`g\ge4k`$, proving (3). In particular at constant average reads, even inverse-polynomial coverage fails along **any** sequence with unboundedly increasing gap. The placement and the covered proofs may vary with the order.

Equivalently for a growing tested gap, choose $R$ to be the smaller of $`\lfloor(\log_2 n)/128\rfloor`$ and $`\lfloor c_{a,b}\sqrt g\rfloor`$ for a sufficiently small fixed positive constant. At least a $`1-P^{-b}`$ fraction of coherent tests on the resulting placement require more than $Rn$ ordinary parity leaves in **every** main proof, for any fixed $`b\gt0`$. This gives a lower scale $`\Omega_{a,b}(\min(\sqrt g,\log_2 P))`$ for the average over the designated parity positions. A claim about one arbitrary preassigned set of positions would require a separate placement argument.

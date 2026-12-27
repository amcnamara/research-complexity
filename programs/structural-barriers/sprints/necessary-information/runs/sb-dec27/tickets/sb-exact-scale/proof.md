# A square root of a logarithm is necessary

**Candidate counterexample for the [chain obligation](../../../../../../OBLIGATIONS.md).** There is a family of partial Boolean functions on finite alphabets with nonempty domain exactly $`P(x,z)\land Q(y,z)`$ and fractional rectangle weight $w$ for $P$, for which the following hold.

* The first separate cut $`D_1(\alpha(x),y,z)`$ uses two bits at pointwise error at most $1/4$.
* The second separate cut $`D_2(\beta(x,y),z)`$ is exact with one bit.
* At pointwise error at most $1/3$, the minimum of the larger message length in $`D(B(A(x),y),z)`$ is $`\Theta(\sqrt{w\log w})`$ along the family.

Only the displayed arguments and public randomness independent of the fixed input are available. Descriptions and local work are free. We count fixed maximum binary lengths including all control. The lower bound allows arbitrary changes to **both** messages. It rules out a uniform $`O(\sqrt w)`$ bound. It leaves a factor $`\sqrt{\log w}`$ to the [general upper bound](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md) for large $w$.

## A placement hidden from the reader

For an integer $`a\ge1`$ set

```math
m=2^a,\qquad t=am,\qquad n=4tm.
```

A placement $`K=(D,\phi)`$ consists of a subset $`D\subseteq[n]`$ of size at most $`3n/4`$ and an injection $`\phi:[t]\times[m]\to[n]\setminus D`$. Points of $D$ are available for padding. The supplier and observer may have **different** placements.

* The supplier has $`x=(K,X)`$, where $`X\in[m]^t`$. Its selected points are $`S(x)=\{\phi(i,X_i):i\in[t]\}`$.
* The observer has $`y=(K',u,V)`$ with $`K'=(D',\phi')`$, $`u\in[t]`$ and $`V\in\{-1,1\}^m`$.
* The reader has a subset $`z\subseteq[n]`$. Use signs for the two answers.

Define the two predicates independently by

```math
\begin{aligned}
P(x,z)&=[S(x)\cap z\ne\varnothing],\\[0pt]
Q(y,z)&=[z=T\cup\{\phi'(u,j)\}\text{ for some }T\subseteq D',\ j\in[m]] .
\end{aligned}
\qquad (1)
```

The domain is **all** triples satisfying both. Give answer $`V_{X_u}`$ if $`K=K'`$ and $-1$ otherwise. In particular equality of placements is a case of the answer rule, never an extra promise. When the placements match, (1) forces $`j=X_u`$ because the selected points all avoid $D$ and the placement is injective.

## Separate costs and weight

A public map colors each placement independently with a uniform two-bit string. The supplier sends its color. On unequal colors the first decoder returns $-1$. On equal colors it finds the unique $j$ in (1) from $`y,z`$ and returns $`V_j`$. It is correct on every match. On any fixed mismatch it errs only on a collision, with probability at most $1/4$. The exact second sender reads both placements and the word and sends the answer itself. The domain includes both answers at the same question by varying $V$.

There are $n$ complete rectangles inside $P$, one per point, using membership of that point in $`S(x)`$ and in $z$. Conversely every $t$-set is a possible $`S(x)`$ by taking $`D=\varnothing`$, placing the prescribed points in the first column and filling the remaining cells injectively. For each cyclic position $i$ in $`[n]`$, choose a supplier with selected set the $t$ consecutive points starting at $i$, and pair it with $`z=\{i\}`$. No complete rectangle can contain two of these pairs. That would require two distinct starts to lie in each other's forward intervals, impossible since $`2t\le n`$. Summing the fractional coverage constraints on these $n$ pairs proves

```math
w=n.
\qquad (2)
```

## An attaining chain

Use the same two-bit color in the first message. On equal colors the observer lists $`\phi'(u,j)`$ for the positive entries $`V_j=1`$. On unequal colors send the empty list. Pad to $m$ names using zero as a blank. The reader returns $+1$ exactly when the list meets $z$. On matching placements exactly one point of the row belongs to $z$, and the padding in $z$ cannot be in that row. On mismatches a wrong answer requires a color collision. The lengths are

```math
2,\qquad m\lceil\log_2(n+1)\rceil=O(t).
\qquad (3)
```

## An obstruction for arbitrary chains

Use the following law, supported on matching placements. A distribution just on this part is enough for a pointwise lower bound.

1. Take a fair random subset $D$ of $`[n]`$ conditioned on $`|D|\le3n/4`$. Given $D$, choose a uniform injection into its complement. Give the same $K$ to both senders.
2. Choose $X$, $u$ and $V$ uniformly and independently of each other and of the placement.
3. Choose $T$ uniformly among subsets of $D$, independently given $D$. Give the reader $`z=T\cup\{\phi(u,X_u)\}`$. This is legal by construction.

Fix a public tape. Suppose the first message uses $p$ bits and the report $q$ bits. Denote the reader's functions by $`d_b(z)`$ for the at most $`2^q`$ reports $b$. This family is fixed before drawing $D$. Extend unused messages by arbitrary signs.

**Removing dependence on the coordinate.** Fix $K$. For each possible first message $c$, define

```math
s_{c,u}(j)=\mathbb E_{V,T}
   \left[V_j\,d_{B(c,(K,u,V))}\big(T\cup\{\phi(u,j)\}\big)\right].
```

For fixed $c$ these are deterministic functions of a single column value per row with range $`[-1,1]`$. The actual correlation (expected product of target and answer), averaged over $X$ at this $K$, is at most

```math
\begin{aligned}
\mathbb E_X\max_c\frac1t\sum_u s_{c,u}(X_u)
&\le \sqrt{\frac{2p\ln2}{t}}+\max_c\frac1{tm}\sum_{u,j}s_{c,u}(j)\\[0pt]
&\le \sqrt{\frac{2p\ln2}{t}}+
\mathbb E_{u,V}\max_b\frac1m\sum_j V_j
   \mathbb E_T d_b(T\cup\{\phi(u,j)\}).
\end{aligned}
\qquad (4)
```

The first inequality is [the finite choice bound](effects.md#a-bound-for-finite-choices) on the independent word entries. It charges any use of the word to select a first message, including an encoding depending on the entire placement. For the second inequality, once $`c,K,u,V`$ are fixed the report is the same for all columns and all padding samples. We can give the observer its best report at that row and table. The maximum stays outside the average over $j$ and $T$.

**Removing dependence on the report.** Average (4) over placements. At each $u$ the row is a uniform ordered sample of $m$ distinct points from the complement of $D$. Hence if $`p,q\le t/256`$, the [random row estimate](effects.md#a-random-row) gives correlation at most

```math
\sqrt{\frac{2\ln 2}{256}}+\frac3{32}+o(1)\lt\frac13
\qquad (a\text{ sufficiently large}).
\qquad (5)
```

All errors here are uniform in the maps and the fixed tape. Mixing tapes preserves (5). Pointwise error at most $1/3$ requires correlation at least $1/3$ under every input law fixed before the tape, a contradiction. Thus even a fully balanced redesign needs $`\max(p,q)\gt t/256`$ for large $a$.

By (2), $`\log_2 w=2a+\log_2 a+2`$ and $`w=4am^2`$. Consequently $`t=am=\Theta(\sqrt{w\log w})`$. Together with (3) this proves the claim.

## Controls

The [earlier dense-mask example](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/controls.md#chain-optima) has square-root balanced cost. Its reader already has the table column. Here even after fixing the observer's placement and row, its legal questions include exponentially many subsets of padding points when $D$ is large. The proof charges what survives when a reader sees the entire subset without a column identifier.

* Keep exactly (1) and change only the matched output to $`V_1`$. With the same color comparison the observer sends one bit at pointwise error at most $1/4$. The fractional weight stays $n$. This controls for the number of legal questions and for the comparison of placements.
* Restrict (1) to $`T=\varnothing`$ in the observer predicate. With the original output the observer can send just $`O(m)`$ bits. Use a public random function from $`[n]`$ to $`[8m]`$. On equal colors mark the buckets of the positive row entries in a bit vector, otherwise send zeros. On matches a negative singleton collides with a positive with probability at most $1/8$. On mismatches error requires a color collision. The supplier predicate and $w$ stay unchanged. Many simultaneous memberships in the reader's question are essential to this separation.
* On the original predicates the [deterministic mask theorem](https://github.com/amcnamara/research-complexity/blob/0d5193e125c12d110d43b73d3ddba2d9802d3a28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check/review.md#an-independent-upper-proof-by-counting-unions) would give a square-root bound for a bounded exact first cut and a one-bit exact second cut using these $n$ rectangles. Its transfer uses agreement throughout a first-message class on every shared legal continuation. A different placement in a color class may force $-1$ at a question whose matched answer is $+1$. The lower bound shows that even changing both maps cannot repair the cost at the square-root scale.

## First alphabet at the two error thresholds

At the requested error $1/3$ the first separate cut can in fact use **one** bit on this same family. Color all placements by a uniformly random balanced bipartition, allowing sizes to differ by one. Any fixed two distinct placements collide with probability strictly below $1/2$. Indeed among $N$ placements the probability is $`(N-2)/(2(N-1))`$ for even $N$ and $`(N-1)/(2N)`$ for odd $N$. Use the first decoder above, accepting a positive result only with independent probability slightly above $2/3$. The finite strict slack on mismatches makes both errors strictly below $1/3$. A sufficiently close dyadic approximation preserves the inequalities. This change concerns the separate cut. The chain upper bound can still use (3).

To see the role of the smaller error $1/4$, fix one common first cell $`\phi(1,1)=1`$, the word of ones, $`u=1`$, all table signs positive and $`z=\{1\}`$. Vary both placements among any $`N\gt24`$ with that cell, possible for large $a$. Now every pair is legal and the answer tests equality. No zero-bit first code can reach error $1/3$.

For a one-bit first code fix a tape. Let $`s_0,s_1`$ be the fractions of the $N$ equal pairs accepted in each message class, measured relative to all $N$ pairs. When placements are independent uniform, at least $`s_0^2+s_1^2\ge(s_0+s_1)^2/2`$ are accepted by crossing the accepted diagonal pairs within each class. On averaging over tapes, error at most $1/4$ would give independent acceptance at least $`(3/4)^2/2=9/32`$ by Jensen, yet at most $`1/4+3/(4N)\lt9/32`$. Thus both first bits are needed at error $1/4$. The matched $`V_1`$ control has the same restriction, so both tasks have the same separate optima at both thresholds.

# Five vertices suffice for an unbounded ordering ratio

**Candidate theorem.** Let $n\ge3$ and $C_n=2\binom n3$. On tournaments with no minimum, give a signed real measure the constraints $`|y(W)|\le1`$ for every oriented cycle of length three refined by **any** conjunction of edge literals. Even when **all** tournaments in its support have strongly connected components of size at most five, its total mass can be

```math
\Omega\big(C_n(\log n)^2\big).
```

More explicitly, for $m=2^r\ge2$ and $N=n-3\ge 2^{20m}$ we attain $C_n m^2/21$. The largest eligible power of two is greater than $(\log_2 N)/40$ for all sufficiently large $N$. Together with [the four-vertex bound](four.md), this gives a threshold of five even when the component restriction is imposed only on **negative** weights.

In the full [ordering model](../ge-order/five.md), we may add mass $n$ uniform on transitive tournaments. Each star then has mass one with nonnegative refinements. No cycle mass changes. Testing any pointwise real or integer identity against the resulting measure gives the same lower bound plus $n$ on total absolute coefficient size. There is no degree cutoff. This is a supercubic bound, still polynomial.

## 1. Uniform placements and the error for an arbitrary refinement

A *prefix* is a fixed tournament on $h+3$ vertices, all beating a transitive tail on the remaining labels. Draw a uniform bijection from the prefix and ordered tail slots to the $n$ labels. Every cycle lies in the prefix.

Fix the specified directed triangle $T$ of a consistent refinement $W$. Each cyclic triple of slots maps onto $T$ with probability $3/(n(n-1)(n-2))=1/C_n$. These events are disjoint. Conditional on any one, average uniformly over its three cyclic alignments. We will approximate its conditional refinement probability for **each** alignment. The remaining $h$ prefix slots receive a uniform injection into the $N$ outsiders. The tail gets a uniform order of the rest.

If $W$ requires an outsider to beat any vertex of $T$, approximate the probability by zero. Such a label must be selected for the prefix, so the error is at most $h/N$.

Otherwise let $G$ be the directed graph of all required comparisons between outsiders. For each outsider $x$, let $R_x$ be the set of vertices of $T$ required to beat $x$. Let $p$ be the probability that a uniform order of all $N$ outsiders respects $G$. For a subset $A$ of $T$ define

```math
a_A=\frac1N\#\{x:\text{ no edge of }G\text{ enters }x,
\ R_x\cap A=\varnothing\},\qquad z=a_T.
```

For slot $i$ let $A_i$ be the vertices of $T$ it beats. Our approximation is

```math
p\prod_{i=1}^h a_{A_i},\qquad
\text{absolute error at most }5h^2/N. \qquad (1)
```

**Proof.** Sample an independent uniform order of all outsiders and delete the selected labels to make the tail. First approximate success by the conjunction of two events. The original order must respect $G$, and every selected label must satisfy its displayed slot condition. These jointly guarantee success. Indeed no edge of $G$ enters a selected label, so no comparison between selected labels is required and every required edge incident to one points into the tail.

Conversely, if the actual refinement holds but the original order fails, fix the first failed edge by a deterministic rule on the order and $G$. At least one endpoint was selected, an event of probability at most $2h/N$ by independence. If a selected label has an incoming edge of $G$, fix one such predecessor for it in advance. Actual success requires that predecessor also to be selected. Summing over at most $N$ labels bounds this event by $h(h-1)/(N-1)$. The triangle compatibility condition is necessary exactly as stated. These two exceptions bound the loss.

Finally replace the injection by independent uniform labels. Resampling on collision costs at most $h(h-1)/(2N)$ and the independent probabilities factor. Adding the errors proves (1) for $N\ge2$, including the trivial empty prefix outside $T$. This step controls even dense outsider comparisons and arbitrary conjunctions involving many of the same labels. Simply discarding outsider comparisons without the condition on incoming edges would fail, for example when one outsider is required to beat every other outsider.

## 2. A signed five-slot combination

Use $[H]$ for the uniform placement law above. Write $H(q)$ for the five-vertex tournament given by mask $q$. Pairs are in lexicographic order on labels $0,1,2,3,4$ starting at bit zero. A set bit means the smaller label beats the larger. Let $B$ be the four-vertex tournament with mask 4 on labels $0,1,2,3$ in the same convention. Thus $H(844)$ is $B$ followed by a sink.

For a cycle in a template choose a cyclic order and encode each remaining slot by the three-bit mask of the cycle vertices it beats. The first cyclic position is the low bit. Sort the two masks, then minimize this pair over the three simultaneous rotations. The following list can be checked by reading the ten triples per row. The entries are pairs of octal digits, with multiplicities.

| Mask | Outneighbors in label order | Coefficient | Cycle profiles |
|---|---|---|---|
| 844 | `34,0,014,124,-` | $-5$ | `01 03` |
| 10 | `24,0,1,012,123` | 5 | `01 13 37` |
| 12 | `34,0,01,12,123` | $-5$ | `12 13 16 35` |
| 41 | `14,3,01,02,123` | 5 | `03 12 17 35` |
| 76 | `34,04,01,12,23` | 1 | `16 16 16 16 16` |

Write $X$ for the indicated combination of the five laws. Each has no minimum. Its signed combination has mass one. The signed profile counts cancel except for **five copies each of `17` and `37`**. Rotating both masks together preserves their averaged product in (1). The digit 7 contributes $z$. The other digits 1 and 3 are exactly the two one-slot profiles of cycles in $B$. Let $b$ be the sum of the cyclic averages of $a_A$ for these two masks. Thus $0\le b\le2$. For outgoing triangle requirements the approximation to $C_n X(W)$ is $5pbz$. The zero digit must be retained in the table since $a_{\varnothing}$ need not equal one.

## 3. Moving the common predecessor

For $j\ge3$, use $j$ initial slots consisting of a directed triangle followed by $j-3$ singletons in order. Append the four slots of $B$, then the usual transitive tail. In each ordered concatenation all earlier blocks beat all later blocks. Let $D_j$ be this law **minus** the law replacing $B$ by four transitive slots in the same positions. Both laws have no minimum. Their difference has mass zero.

The contribution in (1) from anchoring the initial triangle cancels since both prefixes have the same length and the same relations from that triangle. The only other cycles are the two in $B$, and each has $j$ preceding slots beating the entire cycle. Thus $C_n D_j(W)$ has approximation $pbz^j$. This step realizes powers starting at three. Using one or two preceding vertices instead would introduce a minimum.

## 4. A polynomial with no quadratic term

For dyadic $m$ start with $U_1(z)=z$ and set

```math
U_{2m}=4U_m(1-U_m),\qquad
P_m=U_m/(m^2 z),\qquad
Q_m=z(1-P_m)^2=\sum_{j=3}^{2m-1} c_j z^j.
```

Induction gives degree at most $m$, zero constant and linear coefficient $m^2$ for $U_m$. Thus $P_m$ is a polynomial with constant one. In particular the sum for $Q_m$ has neither linear nor quadratic term. On $[0,1]$, the recursion keeps $U_m$ in $[0,1]$ and at most $m^2 z$. Hence $0\le P_m\le1$ there, including at zero, and

```math
0\le z-Q_m(z)=z P_m(z)(2-P_m(z))\le 2/m^2.
```

For the coefficient absolute sum, $U_m$ costs at most $8^{m-1}$ by induction since $4a(1+a)\le8a^2$ for $a\ge1$. Dividing out $z$ and then $m^2$ does not increase this bound. Consequently $`\sum_j |c_j|\le(1+8^{m-1})^2\le64^m`$. The coefficients are rational with common denominator dividing $m^4$.

## 5. The same measure for every test

Set

```math
Y=X-5\sum_{j=3}^{2m-1} c_j D_j .
```

It has mass one. All support components have size at most five since each summand consists of blocks of size at most five with edges forward between blocks. For outgoing requirements the approximation to $C_nY(W)$ is $5pb(z-Q_m(z))$, bounded by $20/m^2$. For incoming requirements the approximation is zero. In both cases every term uses at most $h=2m$ special outsiders. Counting cycles with absolute template coefficients gives 70 for $X$ and four per $D_j$ before the factor $`5|c_j|`$. By (1) the total error is bounded by

```math
\frac{20m^2}{N}(70+20\cdot64^m)\le\frac{1}{m^2}.
```

Indeed $1800m^4 64^m\le 2^{20m}$ using $m\le2^m$ for $m\ge2$. Thus $y=(C_n m^2/21)Y$ has every absolute refinement sum at most one. Inconsistent literals give empty columns. This proves the claim.

A description uses $O(m)$ weighted templates, each with $O(m)$ prefix vertices, and a shared rule for the tail. Coefficients before placement have $O(m+\log n)$ bits after scaling, and averaging over $n!$ bijections only requires a further $O(n\log n)$ bits for rational entries. Expanding all placements by enumeration is factorial in $n$. This is a lower bound by an explicit signed functional, without a claim of efficient enumeration or a primal proof of the same cost.

## Comparison

The [prior block transfer](../ge-order/block.md) at `1981fcd8949e85b0d3b4e19561d25d4c64607431` preserves one fixed ratio. Here the size of each strong component stays fixed but the **position** of the four-vertex component varies with $n$. Two intervening facts are essential. The five-slot table leaves only cycles with one common predecessor, and (1) turns the position into a scalar power with uniform error. Without the matched transitive subtraction, cycles in the initial triangle would contribute as well.

[Potechin and Zhang, full version §4.2](https://arxiv.org/pdf/2205.03577v1#page=15) report a strict finite gap in the no-minimum LP at seven. [ICALP 2024, §4 question 2, Definition 30, Theorem 32](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) gives an exponential upper comparison and asks in particular for a superpolynomial lower bound. The [parallel candidate](../ge-primal/proof.md) at `bd69bae5f5b897701484e3b7e60b639450b4a55f` gives a quasipolynomial upper comparison. None of these is a premise of this lower bound. Neither a superpolynomial gap nor an unrestricted upper bound follows. Independent review and priority remain open.

**Arithmetic replay.** Run `python3 -B` on [profiles.py](profiles.py). It counts all three cyclic alignments separately, including zero masks, checks the signed identity and the first nine shifts, and tests polynomial coefficients and rational values through $m=64$. The general argument for every shift and every refinement is the hand proof above.

# A comparison at inverse linear advantage

For every fixed $`\kappa\gt0`$, a universal polynomial **mean** price for simultaneous triples at success

```math
p\ge\frac12+\frac{84+\kappa}{N}
\qquad (10)
```

for all sufficiently large $N$ is equivalent to exact polynomial deletion. This strengthens [the sufficient condition (4)](transfer.md). The [unconditional guarantee (1)](ordered.md) has smaller order. No claim of an optimal threshold is needed.

## Line triples and shared markers

Take $`R=\mathbb F_3^s`$ with $`M=3^s`$ tag positions. Use only affine lines as triples in the extraction. For the classical design see for example [Tomar, §2.3, the 27 point case](https://arxiv.org/pdf/2611.00389v1#page=4). Here are all properties needed in arbitrary dimension. Distinct points $i,j$ have a unique third point $`-i-j`$, distinct from both. All three pairs have the same direction $`\{i-j,j-i\}`$. Write $`c(e)`$ for the direction of a line or pair. There are $`r=(M-1)/2`$ directions. Through each point there is one line in each direction, with the remaining pairs forming a perfect matching of the other points.

Retain the seed, guard and output in [equation (5)](transfer.md#one-larger-source), changing the controls. For each point use three bits $`v_i,p_i,q_i`$, and for each direction use **one** bit $`w_c`$ shared between the two controls. The raw length is $`N=n+3M+r=n+(7M-1)/2`$. Use all unordered pairs $`a=\{i,j\}`$ in

```math
\begin{aligned}
K&=\bigvee_a(v_i\land v_j\land p_i\land p_j\land w_{c(a)}),\\[0pt]
L&=\bigwedge_a(v_i\lor v_j\lor q_i\lor q_j\lor w_{c(a)}).
\end{aligned}
```

Each five-input term takes four gates and each aggregation takes one less than the number of terms. Hence the full source costs at most $`2B+10\binom M2+6`$ binary gates and one NOT. The line incidence and direction choices specify wiring. The output remains increasing even at words that encode no chosen line.

As before, a subset specifies the bits set to one, with complements in the corresponding universe. The data go through unchanged. Let $`X\cap e=C\cap d=\varnothing`$ for lines $e,d$. Use the following projections with no restriction on the sizes of $X,C$.

| Projection | $v$ | $p$ | $q$ | $w$ |
|---|---|---|---|---|
| $`\lambda(X,e)`$ | $X$ | $e$ | $`\overline{X\cup e}`$ | $`\{c(e)\}`$ |
| $`\mu(C,d)`$ | $`\bar C`$ | $`C\cup d`$ | $`\bar d`$ | $`\overline{\{c(d)\}}`$ |

* At the first word no point has both $v,p$ on. Only a pair in $e$ could falsify an $L$ clause before checking its direction, which is on. Any two insertions in $e$ make $K$ true.
* At the second word every absent point has $q$ on. Only a pair in $d$ could activate a $K$ term before checking its direction, which is off. Any two deletions in $d$ make $L$ false.

Thus each word starts with $`K=0,L=1`$ and preserves every seed pivot and its guard. Two changes of the indicated sign force the opposite guard on the corresponding test. When $`X,C`$ are disjoint, $`e=\{i\}\cup a`$, $`d=\{i\}\cup b`$ with $`i\notin X\cup C`$, $`a\subseteq C`$, $`b\subseteq X`$, we have

```math
\lambda(X,e)\le\mu(C,d).
```

Indeed $`X\subseteq\bar C`$, $`e\subseteq C\cup d`$, $`d\subseteq X\cup e`$ and these two lines through $i$ have distinct directions. This last fact orders the single shared direction vector.

## Counting without assuming a uniform conditional line

Draw a uniform line $E$, then split each remaining point independently and fairly into $X$ or $C$. Fix the data and one positive vector. Use the same majorities $U,W$ and two graphs as in [the overlap proof](transfer.md#two-majorities-and-the-overlap-count), allowing only pairs that complete a line through the fixed endpoint $i$. The order proved above again forbids a first marked edge inside $C$ and a second marked edge inside $X$ simultaneously. If both majorities hold, some common endpoint has $`E\setminus\{i\}`$ marked in both graphs. In at least one it meets every marked edge, since any disjoint edge there lies entirely in the opposite part. Each graph is a matching, so for each fixed conditioning side there is at most **one** such edge.

To price this event choose $i$ uniformly in $E$. Conditional on $i$ there are $`r2^{M-3}`$ equally likely choices of line and split. For each fixed $X$ there is at most one first-graph event, as the edge fixes $E$ and hence $C$. There are at most $`2^{M-1}`$ possible sets $X$. This gives probability at most $`4/r`$. Counting instead by $C$ gives the same estimate for the other graph. Multiplying the sum by three to cover a common endpoint anywhere gives

```math
\Pr[U=W=1]\le 24/r.
```

Drawing the vector independently and using a fair choice between the two positive majorities $U$ and $`1-W`$ therefore predicts the seed answer at each pivot with probability at least

```math
p-12/r=p-\frac{24}{M-1}.
\qquad (11)
```

Take $M$ the least power of three at least $`(n+B+2)^2`$. Then $`24N/(M-1)\to84`$. Under (10) the advantage is at least $`\gamma=\kappa/(2N)`$ eventually. Every projection uses only constants and wires. With $u$ the mean vector size, [the amplification and full price (8)](transfer.md#predicting-on-the-seed) apply verbatim with $`J=\lceil(n+1)/\gamma^2\rceil`$. This yields a polynomial bound since $N$ and the lifted price are polynomial in $`n+B+1`$. Conversely broadcast a positive circuit for the seed answer, which gives perfect success by [the pivot argument](ordered.md) since the only changes at guard zero are deletions and the only changes at guard one are insertions.

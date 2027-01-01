# A sharp cost to remove overlap on a binary section

**Supervisor test · 1 January 2027 UTC · [construct and signed](../../../../../OBLIGATIONS.md).** The [first edge example](2027-01-01-edges.md) protected shortest lists within an additive $o(u)$ allowance. A decoder could remove its special obstruction by spending $O(u)$ more reads. Can the price be a positive fraction of the **entire** bill even when the full-grid cost has the best rate available? Yes, for grouping actual active labels. Here the extra cost on the section is asymptotically **two readings per edge**, with the edges taking a prescribed constant share of the budget. The proof permits arbitrary real redecoding of this dictionary. The result is a limit on one route to a lower bound. The unrestricted lower milestone is open.

## Statement

Take any sequence of [full-grid schemes](../../../SPRINT.md) of order $n$ with $`t=o(n^2/\log n)`$ worst distinct reads. Such schemes exist by [BUILD and its review](../tickets/ql-check-build/review.md). Fix any constant $`A\ge1`$. At every sufficiently large $u=4n$ in the sequence we construct one dictionary with at most $`u^3`$ fixed scalar products on arbitrary real matrices $W$ of order $u$. It recovers $`W^\top a`$ exactly on **every** $`a\in\{0,\ldots,u^4-1\}^u`$ using one list chosen from the request alone for all outputs. Its worst cost is at most $`4M+96t`$, where $`M\sim At`$. There is no restriction on cancellation, coefficients or addresses.

Test this dictionary on the binary section from the first example,

```math
 a(x)_0=1,\qquad a(x)_i=(1+x_0x_i)/2\quad(1\le i\lt u),\qquad
 x\in\{-1,1\}^u .
```

The minimum number $`m_*(x)`$ of distinct readings on this dictionary at that request lies in $`[M,M+32t]`$. Take any exact real linear decoders there with costs $m(x)$. Even dependence on the choice of sign representative is allowed in the lower test. Let $p$ be a law on signs and $U$ uniform. Write $`H=D_{\rm KL}(p\Vert U)`$ with natural logs.

Use the following restriction of [BUILD's joint estimate (2)](../tickets/ql-build-symbols/joint.md#a-bound-for-any-regrouping). Take finitely many positive-mass events $S_i$, each recording a fixed set of active reading labels. At every word of positive probability the events containing it partition the active labels. A label is active if its vector coefficient is nonzero. One can record just the designated edge labels and ignore all other ones. On each event let $d_i$ be at least the span dimension of its recorded coefficient functions restricted to that event, counting vector functions jointly. Set

```math
 \begin{aligned}
 p_i&=p(S_i),\quad H_i=D_{\rm KL}(p(\cdot\mid S_i)\Vert U),\\[0pt]
 B&=\sum_i d_i p_i(H_i+1),\quad C=\sum_i d_i c_i,\\[0pt]
 p(S_i\cap S_j)&\le c_i p_j+c_j p_i\quad(i\ne j),\qquad c_i\ge0 .
 \end{aligned}
```

Put $`q=\Theta(\sqrt{u^3/M})`$ as specified below. The following implication holds with $Q=q$ for $p=U$, and with $`Q=q^\alpha`$ for any fixed $`0\lt\alpha\lt1`$ if $H=o(u)$.

```math
 \boxed{\quad B=o(u^2),\quad C=o(MQ)
        \quad\Longrightarrow\quad
        \mathbb E_p[m-m_*]\ge(2-o(1))M .\quad}                   \qquad (1)
```

**Sharpness on the edge labels.** Under $U$ the shortest lists admit $`B=O(M\log u)`$ and $C=O(Mq)$ there. A different decoder on this very store incurs excess at most $`(2+o(1))M`$ at **every** word, with $`B=O(M\log u)`$ and $C=O(M)$ there. Both upper comparisons concern only the edge labels. They make no assertion about the cost of grouping the remaining functions.

Consequently for each fixed $`1\le c\lt3`$ we may choose $A$ large enough that even $`m(x)\le c\max_y m_*(y)`$ everywhere on the section forces $`C=\Omega(MQ)`$ when $B=o(u^2)$. Indeed $`c(1+32/A)\lt3`$ suffices, and a vanishing ratio on a subsequence would contradict (1). This also applies to the corresponding mean budget. The comparison is with the section optimum of a fixed store. A worst budget over the **full grid** can allow much more on this section.

## 1. A graph with many edges and few internal edges on small sets

Counting just the dimension of one nonzero answer gives $t\ge n$. Use

```math
 \begin{aligned}
 r&=\left\lfloor\tfrac12\log_2\!\left(\frac{u^3}{At}\right)\right\rfloor-2,
 &q&=2^{r-1},\\[0pt]
 N&=\lfloor(u-1)/r\rfloor,\qquad D=\lceil At/N\rceil,
 &M&=ND .
 \end{aligned}
```

Thus $`r=\Theta(\log u)`$, $r\ge3$ eventually, $`N\log q\sim u\log 2`$, $`D\to\infty`$, $D=o(u)$ and $M\sim At$. Take a directed multigraph on $N$ vertices consisting of $D$ permutations. There are $M$ edges. Loops are allowed. For every vertex set $J$ require

```math
     Y_J=\#\{\text{edges internal to }J\}
               \le 2(|J|/N)^2 M+2N .                             \qquad (2)
```

For independent uniform permutations, the probability that any $k$ specified members of $J$ map back into $J$ in one permutation is at most $`(|J|/N)^k`$ by sampling without replacement. Expanding the product of one plus each hit indicator gives $`\mathbb E2^{Y_J}\le(1+|J|/N)^{D|J|}\le\exp((|J|/N)^2 M)`$. The probability of violating (2) is at most $`4^{-N}`$ since $`2\log 2\gt1`$. A union bound proves existence.

In any partition into parts of size at most $`\lambda N`$, $`0\lt\lambda\lt1/2`$ fixed, there are at most

```math
                  4\lambda M+2N(1+1/\lambda)                     \qquad (3)
```

internal edges in total. Concatenate whole parts until reaching size $`\lambda N`$, repeat and keep a possible final smaller batch. Each batch has size at most $`2\lambda N`$. Sum (2) using the sum of squared size fractions at most $`2\lambda`$. In particular loops account for $o(M)$ by taking singleton parts and then sending $`\lambda`$ to zero.

## 2. One dictionary, including the rest of the grid

Let $`(Lx)_0=x_0`$, $`(Lx)_i=(x_0+x_i)/2`$ for positive $i$. With $`Y=L^\top W`$ the requested answer is $`Y^\top L^{-1}a`$. On the section $`L^{-1}a(x)=x_0x`$. Multiplying all answer coefficients by $x_0$ gives the full sign target on $Y$, preserving every activity and every restricted function rank.

Give the vertices disjoint blocks of $r$ indices among the positive input positions. Give each edge $e$ a fixed output vector $y_e$ such that **any** at most $u$ vectors are independent, for example Vandermonde columns on distinct real nodes. In each row of $Y$ belonging to vertex $v$, expand its output vector in a basis containing all the incident $y_e$. There are at most $2D\le u$ of them, counting a loop once. The coefficients along these directions are the edge data. Each edge has its own $2r$ independent scalar variables, or $r$ for a loop. The remaining coefficients in all rows specify a residual matrix $Y_R$, with the edge coordinates zeroed. These changes are invertible on the data. Therefore separate edge coordinates can be varied independently even though different rows may use different bases.

* For each edge store the scalar products of its own data with all sign patterns on its positions, one per antipodal pair, normalized to start positive. Call these the edge labels. On the section one such reading times a signed $y_e$ suffices. The normalized pattern fixes each endpoint's block modulo a global sign on that block. There are $q$ possible letters per vertex in this latter convention.
* For $Y_R$ store a copy of the starting bank on each of the sixteen tiles of side $n$. Complementary binary requests on each tile suffice on the section. Write $R(x)\le32t$ for the minimum cost there using just these readings for the residual answer.
* Include another tiled bank for **all** of $Y$, with masks as follows. Set $`k=4M+32t`$. Choose $k$ scalar forms on $Y$ independent modulo the sum of the demand space at any one request and the span of any at most $k$ unmasked labels from all three families. In this test use the intended forms of the last bank before masking. These sums have dimension at most $u+k$ and $u+2k\le u^2$ eventually. Each condition is attainable on its own by extending a basis. The simultaneous choice follows by avoiding the zero set of a finite product of nonzero minors. To each label of the last bank add a linear combination of these forms. Also include $k$ pure combinations with zero signal. Use distinct Vandermonde columns of height $k$ for all combinations, so any at most $k$ of them are independent.

The budget is

```math
       32n^3+M 2^{2r-1}+k\le u^3
```

for large $u$, by the choices of $r,M$ and $k=o(u^2)$. All labels are fixed real scalar products with $W$. For general grid requests the coordinates of $`L^{-1}a`$ are $a_0$ and $2a_i-a_0$, with absolute value below $`2u^4\lt n^8`$. Split positive and negative parts into two base-$`n^4`$ digits each. Four calls per tile on the last bank and the $k$ pure combinations to remove all masks cost at most $`64t+k`$. Each output is recovered from this common union.

On a list of size at most $k$, every coefficient of the masked bank and pure combinations must vanish. For each scalar output the combined mask lies in the sum used in choosing the forms. First their independence there, then independence of the selected Vandermonde columns forces all those coefficients to be zero. Thus on the section

```math
                 m_*(x)=R(x)+M .
```

Indeed this many direct readings suffice, and on shorter lists the residual and each edge must be served separately by independence of their variables.

On a list of length at most $k$ each edge has either one active label or at least three. Two distinct normalized patterns agree at one position and differ at another. For a combination giving a sign pattern we need $`(a+b)^2=(a-b)^2=1`$, so $ab=0$. The two patterns are linearly independent. Thus vector coefficients giving the required output along $y_e$ would be the same scalar combination times $y_e$, with one coefficient zero. For a sole active label the required sign pattern fixes its identity and its coefficient is $`\pm y_e`$.

Write $Z(x)$ for the number of edges served by one active label on lists of length at most $k$. Set $Z=0$ on longer lists. Everywhere

```math
                    m(x)-m_*(x)\ge 2(M-Z(x)).                      \qquad (4)
```

For long lists this follows from $`k\ge m_*+2M`$. Extra unused readings only increase the left side.

## 3. Small charges force few sole readings

Suppose (1) fails along a subsequence with a fixed positive saving over its asserted price. Then $`\mathbb E m\le 3M+32t=O(M)`$ and by (4) we need $`\mathbb E Z=\Omega(M)`$. We will get $`\mathbb E Z=o(M)`$ instead.

Fix a small constant $`\eta\in(0,1)`$. In event $i$ retain as reliable each recorded edge label whose conditional probability of being a sole reading counted by $Z$ is at least $`\eta`$. Discard from the count of sole occurrences those with unreliable labels. Their expected number is at most $`\eta\mathbb E m`$ by the partition rule. Write $t_i$ for the number of reliable labels in the event and $v_i$ for the number of vertices they touch. Then

```math
 d_i\ge\min(u,\eta t_i),\qquad
 2D v_i\ge\eta t_i,\qquad
 H_i\ge v_i(\eta\log q-\log 2).                                   \qquad (5)
```

At some word of the event there are at least $`\eta t_i`$ simultaneous sole readings with distinct edges. Evaluation gives the first bound by independence up to $u$ output directions, and counting incidences gives the second. For each touched vertex a specific letter has conditional probability at least $`\eta`$. Its entropy is at most $`\log 2+(1-\eta)\log q`$ by separating that letter. The letters are independent uniform under $U$. Taking marginals and using entropy subadditivity gives the last bound, even if different labels predict different letters.

First discard all events with $t_i\gt u$. For large $u$, (5) gives

```math
      d_i H_i\ge \frac{\eta^3 u\log q}{4D}\,t_i .
```

Since $`u\log q/D\sim(\log 2)u^2/M`$, their total $`\sum p_i t_i`$ is $o(M)$ by the bound on $B$. For the remaining events $`d_i\ge\eta t_i`$. Discard also those with $`v_i\ge\lambda N`$ for fixed $`0\lt\lambda\lt1/2`$. These have $`H_i\ge\lambda N\eta(\log q)/2`$, and again their total expected count is $o(M)$. This is the step needed when there are many more edges than output coordinates.

Call a realized vertex letter light if its marginal probability under $p$ is at most $1/Q$. All letters are light for $U$. In the reweighted case there are at most $Q$ heavy letters at each vertex. If $h_v$ is the probability of seeing such a letter, the same entropy argument gives

```math
                H\ge\sum_v h_v(1-\alpha)\log q-N\log 2 .
```

Thus $`\sum_v h_v=o(N)`$. Discarding edges at nonlight vertices loses $o(M)$ in expectation since the maximum incidence count is $2D$.

At each vertex count unordered pairs of remaining sole edges assigned to different events. Let $X$ be their sum over vertices. Fix a vertex, an incident edge and a light value of that vertex letter. Form the list of remaining events with a reliable label on this edge predicting this value. The sum of the probabilities of these events is at most $`1/(\eta Q)`$. In each such event at least fraction $`\eta`$ gives a sole occurrence with this letter, and those occurrences across events are disjoint. For two distinct incident edges sum the pair inequalities over the two lists, excluding the diagonal of equal events. The probability of crossing at this letter is at most the sum of charges $c_i$ on both lists divided by $`\eta Q`$. A reliable label fixes at most two endpoint letters with at most $2D$ incident choices each. Hence

```math
      \mathbb E X\le\frac{4D}{\eta Q}\sum_{\rm remaining} t_i c_i
           \le\frac{4D C}{\eta^2 Q}=o(DM).                         \qquad (6)
```

At each vertex keep the largest group with one event, making these choices before removing any more edges. Keep an edge only if it survives at every endpoint. If $m$ incidences have group sizes $w_j$ with maximum $a$, the local crossing count $x'$ satisfies

```math
           2x'=m^2-\sum_j w_j^2\ge m(m-a)\ge(m-a)^2 .
```

Cauchy–Schwarz, also over the word law, bounds the expected further loss by $`\sqrt{2N\mathbb E X}=o(M)`$. Each connected component left after forgetting orientations uses just one event, hence has at most $`\lambda N`$ vertices, including isolated vertices for large $N$. By (3),

```math
       \mathbb E Z\le\eta\mathbb E m+4\lambda M+o(M).
```

Take the upper limit after division by $M$, then let both fixed constants decrease to zero. This contradicts the required positive fraction and proves (1).

## 4. Attaining the threshold on the special labels

On a shortest policy group all edges with the same unordered endpoint pair together and record the joint pattern modulo simultaneous negation. Use a fixed endpoint order and reverse it back for a reversed edge. A loop records one normalized block. Under $U$ these events have conditional entropy deficit at most $`2r\log 2`$. Events on disjoint pairs are independent. Events on different pairs sharing a vertex have joint mass at most $q$ times the product of their masses. Indeed, conditional on the full block at that vertex the other blocks are independent, and each event's conditional probability is constant on its prescribed antipodal letter and zero elsewhere. Distinct events for one pair are disjoint. Use $`c_i=q p_i/2`$ and $d_i$ equal to the number of edges in the group. This proves the claimed upper charges.

For the new policy, at each vertex use its **oriented** block $z$ of signs $x_0x_i$ from the actual binary request. For each nonloop edge give its two endpoints fixed reference strings $a,b$. For blocks $z,w$ use the signed identity

```math
                 (z,w)=(z,b)+(a,w)-(a,b).
```

Normalize each reading up to sign, correcting its coefficient. When $`z=\pm a`$ the first reading would use the constant label. Replace it by

```math
              (z^{1},b)+(z^{2},b)-(z^{12},b),
```

where the superscripts flip the first, second or both positions. Use the analogous correction at $`w=\pm b`$. Each replacement is exact. Since $r\ge3$, each changed block is outside its reference pair. Within a corrected term the three labels are distinct since the other block is fixed. The two sides and the constant term are also disjoint as labels. Keep one original reading on loops.

Cycle through the $q$ antipodal letters as references for the nonloop incidences separately at each vertex. At every word at most $`2M/q+N`$ incidences are exceptional. The edge cost is at most $`3M+4M/q+2N=3M+o(M)`$. Keep the residual on its shortest policy.

Use one constant event for the constant labels. Group the remaining edge readings by vertex and its oriented string. These events specify their actual labels, are disjoint at a given vertex and independent across vertices under $U$. Use $`c_i=p_i/2`$ and $d_i$ the number of labels recorded. The charged dimension in expectation is at most $`3M+o(M)`$ and $`H_i\le r\log 2`$. This proves the escape with the asserted $B,C$.

## What to retire

For a full list of mean length $s=O(M)$, the proposed simultaneous charges $`B=O(s\log u)`$ and $C=O(s)$ would meet (1). This blocks deriving them universally by grouping actual labels on nearly shortest policies, even with arbitrary splitting of their occurrences and low-deficit reweighting. A hypothetical $`o(n^{3/2})`$ grid scheme would still have that order after this construction. Neither that hypothesis nor a new lower bound follows. The obstruction remains for invertible mixing of outputs or rebasing the restricted functions within a recorded group, since their ranks are preserved. A change of measurement basis can replace each edge table by coordinate readings and redundant columns. As with the explicit [sign blocks](../tickets/ql-check/review.md), this changes the activity. Under the more general joint inequality the edge part can also be paid for by at most $`2rM=o(u^2)`$ extra functions. Any continuation needs to handle that freedom, unrestricted linear regrouping or redesign.

**Attribution and scope.** [SPAN's relative allowance](../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-span/relative.md) uses generic masks and graph colors for a different overlap of containing spaces on the full grid. [METRIC](../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-metric/forced.md) also uses finite avoidance for mask independence. [VECTOR](../tickets/ql-vector/grid.md) separates data with changing output bases. [ESCAPE](../tickets/ql-escape/anchors.md) tests alternatives on a fixed sign store. This argument combines those devices with the earlier edge test to price BUILD's event charges on a binary section. It needs no external research theorem. The grid rate comparison uses the checked BUILD result. No priority claim or independent verdict on this deduction.

**Verification.** [ReadingThreshold.lean](ReadingThreshold.lean) proves five conditional steps over the reals at trust zero. They cover the two-pattern equation, the bound for large events in (5), plurality loss, averaging (4) and the signed flip correction. [Exact tests](check_threshold.py) check 557,760 two-column cases, 1,344 ordered block pairs, 276,480 coefficient entries on a graph with twelve edges and ten outputs, the two joint probability ratios, 162 mask sublists, 87,381 plurality cases, 150 permutation moments and 54 size choices. At width two a double flip would return the same antipodal letter. Repeating a mask permits an unintended two-read cancellation. The asymptotic graph, generic independence, entropy argument, grouping and general cost proof are by hand.

```sh
R=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/reports
python3 -B "$R/check_threshold.py"
node graph/github_math.cjs "$R/2027-01-01-threshold.md"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$R/ReadingThreshold.lean")
```

# A real test on all local failures

On [the logical words](balances.md) put $`D=N/4`$ and $`\delta=2^{1-m}`$. For a set $T$ of logical coordinates let $`\chi_T(z)=(-1)^{\sum_{j\in T}z_j}`$. Denote by $a$ the zero-one predicate of **any** one answer. There is a real linear functional $Q$ on Boolean polynomials through degree $D$ such that

```math
\begin{aligned}
 Q(1)&=1,\\[0pt]
 |Q(\chi_T)|&\le N^{2t} &&(t=|T|\le D),\\[0pt]
 |Q(a\chi_T)|&\le 8N^{2(t+3)}\delta &&(t+3\le D).
\end{aligned}
\qquad (7)
```

Only the left terminals in the last graph of block I can require the last nonzero bound. The test is signed. We need no positivity on squares. All internal formulas below are defined up to degree $`D+1`$ before restricting to $D$. The extra degree allows multiplication by one linear error. A small residual is necessary because the short integer identity (3) would contradict exact annihilation.

The guiding idea is to let the intermediate layer sizes be formally fractional so that all but one balance hold exactly. [Raghavendra and Weitz, v1, §5.2](https://arxiv.org/pdf/1702.05139v1#page=11) use shifted cardinalities and a product of knapsack functionals in a sum-of-squares bit complexity construction. Here the underlying recurrence is linear. We enforce it with binary edge and prefix tests of width at most three and will control the error against arbitrary communication rectangles.

**Earlier in this run.** [UNARY's count chains](../ge-unary-diagonal/core.md) at `604a353e62029a5818e4719f4b43290ac5fbd43d` already use the halving recurrence, shared flags, conditional matching moments and the uncovered-port calculation (their (5)). That proof uses cut bits, a separate terminal link and a restriction for its proof-size comparison. We need a quantitative response bound for the single grouped gate label on arbitrary two-party rectangles. We keep the fractional counts within the pool range, use actual edge bits and absorb the terminal condition into the last matching. This allows the spectral estimate with $`m=Nr`$ in [the communication argument](rectangles.md).

## Formal counts on shared activity bits

Assign layer $i$ the formal count

```math
 c_i=N+2^{-i}\quad(0\le i\lt m),\qquad c_m=N .
```

For a squarefree product $H$ of activity bits let $h_i$ count its distinct bits in intermediate layer $i$. Set

```math
 A(H)=\prod_{i=1}^{m-1}\frac{(c_i)_{\underline{h_i}}}{(2N)_{\underline{h_i}}},\qquad
 (c)_{\underline h}=\prod_{j=0}^{h-1}(c-j).
```

Use constants for permanently active sites. Extend by linearity after Boolean reduction. Through $N$ distinct bits per layer the values on monomials lie in $[0,1]$. For $`h_i\lt N`$, summing the product with each activity in the layer gives exactly $`c_i A(H)`$. The $h_i$ already present contribute $A(H)$ each. Every other bit contributes $`(c_i-h_i)A(H)/(2N-h_i)`$.

For graph $i$ write $`S_i=N+c_i`$ and $`R_i=2c_{i+1}`$ for its formal side counts. Summing over all sites on either side multiplies $A(H)$ by the respective count. **Both copies** on the right contribute to this sum, even if the underlying bit already occurs in $H$. This calculation does not introduce independent variables for copies.

## Matching moments conditional on activity

First work without internal prefixes. For a squarefree monomial $M$ in flags and edges of block I, return zero if it contains two different edges meeting at the same site of the same graph. Otherwise let $j_i$ count its edges in graph $i$. Let $H$ be the union product of the flags of $M$ and the activity bits at all its edge endpoints, identifying repeated flags even across graphs. Define

```math
 Q_1(M)=W A(H),\qquad W=\prod_{i=0}^{m-1}(S_i)_{\underline{j_i}}^{-1}.
\qquad (8)
```

All these monomial values through degree $D$ lie in $[0,1]$, since at most $2D$ activity bits occur and each denominator factor is at least one. For a site $v$ let $f_v$ denote its activity bit or one. We claim for $`\deg M\lt D`$

```math
 \left|Q_1\left(\left(f_v-\sum_{e\ni v}e\right)M\right)\right|\le\delta .
\qquad (9)
```

A collision in $M$ persists in every term. If $M$ already covers $v$, multiplying by $f_v$ does not change (8). Just the covering edge survives in the incident sum, giving the same value.

For an uncovered $v$ in graph $i$, write $`j=j_i`$, and let $U$ be the set of $j$ used opposite sites in that graph. Adding the edge to a fresh opposite site $u$ has value $`W A(Hf_v f_u)/(S_i-j)`$. Summing over fresh sites can be done by subtracting the $j$ used sites from the sum over the entire opposite side. Each used site contributes $`A(Hf_v)`$ before the common factor, because its flag is already present. No other exclusions are needed. In particular a fresh copy whose flag occurs elsewhere may still be matched. The count rule applies since $`Hf_v`$ uses at most $`2(D-1)+1\lt N`$ bits. With $C$ the formal opposite count, the signed residual is exactly

```math
 W A(Hf_v)\left(1-\frac{C-j}{S_i-j}\right)
 =W A(Hf_v)\frac{S_i-C}{S_i-j}.
\qquad (10)
```

On the right $C=S_i$. On the left $C=R_i$, equal to $`S_i`$ except at $i=m-1$, where $`S_i-R_i=2^{1-m}`$. This proves (9), including arbitrary multipliers using other layers. The construction uses the actual denominator of each graph throughout. Averaging independently over the two copies of a flag would spoil (10).

## Prefixes and the independent blocks

In block I substitute the sum of incident edges through a position for its internal prefix. In block II do the same, including the free column terminal, with the row terminal still fixed to one. For block II use zero for edge collisions and $`1/(N)_{\underline j}`$ for a matching of size $j$. This makes the analogue of (9) exactly zero at row terminals. An uncovered row has $N-j$ extensions and a covered one has its covering edge. No coverage requirement is imposed at a column.

Perform substitutions on squarefree monomials. Modulo edge Booleanity, a substituted prefix square minus itself is a sum of collision monomials. These vanish even after multiplication by other bits in budget. Thus one may also substitute before reducing repeated prefixes in any product within the raw degree budget. More formally, work in the edge and flag algebra modulo Booleanity and collision monomials. The substituted prefixes are idempotents there, and (8) vanishes on all the discarded monomials. Each gate expression $g_j$ from (2) becomes zero or a terminal expression from (9). This includes all assignments with multiple simultaneous prefix errors in the eventual failure predicate.

In block III assign a squarefree monomial value one if its set of intervals is reachable from the empty set by reversible pebbling with fewer than $N$ pebbles throughout, and zero otherwise. A move toggles an interval with both its immediate predecessors present, with no conditions for singletons. This uses [de Rezende et al., v1, Lemma 4.2](https://arxiv.org/pdf/2001.02144v1#page=13). For a violated implication the two monomials differing by the toggled interval have equal values, even after multiplying by any other monomial within budget, so their difference is killed. A negative apex violation requires a pebble on the full interval.

For completeness, the apex is unreachable in this budget. At the first time all singleton-to-apex paths are blocked, a singleton must have been added, since a placement above a singleton needs its predecessors already occupied. Choose a previously free path from that singleton. In order along it each other index $j$ joins the growing interval. Starting at $[j,j]$, grow toward the opposite endpoint of its joining interval and follow the free suffix. There must be a pebble strictly before joining. Each such initial segment contains its new index and excludes every later entrant. These segments are disjoint, so together with the new singleton they require $N$ pebbles. This is the [earlier path argument](../ge-lift-acyclic/fields.md) at `018a6d196205662a8ba51484f867a991abc176e5`.

## Character and error bounds

Multiply the three values on monomials separated by block and extend linearly. This product of linear tests uses disjoint logical blocks, as in [Hubáček, Khaniki and Thapen, ITCS 2024, Theorem 18](https://doi.org/10.4230/LIPIcs.ITCS.2024.63). Constants have value one. Before prefix substitution each sign is $1-2z_j$. After substitution it has coefficient mass at most $`1+8N\le N^2`$ since a site has at most $4N$ incident bits. Absolute coefficient mass is submultiplicative and every remaining monomial has value at most one in absolute value. This proves the character bound.

For a failed gate use the **whole** indicator $`a=g_j b`$, where $b$ equals the reciprocal of the error on bad patterns and zero on good ones. It is bounded by one on at most three bits, so its Walsh expansion has at most eight coefficients, all of magnitude at most one. In a term of $`b\chi_T`$ the sign support has size at most $t+3$. After substitution the coefficient mass is at most $`N^{2(t+3)}`$. To apply (9) termwise at the boundary we need room for one more edge. This is the purpose of the extra degree in the internal calculation. The preceding estimates for (8)–(10) still apply to multipliers of degree at most $D$, since $`2D+2\le N`$, $`2D+1\lt N`$ and $`D+1\lt N`$. The raw product with $g_j$ is now within budget and agrees after Boolean reduction with $`a\chi_T`$, whose degree is at most $t+3$. Thus (9) gives the final bound in (7). For a pyramid label the exact toggle or apex argument already gives zero. All bounds concern the same test $Q$ on the original answer names.

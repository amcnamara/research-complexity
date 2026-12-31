# The first missing translation as tag prices fade

**Every eligible price with zero tag prices defeats the fixed control.** There is also a path to such a price on which the first failure is a strict face inclusion with the right scalar value. The same $k$ words win throughout.

This tests only the literal readout, Boolean operations, filling, feature clipping and final maximum in [section 3 of the published control](https://github.com/amcnamara/research-complexity/blob/838e8edcaf69575fd5b0c04c9acc4dd84edf111e/programs/geometric-complexity/sprints/universal-winner-sets/TRANSFER.md#3-a-cheap-pair-that-passes-every-canonical-test). Write $`F=h_R-h_Q`$ for that graph's value, $`A=R^w`$ and $`B=U_n^w+Q^w`$. Use $`n\ge2`$, $`r=\lfloor\log_2 n\rfloor`$, $`d=n-r\ge1`$ and $`k=2^r\ge2`$. We allow every tie of both support terms, including ties invisible in their difference. The argument uses the published support interpretation. The signed-pair identities preserve the difference gate by gate, and sums and maxima of supports are supports of Minkowski sums and convex hulls of unions, respectively. No particular lift or routing of a tie is needed.

We use two tests. Distinct values of $F$ and $`h_{U_n}`$ put $A$ and $B$ on disjoint parallel support planes, so both inclusions fail. When the values agree, in any direction $v$,

```math
 h_A(v)-h_B(v)=(F-h_{U_n})'(w;v).
```

For each polytope the right derivative comes from the largest slope among **all** currently winning vertices, since the vertex list is finite. Thus a nonpositive difference in every direction gives $`A\subseteq B`$ by separation, and equality in every direction gives both inclusions. There is no assumption of correctness at perturbed prices.

## With tags silent

Write $`T=\lVert w\rVert_\infty`$. Eligibility rules out $T=0$ since $`2^n\gt k`$. At tag price $z=0$ the published readout

```math
 m_T(z)=\min(T,\max(0,2T+4z))
```

is $T$ even for an unused tag. This is the first failed premise. In fact it is $T$ throughout the open region where every tag price exceeds $`-T/4`$. Every bucket is marked occupied, every candidate is the all-ones word $e$, and every indicator check passes. No invalid entry or choice of fallback occurs. All entries tie. The final clip pays the actual price for precisely the features of $e$, even if some prices attain $`\pm T`$. Therefore $`F(w')=\langle w',f(e)\rangle`$ on a neighborhood in **all** coordinates. Taking derivatives of $`h_R=h_Q+F`$ gives

```math
 A=f(e)+Q^w.
```

* If $e$ loses, $`F(w)\lt h_{U_n}(w)`$. In particular price each of the first $d$ singles at $-1$ and everything else at zero. Exactly $`S=\{0\}^d\times\{0,1\}^r`$ wins. The values are $-d$ and zero. Every point of $A$ is extra and every point of $B$ is missing. Already $n=2$ works.
* If $e$ wins, $`A\subseteq B`$ and the value agrees. Take any other winner $x$, a bit $j$ with $`x_j=0`$ and a point $`q_*\in Q^w`$ minimizing single coordinate $j$. Then $`f(x)+q_*`$ belongs to $B$ and its coordinate is one below the minimum on $A$. Thus $`B\not\subseteq A`$. Pricing the first $d$ singles at $+1$ and everything else at zero gives this case with exactly $k$ winners.

## A path with an exact first failure

“First” here refers to decreasing $t$ from one to zero. It does not specify an order on all prices. Use the same zero-prefix set $S$ above. Let $P$ be the first $d$ singles, $M$ the unused tag coordinates of $S$ and $J$ every remaining coordinate. Each member has a private indicator, and each outsider hits $M$. Indeed two distinct words collide at fewer than $n$ of the $`n^2+1`$ primes, since their nonzero integer difference has magnitude below $`2^n`$. At most $n$ other words together cannot block every prime.

We make every coordinate strictly negative at the transition so that no falsely active feature can increase a score there. Write $`D=D_n`$, $`\epsilon=1/(32D)`$. Give every coordinate in $J$ weight one. For each $`x\in S`$ add $`D-|\mathrm{supp}\, f(x)|`$ to one private indicator of $x$, say the first in prime order. Denote these weights by $`b_i`$. They lie in $`[1,D]`$, and their sum on each member's support is exactly $D$ because that support lies in $J$. Define

```math
 w_i(t)=\begin{cases} -(1-t)&i\in P,\\[0pt] -t&i\in M,\\[0pt] -t\epsilon b_i/D&i\in J. \end{cases} \qquad 0\le t\le1.
```

Every tag price scales by $t$. Each member scores $`-t\epsilon`$. Each outsider pays both a prefix and an unused-tag penalty, so scores at most $-1$. The entire true winning face is the convex hull of exactly these $k$ words, with their tags, for every $t$.

| Remaining scale | Value of $F$ | $`A\subseteq B`$ | $`B\subseteq A`$ |
|---|---|---|---|
| $`1/3\lt t\le1`$ | $`-t\epsilon`$ | yes | yes |
| $`t=1/3`$ | $`-t\epsilon`$ | yes | **no** |
| $`0\le t\lt1/3`$ | strictly below $`-t\epsilon`$ | **no** | **no** |

**Positive control.** At the canonical center $`w_S`$ the unused tags cost one and all other prices vanish. The published value radius is $`1/(8D)`$ and the stated face radius is $`1/(16D)`$. The start $w(1)$ is within $`\epsilon`$ of this center. The failures below are outside that guarantee. Nothing in the test changes the control.

**Before the transition.** Here $`T=\max(t,1-t)`$. All used tags read $T$ with strict margin since their magnitude is at most $`T/32`$. On $M$ the common reading is

```math
 s=\min(T,\max(0,2T-4t)).
```

For $`t\gt1/3`$ this is zero with strict margin. The same Boolean mask persists locally. Private buckets supply every member, outsider indicators reject every false candidate and filling duplicates valid entries. The support difference thus agrees locally with the maximum over $S$, which is the true support there by the strict outsider gap. This gives both face inclusions.

**What the first nonzero reading costs.** Hold $T$ fixed. For any filled slot and feature let $u(s)$ denote its encoded value when the common reading on $M$ is $s$ and every other tag reads $T$. Every such wire stays in $`[0,T]`$ and is 1-Lipschitz in $s$. Minimum and maximum do not increase the largest input change, and $`T-u`$ preserves distances. This covers Boolean selectors and modular checks regardless of sharing. At zero the slot encodes a member of $S$, and at $T$ it encodes $e$. For **each** prefix single, $u(0)=0$ and $u(T)=T$, hence

```math
 s=T-(T-s)\le u(s)\le s.
```

This uses only Boolean endpoint correctness and the specified gate operations. We never interpret an intermediate fractional reading as a word. For $`t\lt1/3`$ each prefix price is $-T$, so the clip $`\max(-u,\min(u,w_i))`$ charges exactly $-s$ on each of these $d$ singles. For $`0\lt s\le T/2`$, every feature present at zero still has $`u(s)\ge T-s\ge T/2`$ and pays its full small price. All remaining contributions are nonpositive. Each slot scores at most $`-t\epsilon-ds`$. For $`s\gt T/2`$ the prefix alone costs more than $`t\epsilon`$. Taking the maximum over all slots preserves strict loss, including at saturation $`t\le1/5`$.

**At the transition.** At $`t=1/3`$, $s=0$ still gives exact scores. For arbitrary sufficiently small perturbations all prices stay negative. In each slot the features present at the transition still pay their full prices by continuity and strict slack in the clip. Every other contribution is nonpositive. Thus each perturbed slot scores at most its original member's perturbed score. Locally $`F\le h_{U_n}`$, giving $`A\subseteq B`$.

Take the direction $`v=\mathbf1_M`$. At $`w(1/3)+h v`$ for small $`h\gt0`$, $`T=2/3`$ is unchanged and $s=4h$. The true winning scores are unchanged, but the same prefix calculation gives $`F\le -\epsilon/3-4dh`$. Thus $`h_A(v)\le h_B(v)-4d`$. Choose **any** $`q_*\in Q^w`$ maximizing $v$ there. For every $`y\in U_n^w`$, $`v\cdot y=0`$, so $`y+q_*`$ attains $`h_B(v)`$ and is missing from $A$. The lost points include a translation of the whole simplex.

## Scope of the obstruction

This refutes using the published control unchanged for all eligible prices. Even another decomposition with the same local support difference would have the same directional discrepancies. The unrestricted pair can have a different difference. No step forces a redesigned pair to read the mask or obey these gate bounds. There is no lower bound here on the minimum combined physical inequalities $W(n)$, no impossibility for the full sum $`R=U_n+Q`$, and no uniformity or class conclusion.

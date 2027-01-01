# One simultaneous shrink on a union of mixture regions

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author proof under the stated external premise. Use the fixed comparison body $H$ in [pair coordinates](menu.md#model-and-first-adverse-tests) and the [gate test](gates.md) at $`r\ge3`$. This result covers a proper subfamily. The required list of all open winners remains the gap.

## What the lift retains

Let $K\ge k+1$ be an integer budget. Include every mixture whose pair array $w$ is invariant under permutations within classes of **some** partition of the $k$ labels with

```math
                   \prod_{P\text{ a class}} (|P|+1)\ \le\ K.       \qquad (1)
```

One polytope $`Q_K\subseteq H`$ with $`\mathrm{xc}(Q_K)\le\mathrm{poly}(n,K)`$ and one finite $`\gamma\ge1`$ satisfy

```math
 \begin{aligned}
  h_{Q_K}(w)&=h_H(w) &&\text{on this whole union},\\[0pt]
  \gamma q-a_x&\in\gamma H &&(q\in Q_K,\ \text{every direct word }x).
 \end{aligned}                                                    \qquad (2)
```

In fact at any included mixture with positive loss on all nonzero **profiles** the body keeps every member of $Z$ winning there. Its support then agrees throughout a relative neighborhood in the **entire** simplex by finiteness of $Z$. No partition is fixed across the union. A constant number of arbitrary classes plus $`O(\log n)`$ exceptional labels has polynomial budget. In particular the union at $`K\ge(r+1)(2r+1)`$ includes every pure row. With a fixed number of masks in the support, group labels by their membership vectors. The number of classes is at most two to the power of that fixed number. All mixtures of those masks and the uniform row qualify at a suitable polynomial budget. The pair condition also permits symmetric laws of full incidence rank.

The second line of (2) holds globally, including every extra point. On the first line take fixed preimages of all translated sums in the scaled outer lift. Pair their slacks with supporting multipliers at each mixture. This gives **one** nonnegative dictionary of width at most $2g$, where $g$ is the number of comparison maxima. It pays

```math
 \gamma h_H(w)-w^\top(\gamma q-a_x)
   =w^\top a_x+\gamma\big(h_{Q_K}(w)-w^\top q\big)
```

with all ties and actual losses. Embed the scaled negative body by negating the label-pair slots. The bill is $`\mathrm{xc}(Q_K)+2g`$ in real inequalities or factors, with free equations. The right support need not be obtained elsewhere. Section 5 shows an explicit failure for this lift.

## 1. What must be certified on a prefix

Use the [published retained signals](../om-switch-local/checks.md#what-the-external-input-supplies) at `e9ff5e8c031554319fbde7f3814c1784cfe371fa`. Their external premise is V4, [Black et al., Hexagon v1, 4 December 2026, Lemma 4.3](https://hexagonmath.org/pdf/2612.00451v1#page=10), [Sections 6–7](https://hexagonmath.org/pdf/2612.00451v1#page=15) and [Lemmas 8.1, 8.3 and Proposition 8.5](https://hexagonmath.org/pdf/2612.00451v1#page=19). Use only the already supplied zero-function copies and guards. The [independent regional review](../om-check-local/review.md) concerns the local rank conclusion. The new shrink is separate.

Write $`H_0=2dU`$, $`C=16H_0+2`$, $`U\ge(n+2)^2`$ as in that input, and $`b_x=L a_x`$. Thus $`\|b_x\|_1\le H_0`$. A successful copy at an actual price has integer data $`q_i\ge1,v_i`$ and scales $A_i$ satisfying

```math
 R_0=w,\quad A_i=\|R_{i-1}\|_\infty,\quad
 R_i=q_i R_{i-1}-A_i v_i,\quad C A_{i+1}\le A_i .                   \qquad (3)
```

It terminates in at most $d$ steps. We use the following property also at a touching normal of $H$. In every copy the represented bits are between zero and their scale, and if the bits for $`q_i,v_i`$ are endpoints then the residual update in (3) holds. This uses the linear signed decoding (19), endpoint multiplication (20) and residual (27) of V4. The guards are retained positive parts of $`CA_{i+1}-A_i`$. Success of a copy off the actual mixture region is **not** needed.

On a prefix $1,\ldots,j$ require that for every word the first nonzero integer among $`b_x^\top v_i`$ is positive, allowing an all-zero sequence. Call this the weak condition. At the declared final step $h$ also require a nonzero entry for each $`b_x\ne0`$, the strict condition. If the initial direction is $y$ in place of $w$ in (3) and the scales are positive, the sign at the first nonzero integer is the sign of $`b_x^\top y`$. Indeed at that index $p$,

```math
 \left(\prod_{i\le p}q_i\right)b_x^\top y
       = A_p b_x^\top v_p+b_x^\top R_p,\qquad
 |b_x^\top R_p|\le H_0 A_{p+1}\lt A_p .
```

If all these integers vanish and the residual terminates then $`b_x^\top y=0`$. Thus either a weak prefix ending at termination, or a strict prefix without termination, certifies every required sign.

## 2. The bounded polyhedral test on the actual bits

Make one system for each copy and declared length $`1\le h\le d`$. Take a variable in $[0,1]$ for each bit of its $`q_i,v_i`$ through $h$. Use [the zero constraint (3)](gates.md#2-forcing-a-zero-of-an-intermediate-signal) twice per bit, with complementary weights. Use it also with weight one for each guard through $h$. At a touching facet every live round has binary bit values and satisfies the residual update. Impose $`q_i\ge1`$ on the linearly decoded bits. The membership of $q$ in $H$ is explicit.

For **each prefix** through $`j\le h`$ add the following polyhedral constraints depending on those bits alone. Their purpose is exactness on binary prefixes. They may admit fractional witnesses otherwise. All binary fields are those in this fixed display.

* Group two labels together if transposing them preserves every edge array $`v_i`$, $`i\le j`$. This is an equivalence relation by conjugating transpositions. A group permits every permutation within it. Take the least member of each group as its index, using empty groups at unused indices. Equality requires just equality of the entries against each third label at each step. On binary inputs these tests, the index flags and membership follow by conjunctions, complements and equality of the fixed digit strings.
* Impose (1) on these groups. For each of the $K$ possible positions starting with zero, use the corresponding tuple of counts in mixed radix with bases one more than group sizes. Ignore positions past the product. In each group take the first indicated number of labels. These are representatives of every orbit of word sets on the prefix.
* For each representative and each of the four modes let $x$ denote that word. Fix an integer $T$ larger by at least two than $`H_0`$ times the largest absolute coordinate representable in any $v_i$. Test the following linear expression after forming the indicated bit products.

```math
               \sum_{i=1}^j T^{j-i} b_x^\top v_i
       \ \ge\ \mathbf1_{\{j=h,\ b_x\ne0\}} .                        \qquad (4)
```

Each term $`b_x^\top v_i`$ is an integer of magnitude at most $T-2$. At the first nonzero digit the sign is determined and persists since multiplying by $T$ dominates every later single digit. The bound therefore checks exactly the required weak or strict condition. A word has the same entire sequence as its representative by permutation invariance. For the flag on the right, in modes $00,11$ the set must have size at least two, in mode $10$ at least one, and in mode $01$ every set has nonzero profile. In the last case some mask misses the set if its size is at most $2r$ and otherwise a mask can hit it at least three times.

Here is explicit inequality accounting for these constraints. For a binary conjunction use $`0\le z\le a,b`$ and $`z\ge a+b-1`$, with complements by equations. Products in (4) are of at most three binary digits by [the direct formula](menu.md#model-and-first-adverse-tests) and the fixed linear decoding. Use zero-one flags for counts up to $k$ and for states up to $K+1$, the latter including overflow. Increment counts on membership, multiply the running size by each base with saturation at overflow, and for each position use quotient and remainder by each base to give successive counts. Each relation between a bounded number of these finite fields uses the convex hull of its finite table, with one nonnegative weight per allowed tuple and marginal equations on the flags. A relation with fixed input flags has only its specified output, by induction along the relations. For ignored positions the same digit rules can be retained and (4) relaxed by a constant times their ignore flag, for example $2T^{d+1}$. The member ranks inside groups use the same prefix counts.

For clarity, if $m$ bounds the number of represented digits per round, the bit and guard links cost $`O(gd(m+1))`$ per system. Per prefix the equality tests and representative indices cost at most $`O(k^3(dm+1))`$ binary operations. The count tables can be implemented with $`O((K+1)k^2)`$ tables of at most $`O((K+k+2)^2)`$ tuples each by using two inputs per relation. For (4) use $`O((K+1)d(m+1))`$ bit products and tests per prefix, plus the count and flag tables. All links are between real variables. No integrality constraints, precision charges or auxiliary dimension bounds are assumed. There are polynomially many copies and lengths. Take the convex hull of their projected union by summing homogenized systems with nonnegative weights of sum one, omitting empty pieces. This charges their total cost plus one inequality per piece. At weight zero a projected recession direction is zero since each image lies in $H$.

## 3. Why no bad face can survive

Suppose a feasible point of one system touches a marked facet with normal $y$. The scale in round one is nonzero. Read only the consecutive live rounds through $h$, stopping at the first zero residual if earlier. On this prefix each bit is forced to be binary by the positive-scale argument in [the gate note](gates.md#2-forcing-a-zero-of-an-intermediate-signal). The guards give weak contraction. The corresponding prefix constraints therefore have their exact meanings, even if every later bit has a fractional value. Section 1 gives nonnegative pairing with **every** word, contradicting the mark. This proof includes all feasible auxiliary points. Convex hulls preserve avoidance since equality in a valid support bound requires equality at each positively weighted point. Compactness and finiteness now give the single dilation in (2).

## 4. Why the promised winners survive

First let $w$ satisfy (1) with positive losses for every nonzero profile. Let $`z\in Z`$ win at $w$. Take a strict full-region witness for $z$ and its successful copy. The chosen endpoint slacks, the guards and the terminal scale vanish throughout $`N_z`$ by nonnegativity and linearity there, since the witness is interior to that cone. In particular (3) holds at $w$. Take as $h$ the number of its live rounds **at $w$**. All bit and guard links through $h$ permit $q=z$ by the endpoint case of the zero constraint. We need not force termination at $h$ elsewhere on $`N_z`$.

Each $v_i$ through $h$ is constant on the pair orbits of the given partition. Equal residual coordinates have the same integer digit because the next error is at most $`A_i/C`$ and $`2/C\lt1`$. After subtracting them the residuals remain equal. Thus every prefix partition is at least as coarse as the given partition. Merging classes does not increase (1). At $w$ each nonzero profile has a positive first nonzero integer through $h$ by termination and section 1. All the prefix tests pass. Hence the required point is in $Q_K$.

For general $w$ satisfying (1) mix in a positive amount of the uniform distribution on all masks. Every nonzero word profile has positive loss there and invariance is preserved. Support equality passes to the limit by continuity. This includes boundary ties as price rows. At a strict-loss row, the finitely many members of $Z$ losing there stay losing nearby. Keeping all the winning members therefore gives the asserted neighborhoods.

## 5. A full-support row that defeats this construction

Use a probability on masks proportional to the sum of their label indices, numbered $1$ to $k$. For $i\lt j$ and any third label $l$, exchanging $i$ with $j$ gives

```math
 w_{jl}-w_{il}=
 \frac{(j-i)\binom{k-3}{r-2}}{\binom kr\,r(k+1)/2}
 \ \gt\ \frac{2}{C}.
```

Indeed the ratio of binomial coefficients is $`r(r-1)(k-r)/(k(k-1)(k-2))\ge4/81`$ for $`k=3r,\ r\ge3`$. The bound on $C$ suffices. At **any** supporting point of any piece of the lift at this actual mixture the first scale is positive and at most one. By (3) with $`q_1\ge1`$ and the forced endpoint bits, the first integer array distinguishes $i$ and $j$ against $l$. All groups are singletons. Thus (1) for that prefix needs $`K\ge2^k`$. For smaller $K$ the support of the entire constructed hull is strictly below the required value. This excludes just this way of paying for the first prefix. The mixture has full support and a neighborhood of the same obstruction.

[KERNEL, equation (6)](../om-kernel-radial/incidence.md) at `ef3556d95b3e2946c05150cf68fcd2b7a5dc415e` treats low incidence rank with a different fixed body. Our hypothesis is on pair frequencies, permits neighborhoods of full incidence rank near the uniform law, and can fail for mixtures with many distinct label types. It provides no comparison in the opposite direction. The exact remaining price for the original $Z$ can still be tested by [gate faces (2)](gates.md#1-exact-cost-on-gate-choices). Neither the large class count nor the [sign-cover lower bound](menu.md) excludes an unrelated cheap intermediate body.

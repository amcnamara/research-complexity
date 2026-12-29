# One useful hit, even at the last setting

The [width lower bound](spread.md) depends on relative activation. Dropping it while retaining the [two-count receiver](order.md#a-test-by-disjoint-intervals) gives a different answer on exactly the same grid. In particular the lower bound cannot be extended by just charging every true veto of a bank with few disjoint conflicts.

## A sufficient condition allowing false hits

Let $s$ be an increasing raw score with $H$ values, indexed from zero. In each score $j$ take $Q$ positive signals $`E_{j,l}`$, $`0\le l\lt Q`$, which may depend on arbitrary raw inputs. Use one table of suffix ORs. Make the following bank, interpreting an empty OR as zero.

```math
 \begin{aligned}
 A_{j,l}&=[s\gt j]\lor\left([s\ge j]\land\bigvee_{t\ge l} E_{j,t}\right),\\[0pt]
 B_{j,l}&=[s\gt j]\lor\left([s\ge j]\land\bigvee_{t\gt  l} E_{j,t}\right).
 \end{aligned}
```

The two suffixes use only signals at the indicated score. At the true score let $d$ be one plus the last true index, zero if none. Then

```math
          (a,b)=\big(sQ+d,\ sQ+\max(0,d-1)\big).
```

Suppose positives always have $`d\gt 0`$. Within score $j$ order the **attained** values of $d$ on both required signs. Require that no value has both signs and let $`c_j`$ count the neighboring positive-to-negative transitions in this ordered list. These tests need to hold only on the intended promise. There is no such condition across scores. Every negative with $`d\gt 0`$ is a false hit.

For equal scores, a positive with $`a(x)\le a(y)`$ must have $`d_x\lt d_y`$, so $`b(x)\lt b(y)`$. An interval from two different scores can occur only in increasing score order. In that case $`b(x)\lt (s(x)+1)Q\le b(y)`$. Thus the scalar test holds everywhere. The $H-1$ internal multiples of $Q$ stab all cross-score conflicts. Within score $j$ use $jQ+d$ for each last positive value $d$ of a run immediately followed by a negative. This stabs all remaining conflicts. The [fused price](order.md#full-decision-at-the-literal-price) is at most

```math
 \left\lceil\log_2\left(m_0+H-1+\sum_j c_j\right)\right\rceil,\qquad
          m_0=1+\lfloor P/w_0\rfloor,\quad k_0=\lceil\log_2 m_0\rceil .
```

The extra binary price beyond a positive library of all signals and score cuts is $`O(P^{7/2}+(HQ+1)^2)`$ for $HQ=O(P)$, including suffixes, pairs, counters and fusion. This gives a full conditional conversion at literal $`P^8`$ for library price $`o(P^8)`$ and all residual words. When $`H+\sum_j c_j=O(P/g)`$ the saving is $`\log_2 g-O(1)`$, with the midpoint and endpoint at $`g=\sqrt\ell,\ell`$. Neither low false-hit probability nor large differences are necessary.

One can also omit the pair counters. For a fixed $j$ all positive thresholds of $d$ on that score are available from the suffixes. Encode a nondecreasing unary rank on the attained values, starting at zero before the first positive and increasing by one at every sign change starting with entry into a positive run. The rank has odd parity just on positives and maximum at most $`2c_j+1`$. Offset each score by the sum of the preceding $`2(c_i+1)`$. In each offset range, OR $`[s\gt j]`$ with the corresponding unary cut gated by $`[s\ge j]`$. The result is a single increasing rank with the required parity on the promise. This gives the same selector price with just $O(HQ+H)$ extra gates before regional fusion. In this direct version the list may be longer, subject to its actual gate budget.

## Maximal dilution with actual masks

In [the same installation](tiles.md#a-paid-predicate-on-each-cell) use the identical data score $s$ and $`H=\Theta(P/\ell)`$. For this paragraph $Q$ denotes the number of band vectors, distinct from the large task of that name. Give each of the $`d_0`$ independent control counts $`q=\lfloor\ell^{1/d_0}\rfloor`$ equal-as-possible bands. Thus $`Q=q^{d_0}=\Theta(\ell)`$. Let $p$ be their zero-based lexicographic ordinal. Compute its cuts by OR of the lower orthants of the band vectors of at least the specified ordinal. This works since lexicographic order extends product order. A suffix table needs only $`O(d_0 Q)`$ gates after band thresholds. For $l$ the ordinal of $u$ take

```math
                   E_{j,l}=[p\ge l]\land G_{\sigma(u),j}.
```

The rotations change the masks inside the late tests. At the actual score **all** rotations compute the same answer $G$ on every input. Indeed either an early failure suppresses an entire socket in every late test or all permissions pass. The remaining checks, including the positive witness on the large carrier, are independent of that rotation. Hence on $G=1$ we have $d=p+1$ and on $G=0$ we have $d=0$. No unselected negative triggers an earlier label. Every negative in the full closure is rejected. Only the previously specified positive restriction is covered.

At the all-top positive of this installation the counts are $HQ,HQ-1$. The requested linear activation fails for **every** divergent $g$, since $`HQ=\Theta(P)`$. Yet on the restriction there are no within-score conflicts and at most $H-1$ disjoint conflicts altogether. Even with false hits one may prepend a constant true signal in each score, increasing the length to $Q+1$. Now every negative has one false hit at $d=1$, while positive values start at two. The same price follows with $`c_j=0`$.

In the sound version each slot hits on at most

```math
            \prod_i\lceil r_i/q\rceil = O(R/\ell)
                     = O(Rh/P)
```

control vectors of the grid. This order is minimal for the **maximum** such support of any sound bank of $O(P)$ slots with even one hit on each positive, under the three lower premises. On the common high-probability path each slot hits at most once per control, so the $Rh$ cells require $Rh$ total incidences. In the false-hit version the prepended signal never supplies the last true index at a positive, so the same positive support upper bound holds. The lower argument here uses individual soundness.

All score simulations cost [the previous shared price](tiles.md#shared-gates-and-two-receivers) $`O(P^7/\ell)`$ together. Even copying one per distinct band vector gives that order since $`Q=\Theta(\ell)`$. Using one simulation for each score alone suffices for the resulting **decision** here by rotation invariance. The extra rotated copies test the proposed bank with changing masks. This distinction matters when using the example as evidence for other decisions. The data score already solves this restriction. The point is that the interval alternative also succeeds with the smallest possible order of individual hit supports.

## Which raw dependence matters

In a different application it is insufficient to test that the matching label gives the correct answer. A negative at a later label can retain an earlier true signal. For example fix a score, take two increasing control settings with ordinals zero and one, and use the same two signals on both, always one and always zero. A positive at the first and a negative at the second pass the matching-label test, yet both have $d=1$. Such signs can be placed on incomparable data words. On the installation, retain the score by fixing all small tasks and the signed large component at top. Start the carrier at its prescribed coherent row, with no extra permissions, for a positive. For a negative remove an entire socket and raise some auxiliary counts into a later band using other sockets. The available linear number of other permissions easily allows a band transition. Earlier signals can be constant. Thus true dependence on the actual observations, in particular separation of the **last** true indices, is a necessary check. The construction gives no such separation on arbitrary residual words.

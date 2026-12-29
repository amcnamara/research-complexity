# Two moving intervals and a fixed set of slots

**WINDOW · circuit · deterministic local lemma.** The scan can keep just
```math
                      O(s+S/s+n/S)
```
observations of a genuine row between renewals, with a local renewal every $s$ permissions. This includes the state needed to ask a different center for the next renewal. The trick is to keep two separate sequences of locally coded observations. One sequence describes center coordinates. The other describes a moving part of the **original global** coordinates. Applying the center inverse densely to each reconstructed row is unnecessary.

## Data and premises

Let $A$ be a fixed binary matrix with $n$ ordinary columns and $O(n)$ rows, and $v$ the target. The permissions $X$ alone are supplied, with one fixed interval $`a\le|X|\lt a+g`$, $`0\le a\le n`$, $`16\le g\le\log_2 n`$ integral. Write $`u=\lceil\log_2(n+2)\rceil`$, $`s=\lceil n^{1/3}\rceil`$, $`S=s^2`$, $`\lambda=8s`$, $`D_0=8S`$ and $`\Delta=D_0+\lambda`$. Use $N$ a multiple of $`4S`$, rounded up from $`n+4\Delta+4S`$. Pad coordinates outside $`[1,N]`$ by zero. The rounded scales are for convenience. Factors $`2^{o(\log n)}`$ in the two scales can be retained in the cost, using a shorter final local block wherever necessary.

Fix a sequence $C$ of $N$ global linear forms, a change of coordinates $U_c$ for each center $c$, and another $P_{cj}$ for each of its fine versions $j$. These square changes are invertible with forward and inverse displacements at most $`D_0,\lambda`$ respectively. Write
```math
                    Z=CY,\qquad X_c=U_c Z .
```
Here $Y$ is the actual image vector, not a column coefficient vector. At an input prefix write $W$ for the enabled span, $\rho$ for its rank and $x$ for the count. The local theorem is pointwise, conditional on the following deterministic conditions for the current mask.

* For a relied-upon center the first $`\rho+s`$ rows of $`U_cC`$ are injective on $W$ enlarged by the target and the next column, at all prefixes. Omit the next column at the end. For global identification also assume injectivity of $C$ on these spaces through $`\rho+S`$.
* Use the [fine image tables](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/scan.md#data-fixed-in-advance) in **center coordinates**. The stored names are zero and the $N$ center units. Use auxiliary lists $E$ in center coordinates of width $`d=O(\sqrt u)`$, and $`q=g+O(\sqrt u)`$ label bits. The numbers of lists and maps are polynomial in $u$. For each list and name $R$ the mathematical fiber at rank index $r$ and its label map are
```math
 \begin{aligned}
    \mathcal F_{cj,E}(R)
      &=\{(Y,z)\in W\times\mathbb F_2^d:
                    (P_{cj}(X_c+Ez+R))_{[r]}=0\},\\[0pt]
    J_b(r,k)&=(r-b,r+b+k]\cap\mathbb Z,\qquad
    L(Y,z)=H((X_c)_{J_\lambda(r,0)},z).
 \end{aligned}
```
Here $`[r]`$ means the first $r$ coordinates. For every reliable version some list is onto at the true rank at every prefix. For each list at every relevant rank $`\rho\le r+g-1`$ a strict majority of maps are injective on the zero fiber. Call those individual maps good. These are assumptions on the actual spaces, without using the pattern of active states. The label arguments suffice in principle. Vanishing of $z$ and the short window on the zero fiber implies $`X_c=0`$ through $`r+\lambda\ge\rho+s`$ by inverse displacement. Then $Y=0$. A majority hypothesis on a short random label is separate.
* In each relied-upon center use a length $`p=\Theta(s)`$ code of $s$ bits with fixed linear symbol forms $`\phi_j`$ indexed by its fine versions. Use either [positive parity decoder](https://github.com/amcnamara/research-complexity/blob/01074531ff909ccfad8bd0d44a22692da372d39e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-scalar-queries/parity.md) or the [joint-operand variant](https://github.com/amcnamara/research-complexity/blob/bd2be159b5ffb268ebbd1239cb7f2c99da0397fe/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/decoder.md). They give safe output flags when at most $s$ sources are arbitrary and every other source gives a subset of the correct flags. With exact flags outside the same budget they give exact output. Both have price $`O(p\log(2s))`$. Require at most $s$ exceptional fine versions within this center throughout the scan. The outer system must also preserve the reliable versions' inductive guarantees at each coarse reset. A probabilistic proof that enough centers qualify is not assumed locally.

## Record on one row

Partition the input positions at deterministic multiples of $S$ into coarse blocks and subdivide each into blocks of at most $s$ permissions. Shorten the final block of either kind as needed. Let $K$ and $k$ denote the remaining permissions in the current coarse and fine blocks. Thus $`0\le k\le K\le S`$, $`k\le s`$. They are fixed by the **input position and phase of the update**, not by the enabled count or a starting rank. Just before a local renewal take $k=0$. Just before a coarse renewal take $`K=k=0`$.

In a reliable live slot, for each list, map, name and label store presence and two possible value flags per observation. The observations for $`(Y,z)`$ are exactly these.

1. Keep $z$ and the raw $`X_c`$ entries on $`J_\lambda(r,k)`$. Only the ordinary $`J_\lambda(r,0)`$ enters a label.
2. For every aligned group $`G_b=(bs,(b+1)s]`$ on the tape meeting $`J_\lambda(r,K)`$, keep $`\phi_j((X_c)_{G_b})`$. For every group meeting $`J_\Delta(r,K)`$, separately keep $`\phi_j(Z_{G_b})`$. Use the **whole** aligned group including overhang on either side. There is no partial last group on the padded tape.
3. Keep the version's assigned global symbol on every aligned group of length $S$ of $Z$. This can be any fixed linear form per group. The assignment and decoding efficacy across centers are outer inputs to the theorem. A bounded number of such forms per group is harmless.

These are fixed linear observations at each rank and time. In particular the second family in item 2 is locally coded but in global coordinates. It is distinct from the long-range symbols of item 3. Each version keeps only its own position on each indicated group. No single retained row contains the full future coarse interval.

For both local families independently allocate
```math
                 B=2+\left\lceil(2\Delta+S)/s\right\rceil
```
slots indexed by $`b\bmod B`$. Every set of touched groups is consecutive and has at most $`1+\lceil(2\Delta+S)/s\rceil`$ members. Thus a slot has at most one meaning on each family, rank and layer. Unused observations are the **value zero** for a genuine row, with its zero flag high. On an absent row both flags remain low. Rank-selected constants and update rules below do not treat a missing flag as a zero. This gives the stated number of observations, since $`2\lambda+k+d=O(s)`$, $`B=O(1+S/s)`$ and $`N/S=O(n/S)`$.

## What survives a merge

At a fixed prefix in a reliable version only active slots with count and rank $`(w,r)`$ satisfying
```math
        0\le x-w\le g-1,\qquad
        \rho\le r+x-w,\qquad r\le\rho+d
```
may contribute. At a good individual map all flags are bounded by the true fiber flags on the actual $W$. At the true pair $`(x,\rho)`$ the slot is active and all good maps are exact, for every list and name. An active false slot may have only partial tables. Inactive slots give no flags. Require complete rows for using their values. By injectivity on differences within any one fiber, each such row on a good map describes one genuine pair. At a bad individual map nothing is inferred from its flags.

A step increases rank by $`e\in\{0,1\}`$ and decreases both remaining lengths by one. For any radius $b$ and positive remainder $l$,
```math
                         J_b(r+e,l-1)\subseteq J_b(r,l).
```
For $e=0$ drop the rightmost raw value and for $e=1$ drop the leftmost. Each new set of touched groups is a subset of the old. Every still used group stays in the same slot, with the same form on the entire group. Clear unused coordinates to a genuine zero only on present branch records. The long-range observations never move. In the adding branch apply the same restrictions to the old image, then add the corresponding fixed observations of the entering multiple of the input column.

Consequently incoming branches at the same rank have identical destination meanings **even when they started the coarse block at different ranks**. In particular one can OR their flags before the new admission test. If $`r_0`$ was the starting rank and $m$ permissions elapsed, then $`r_0\le r\le r_0+m`$ and $`J_b(r,K)\subseteq J_b(r_0,K+m)`$. No circular lookup using a recovered starting rank is needed. Storing groups relative to the starting rank without recentering would fail this test.

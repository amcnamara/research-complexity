# Paying for the colour pattern with opposite draws

SYNTH · [Realization](../../../../../../OBLIGATIONS.md) · [Finite algebra](Pair.lean) · [Exact tests](pair.py)

## The available positive measure

Use the [ordered local laws](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data) on the scheduled one-isolate instances. Keep all comparisons in every restriction. Write $K$ for their level, $n$ for the even order and $`N=n-1`$. Name one is the winning isolate. Put $`T=B-1`$ for the formal number of winning nonisolates, $`U=N-T`$, $`H=n/2-1`$ and $`J=n/2`$. Letters $`H,J`$ describe the desired partition. No joint distribution on all $N$ ballots is assumed. Expectations $L$ of products use unions of names, with one entry per distinct name. Assume invariance under permutations fixing one.

**Premise from the [mean inequality](https://github.com/amcnamara/research-complexity/blob/d49ad9d0221f07e53aa8f09d2bb105d67c82a987/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/mean_vote.md).** At the stated large sizes take the logarithmic slack $h$ there, with $`bt+h+2\le K`$ and $`b=3\cdot2^R-2`$. Here $R$ is the compiler radius. On every positive full ordered observation through $`bt+1`$ centres the conditional mean deficit is nonnegative. Indeed form the residual laws by conditioning on that observation in the union tables and retaining any further $`h+1`$ centres. The mean inequality applies without invariance. Repeated names are counted once and all omitted cross-comparisons are summed. This premise is conditional on the cited strip argument.

Consequently

```math
 \Delta(E)=L[{\bf1}_E(n-2B)],\qquad
 g=\Delta(\Omega)=n-2L[B]
 \qquad (1)
```

give a consistent **nonnegative** family of mass $g$ through those levels. Projection follows by applying restriction to each ballot summand on its union. This works for partial observations and bounded adaptive readings by summing full answers. Write $`\Delta[f]`$ for integration of a local expression in this family. Multiplication by $`n-2B`$ is already included. A bound on the unconditional signed sum alone would not justify dropping terms.

## Why a balanced pattern is cheap

Take $`t\ge1`$, $`b\ge64`$, $`t\le n/b`$. Let $`(x)_i`$ denote the descending factorial, empty product one. Use

```math
 Z_{i,j}=\frac{(T)_i(U)_j}{(H)_i(J)_j}.
```

Numerators expand over ordered distinct names. Equal names in opposite colours give zero. A specified sequence with $i$ wins and $j$ losses has $`\Delta`$-mass equal to $`\Delta[Z_{i,j}]`$ times its target probability $`(H)_i(J)_j/(N)_{i+j}`$ by permutation invariance. This is the elementary sampling identity in [Gavalakis, Johnson and Kontoyiannis, v1, equation (11)](https://arxiv.org/pdf/2407.12921v1#page=6). It only uses the indicated sample.

For $`0\le r\le t`$ we get

```math
 \Delta[Z_{r,r}]\le2g,\qquad
 \max(\Delta[Z_{r+1,r}],\Delta[Z_{r,r+1}])\le6g .
 \qquad (2)
```

For positive $r$ look at $4r$ specified ballots under (1). After $`i\lt r`$ prescribed win-loss pairs, $`m=4r-2i`$ remain. In each stratum of $x$ remaining wins they are uniformly arranged. The fraction giving the next specified pair is

```math
 \frac{x(m-x)}{m(m-1)}\le\frac{m}{4(m-2)} .
```

Under the target, at every such prefix the two remaining capacities differ by one, so the next pair has probability at least $`1/4`$. Multiply the displayed estimate by the prefix masses before summing strata, also for null prefixes. Thus for $`z_i=\Delta[Z_{i,i}]`$,

```math
 (4r-2i-2)z_{i+1}\le(4r-2i)z_i .
```

Telescope to obtain $`2r z_r\le4r g`$. At $`r=0`$ we have $`z_0=g`$. Requiring one more bit only decreases the numerator probability, while its target conditional probability is at least $`1/3`$. This proves (2). It concerns **one specified pattern**, without a global extension or an approximation of sampling by independent draws.

## A weight that balances every list of centres

For a query set with $r$ nonisolate centres, let its prescribed pattern $c$ have $a$ of one colour and $l$ of the other, $`a+l=r`$. Write $`X,Y`$ for the corresponding formal counts and $`A,C`$ for target capacities, in that order. Interchange the roles as needed. Write $`I_c`$ for the centre-pattern indicator and $`\pi(c)=(A)_a(C)_l/(N)_r`$. Use the invariant weight

```math
 F_{a,l}=\frac{(X-a)_l}{(A-a)_l}\frac{(Y-l)_a}{(C-l)_a}.
 \qquad (3)
```

**Always multiply by the pattern indicator.** Once the prescribed centre votes are present, the numerator is the sum of the indicators of $l$ more votes of the first colour and $a$ of the other, on ordered distinct noncentres. Here and below draws exclude the isolate. They **can hit names on the exposed rim**. Use those same votes on coincidences. This identity follows by expanding successive factors and subtracting the known same-colour names. It makes the product nonnegative in every available table and costs at most $r$ extra queries. In particular no positivity for arbitrary polynomials of the formal total is needed.

Under either functional $`M=L`$ or $`M=\Delta`$, symmetry on the centre names now gives

```math
 \frac{M[I_c F_{a,l}]}{\pi(c)}
 = M\left[\frac{(X)_r(Y)_r}{(A)_r(C)_r}\right]=M[Z_{r,r}].
 \qquad (4)
```

To verify this, average the centre indicators over all injections, keeping the count polynomial invariant, and join consecutive descending factorials. These products have degree at most $2r$. For $`\Delta`$ allow its one additional ballot. Balancing cancels the dependence on the split of $r$, even for all losers.

## Changing the weight at a new centre

Add a name prescribed the first colour to obtain $`c'`$. Assume $`r+1\le t`$. First exclude it from the $l$ possible extra draws of its own colour and then append a draw of the opposite colour. The intermediate weight is

```math
 F_*=\frac{(X-a-1)_l}{(A-a-1)_l}\frac{(Y-l)_a}{(C-l)_a} .
```

On the child pattern the following are polynomial identities. Omit the first difference entirely at $`l=0`$.

```math
 \begin{aligned}
 F_*-F_{a,l}
 &=\frac{l(X-A)}{(A-a)(A-r)}
   \frac{(X-a-1)_{l-1}}{(A-a-1)_{l-1}}\frac{(Y-l)_a}{(C-l)_a},\\[0pt]
 F_{a+1,l}-F_*&=\frac{Y-C}{C-r}F_* .
 \end{aligned}
 \qquad (5)
```

For the first line pull out the common $`l-1`$ factors. The remaining difference is $`(X-r)/(A-r)-(X-a)/(A-a)`$. There is no division by an actual count. Each count difference in (5) equals one of $`\pm(n-2B)/2`$. The other factors, under the child indicator, again expand into distinct extra votes. Thus each line separately has a fixed sign on **all refinements after integration**, even those specifying order. The two signs can differ.

Let $`Z^{X}_{r+1,r}=(X)_{r+1}(Y)_r/((A)_{r+1}(C)_r)`$. For any partition into observations $E$ in the available budget, the triangle inequality, positivity in (1) and the same injection average as in (4) give

```math
 \begin{aligned}
 \frac{\sum_E \left|L[{\bf1}_E I_{c'}(F_{a+1,l}-F_{a,l})]\right|}{\pi(c')}
 &\le \frac{l\,\Delta[Z_{r,r}]}{2(A-a)(A-r)}
       +\frac{\Delta[Z^{X}_{r+1,r}]}{2(C-r)}\\[0pt]
 &\le 10 g/n .
 \end{aligned}
 \qquad (6)
```

Indeed, the first line of (5) completes the child to $r$ of each colour and the second to $`r+1`$ of the first and $r$ of the other. In (6) the first term costs at most $`9lg/n^2\le g/n`$ and the other costs at most $`9g/n`$, since both residual capacities are at least $`n/3`$. The bounds hold with the absolute value **outside** each local expectation. One can discard any part of the partition before taking this bound. The charge also applies to a final observation that specifies more than the child centres, provided the union fits. Only its child pattern is divided out.

For example, apply (6) successively to the prefixes of the observed centre list, at each step summing over the possible prefix patterns with their own weights $`\pi(c')`$. The total change from the input answer distribution to the one using (3) at its actual centre colours is at most $`10rg/n`$ in the sum of absolute differences. This assertion is for the **unprescribed** input before any names are placed. The comparison for a fixed partition also has to pay for a fresh name.

## Checks

[Pair.lean](Pair.lean) checks the one-pair inequality, telescoping, the two differences after common factors are removed and the numerical charge after division of counts by $n$. [pair.py](pair.py) tested 68,060 pair steps, 3,320 full sample counts and 28,896 changes, including 1,120 where the new weight vanishes and the old one is positive. The proof of the exchangeable sampling representation, the support of the extra draws and the use of (1) on each refinement are by hand.

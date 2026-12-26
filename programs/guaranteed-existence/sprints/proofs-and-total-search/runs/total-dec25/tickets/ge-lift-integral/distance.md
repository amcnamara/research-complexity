# Two ways to detect the missing hypothesis

LIFT · [the integer example (16)](budget.md) · same random choices fixed for all tests

## Conditional exchange fails on most masks

For each main support $S$ use [the notation and exchange test of (10)](rectangles.md). Consider masks in the original cube with both sizes within $`n^{2/3}`$ of $`n/2`$. They form a fraction $`1-o(1)`$ of the allowed masks. On all these masks and all main labels simultaneously, with probability tending to one,

```math
 |A_g|=(1+o(1))W_g=\Theta(4^n/n^2).
 \qquad (19)
```

Indeed the $`1/64+o(1)`$ pair frequency calculation for the original cube gives expected count $`4^n(1/64+o(1))(p/J)^2`$, where $`p/J\sim16b_n^2`$. Apply the two-sided concentration estimate at the full threshold. The same reasoning gives $`|S|\sim N`$.

For fixed $g,S$ count ordered pairs $x,y$ in $A_g$ whose first exchanged word $z$ still lies in $A_g$. The word $z$ uses $y$ on $g$ and $x$ off $g$. Outside an exponentially small fraction of **ambient** ordered pairs, the six words $`x,x^g,y,y^g,z,z^g`$ are distinct. For instance it suffices that $x,y$ are neither identical nor opposite on either side of the cut. Each side has size at least $`n/2`$ eventually, so the exceptional fraction is at most $`4\cdot2^{-n/2}`$. For distinct words the six memberships have joint probability at most $`(p/J)^6=O(n^{-6})`$ by independence across words.

Consequently the expected count of successes is $`O(4^{2n}/n^6)`$. Averaging over all main labels and these masks and applying Markov, the average count is at most $`4^{2n}/n^5`$ with probability tending to one. By (19) the average conditional probability of success tends to **zero**. For a fraction $`1-o(1)`$ of the main labels it therefore tends to zero on a fraction $`1-o(1)`$ of the masks. By (10) the corresponding probability for almost all main labels of an actual equality list must tend to **one**. Thus agreement on orientation and near saturation of the pair count do not imply the product condition even approximately.

## A robust lower bound around this particular law

Write $`Q_*`$ for the normalized example and $Z$ for its heavy holes. Each heavy word independently belongs to $Z$ with probability $d$ in (16). With probability tending to one, simultaneously for every strict quadratic threshold $S$ on $C$,

```math
 d|S|-|Z\cap S|\le\sqrt{L_n|S|},\qquad
 L_n=(4+2n+\tbinom{2n}2)\log(m+1).
 \qquad (20)
```

For any nonempty fixed $S$ the probability of failure is at most $`\exp(-2L_n)`$ by the same centered log moment calculation. Use the threshold count in the [budget proof](budget.md#uniform-concentration-over-tests). All the high-probability requirements thus hold together. In particular the main family, residual groups and holes are from one choice.

For any nonnegative vector $v$ consider the subadditive score

```math
 F(v)=\frac d2\sum_{x\in C\setminus Z}\min(v_x,h)
       -\left(1-\frac d2\right)\sum_{x\in Z}v_x .
```

For a **genuine** weighted quadratic label, clip even the penalty to upper-bound $F$. Its positive-height superlevels on $C$ are strict quadratic thresholds for finite parameters. At each height up to $h$ the sum of coefficients on the superlevel is at most

```math
 \sqrt{L_n|S|}-\frac d2 |S|\le \frac{L_n}{2d}.
```

Integrate and use continuity to include limits. Hence $`F(v)\le hL_n/(2d)`$ at all weights. This specializes [the earlier dispersed-deficit certificate (7)–(10)](https://github.com/amcnamara/research-complexity/blob/216680fa433d0e6f650dcff60f6a01c54c89031a/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-adaptive/dispersion.md) to a known hole set, with a fixed slope budget.

Before normalization all occupied heavy words have mass $h$. Their fraction tends to $`221/225`$ and normalization changes the sum norm by $o(1)$. Thus

```math
 F(Q_*)\longrightarrow\frac{4}{225}\cdot\frac{9}{32}\cdot\frac{221}{225}
 =\frac{221}{45000}\gt\frac1{250}.
```

Between probability laws the score loses at most TV. Indeed the mass removed can cost at most $`d/2`$ per unit and the equal mass added at most $`1-d/2`$ per unit. For an arbitrary genuine $K'$-label mixture $Q'$ satisfying $`\mathrm{TV}(Q',Q_*)\le1/250`$, subadditivity now gives

```math
 K'\ge\frac{2d}{hL_n}
 \left(\frac{221}{45000}-\frac1{250}-o(1)\right)
 =\Omega(m/n^3).
 \qquad (21)
```

This lower bound is for a neighborhood of the example. It is **not** a lower bound on the minimum over the allowed TV ball around $P$. A cheaper genuine list may approximate $P$ elsewhere in that ball. This also explains why fixed-certificate adoption and the adaptive price at this law have different meanings.

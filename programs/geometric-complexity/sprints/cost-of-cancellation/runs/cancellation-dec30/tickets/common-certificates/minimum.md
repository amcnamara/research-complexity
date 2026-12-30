# Minimizing the information on one charged representation

Use the continuous family of [the counting-width control](control.md), enlarged by [all logarithmic selector projections](marginals.md) and [the separated grid](fixed.md) with the corresponding extra markers. This is a single set of prices, denoted $W^+$. Use $`s=\lfloor n^{2/\omega}\rfloor`$, $\omega=\log_2 7$, $h=s^2$, $\kappa=(3-\omega)/2\gt0$ and $L=\lceil s^\kappa\rceil$. The contrast is fixed. Test the distribution on the separated layer with every subset tuple and every grid matrix as specified in [the experiment](entropy.md). All representations still have to meet **every** physical column at every price of $W^+$. Only the information accounting uses this distribution.

Fix a sufficiently large constant $C$. Permit up to $C D\ln n$ physical factors in (2), including every added row charged in a redesign. Choose arbitrary feasible common multipliers and a single finite label system and dictionary for the comparisons at all prices. Define
```math
 H=\mathcal H(\Gamma\mid A),\qquad\space
 I=\sum_{\ell=1}^r\mathcal I(A;B_\ell\mid X),
```
with the [support arrays](entropy.md) or the weak orders of the maxima over the right omissions. For weak orders one may include the zero reference. Without it, use [the adaptive bound (19)](weak.md) for exact dictionaries as explained below. In both conventions the following infima have sharp leading terms.
```math
 \begin{aligned}
       \inf (H+I)&=(\kappa+o(1))h\ln s,\\[0pt]
       \inf\left(\frac Hh+\frac12\ln(1+I/r)\right)\space
                   &=(\kappa+o(1))\ln s .
 \end{aligned}                                                       \qquad (25)
```
Each formula uses one simultaneous choice. The same leading costs hold if dictionaries are required to come from **one actual winning translation per label** using the actual fixed columns. They also hold if a lift for the addition must fit a sufficiently large counting budget. They concern a budget of counting order. The upper bounds do not assume we can augment a given exactly minimum-width lift at zero cost.

## Proof

The lower estimate in (14) gives for every such representation
```math
        (r+I)e^{2H/h}\ge c\,s^3/\ln^3 s .                            \qquad (26)
```
If the zero reference is omitted from a weak order, at a given feature the positions of the zeros in the nonnegative array are either empty or exactly the bottom tie class. One extra bit identifies this choice. Conditional entropy of the support thus costs at most the weak order entropy plus $\ln 2$ per row. This proves (26) with an absolute change of constant. Equivalently the proof of (19) can take zero shifts and zero residuals for (3), without using the column interpretation. The direct one-bit argument suffices.

If $H+I\gt h\ln L$ the first lower bound already holds. Otherwise
```math
                 r+I=O(s^\omega\ln s)+O(h\ln L)=O(s^\omega\ln s).
```
Taking logarithms in (26) gives $H\ge \kappa h\ln s-O(h\ln\ln s)$. This proves the first lower bound. For the second divide (26) by $r\le O(s^\omega\ln s)$ and take half the logarithm. Both are attained to first order by the same physical construction in [the separated example](fixed.md). At grid prices take the label to be the entire grid matrix. The corresponding maximizing point is independent of the tuple and so are all its actual columns. Thus $I=0$ and $H=h\ln L$. At the other prices choose any fixed ordering of the finitely many vertices of the addition and select the first optimizer, labeling separately if needed. Every comparison is then given by its own word at the chosen translation. This proves (25).

On the **same enlarged table**, still within a sufficiently large counting budget, [the feature augmentation](extremes.md) separately realizes $H=0$ if the dictionary need not come from actual winning columns. Thus both separate minima vanish for (3). The first expression of (25) measures nats and is below the ambient row count. The second displays a growing penalty relative to width. In particular a uniform assertion that low width supplies $H=O(h)$ and $`I/r=\log^{O(1)}n`$ fails. This distinction matters because a large product in (26) need not imply a large physical width.

## Full box consequence and limit

On the **full** balanced independent box use a block of ordinary size $s=\Theta(n)$ with $s$ tested selectors, $h=s^2$ and the same fractional choices with continuous weights. In this paragraph $\omega$ and the smaller embedded scale are unnecessary. If polynomial width $r$ is available, (10) gives
```math
         \frac H{s^2}+\frac12\ln(1+I/r)\space
             \ge \frac12\ln\frac{s^3}{r}-O(\ln\ln s)
```
at fixed contrast. In particular at counting width the right side is $\frac12\ln s-O(\ln\ln s)$. A simultaneous choice with $H=o(s^2\ln s)$ and $`I/r=s^{o(1)}`$ forces $`r\ge s^{3-o(1)}`$. More generally the numerical lower bound before taking logs has the multiplier $\delta^2$ of (10). It does not yield a gain at every vanishing contrast.

Writing $`b_*`$ for unrestricted full-box width, the construction with the label $A$ and the off-test tree dictionary gives $H=0$, $I=O(s^3)$ at $`r\le b_*+O(D)`$. The ordinary assignment witnesses give $`b_*=O(n^3)`$ by cone duality. Consequently at this augmented budget the minimum of $`(r+I)e^{2H/h}`$ on the continuous full-box experiment lies between orders $s^3/\ln^3 s$ and $s^3$. This is an intrinsic certificate estimate, with the width itself still in the expression. Giving an upper bound on the **information part** for the full box, sufficiently smaller than permitted on the embedded controls, would be a new step.

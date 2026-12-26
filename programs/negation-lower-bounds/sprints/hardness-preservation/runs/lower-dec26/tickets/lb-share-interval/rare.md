# Realizing the very rare graph increments

Use [the three observations and tree test](layers.md), with $`V=100w`$. We first treat the part of the profile whose graph layer fractions are at most $`e^{-\sqrt w}`$. This step works unconditionally and at **all** total weights through $V$. We work over the reals until the one final integer rounding. In particular the individual jumps need not have integral observed totals.

The first rejecting graph rank is $`u=w/2+O(1)`$ with $`p_u=\exp(-w+o(w))`$, by [the extremal count](https://github.com/amcnamara/research-complexity/blob/5274b5d7030248068b085c71e40c5c0499f7b3a3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-crossings/first.md). Let $a$ be the last index with $`p_a\le e^{-\sqrt w}`$. We have $`u\le a\lt8w`$ by monotonicity and the union bound on surviving cliques at $`8w`$. Take one jump at $`u\le s\le a`$, of height $`\delta=p_s-p_{s-1}\gt0`$. Its ideal per-graph contribution on tree rank $h$ and graph rank $g$ is
```math
D_h\delta\,\mathbf1_{g\ge s}.
```
We will reproduce its total and both graph incidences on each diagonal $`h+g=v`$, allowing a subtraction at the no-missing-edge endpoint against the common background $`U_v`$.

## 1. Prescription for a jump

Use the integer and scale
```math
c=\ln(1/\delta),\qquad
H_s=\left\lceil\frac{3\min(c,2w)}{2\ln w}\right\rceil,\qquad
\Lambda=w^{20}.
```
Thus $`t\ll H_s=o(w)`$ uniformly. Retain the jump at tree weights $`h\ge H_s`$ only. The omitted contribution at total $v$ vanishes before $`s+t`$. For $`v\ge s+t`$ write $`b_g=\binom{Q-1}{g-1}`$ for $`g\ge1`$. The omitted incidence per named edge is
```math
E_v=\delta\sum_{i=t}^{\min(H_s-1,v-s)}D_i b_{v-i} . \qquad (6)
```

Make the following changes at $`v\ge s+t`$.

1. If $`c\le2w`$, add $`\Lambda g`$ to all cells with $`h\ge H_s`$. Call its incidence per edge $`I_v`$. Otherwise skip this step and set $`I_v=0`$.
2. Use one pair of ranks
```math
h_*=\max(H_s,v-s+1),\qquad
g_*=v-h_*=\min(v-H_s,s-1).
```
Add to **each** graph of weight $`g_*`$ at this tree rank the number
```math
Z_v=(E_v-I_v)/b_{g_*}. \qquad (7)
```
The graph weight $`g_*`$ is at least $`w/3`$. This pays the two named graph incidences exactly.
3. Subtract from cell $`(v,0)`$ the excess $`Y_v`$ of the total from the two additions over the omitted total. This is a change to the number of rejecting tree words at the empty missing set. It costs no graph incidence. Take $`Y_v=0`$ at earlier totals.

In effect a small jump at a given graph count is made gradually on one tree rank. Later totals use just the position one step below that jump at higher tree ranks. There is no lasting prescription to put all strict supersets of a graph-dependent tree word at constant rejection.

## 2. Size and order of the changes

If step 1 is used, then
```math
I_v/E_v\le w^{O(1)}(C/w)^{H_s-t}/\delta\le e^{-c/3} .\qquad (8)
```
Indeed $`E_v\ge\delta b_{v-t}`$ and the largest binomial for the added terms is $`b_{v-H_s}`$. Each downward step costs at most $`C/w`$ uniformly for ranks through $V$. Use $`c\ge\sqrt w`$ in the last estimate. Step 1 allows the eventual integer rounding to change each relevant entry by a polynomial amount.

The added value in (7) is positive and is $`o(\delta D_{h_*})`$ uniformly. To see this, put $`g=g_*`$ and $`d=h_*-i\ge1`$ in a summand. By the growth in [equation (4)](layers.md#growth-of-the-tree-probabilities), $`D_i/D_{h_*}\le C_i/C_{h_*}`$. Thus
```math
\frac{D_i b_{g+d}}{D_{h_*} b_g}
\le\prod_{j'=0}^{d-1}
\frac{Q-g-j'}{r-i-j'}\frac{i+1+j'}{g+j'} .\qquad (9)
```
The first ratios are at most one since $`r\ge Q-2m`$ and $`i\lt H_s=o(w)`$. The second ratios are at most a constant strictly below one because $`g\ge w/3`$ and $`d\le100w`$. Their initial value is $`O(H_s/w)`$. Summation over the distinct $d$ proves the estimate.

At $`h=H_s`$, (7) is required at consecutive $g$ from $`s+t-H_s`$ to $`s-1`$. It is increasing there. Indeed for $`v=s+l`$ with $`t\le l\lt H_s`$ the sum (6) lies between $`\delta D_l b_s`$ and twice this value. Each earlier summand going down one tree rank loses a factor at most $`O(H_s/w)`$, by the tree binomial ratio and $`b_{g+1}/b_g=O(w)`$ for $`g\ge s`$. Increasing $l$ by one multiplies the leading $D_l$ by at least $`\Omega(w^2/H_s)`$. The denominator in (7) only grows by $`O(w)`$. With (8) this proves the asserted order. At $`h\gt H_s`$ only $`g=s-1`$ gets (7). On every such tree rank including $`H_s`$, the retained jump at $s$ dominates this last addition by (9), leaving at least half the original jump there. Hence the response from the retained jump and (7) is nondecreasing in $g$. Step 1 is separately nondecreasing and has increments at least $`\Lambda`$ on entry at a positive $g$ and thereafter.

## 3. Paying the total

Each unit of incidence at graph weight $g$ corresponds to $`Q/g`$ units of total count. In (6) every omitted graph weight is at least $`g_*+1`$. Their replacement via (7) therefore gives $`Y_v\ge0`$, since the gain per unit $`Q/(g_*(g_*+1))`$ is bounded below and the fraction in (8) is negligible. Also $`Y_v\le 2Q E_v`$. Uniformly,
```math
\frac{E_v}{C_v}\le
e^{O(1)}\delta\sum_{i\lt H_s}\binom vi
\le e^{-c/5}. \qquad (10)
```
The first estimate uses $`D_i\le C_i`$, $`b_{v-i}\le\binom Q{v-i}`$ and $`Q\le r+2m`$. Expanding the falling factorials for sizes at most $100w$ costs at most a constant factor. For the second, the log of the sum is at most
```math
O(\ln w)+(H_s-1)\ln(eV/(H_s-1))\le(3/4+o(1))c
```
by $`c\ge\sqrt w`$ and the cap $`2w`$. In particular the endpoint changes fit within $`o(w^{-3})U_v`$ by the bound after (5). Being subtractions only at graph weight zero they preserve graph order.

Sum over all positive jumps through $a$. Apart from step 1, all non-endpoint contributions together are at most $`2p_a D_h`$ at tree weight $h$, by (9). Thus the changes from $`U_h`$ including the endpoint subtraction are $`o(w^{-3})U_h`$, and even $`o(w^{-N})U_h`$ for each fixed $N$. For step 1 itself use $`h\ge H_s\gg t`$ and $`U_h\ge C_h e^{-4L}`$. All changes vanish below $`2t`$.

At total $v$ the cells touched, apart from the common $`U_h`$, have $`h\ge H_v^{\rm low}`$, where this cutoff is the minimum $`H_s`$ over jumps with $`s+t\le v`$ and $`c\le2w`$. For the very first jump $`c=w+o(w)`$, so jumps omitted from step 1 always have larger $`H_s`$ than that first cutoff. When there is no qualifying jump leave the diagonal unchanged. Every graph increase by one ending in the indicated region at positive $g$ has at least $`\Lambda`$ slack. In particular the first jump pays for strict changes even at every later total. Together with [the rounding lemma](layers.md#2-local-integer-rounding), this will allow exact correction without an antichain assumption.

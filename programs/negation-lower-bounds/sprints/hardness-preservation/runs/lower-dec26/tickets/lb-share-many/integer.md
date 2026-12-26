# From the class means to all the labeled integers

This lift works for **any** fixed number $d$ of nonempty classes and positive integer sizes $`N_1,\ldots,N_d`$ summing to $Q$, including singleton classes. Assume [equation (1)](means.md) and monotonicity of the array, with every positive entry at least $`w^{-C}`$ for some fixed $C$. All comparisons hold for sufficiently large lengths. Only $V=100w$ active zeros are tested, and the same rule works across these totals.

## 1. What must be integral

Use the [original K3 quantities](https://github.com/amcnamara/research-complexity/blob/a4825d5274eb9911d8eb0c3d4e0fad4bdbfd9bcb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-interval/layers.md). Write $r$ for the number of tree positions, $`C_h=\binom rh`$ and $`U_h,D_h`$ for the numbers of tree words of weight $h$ on which both branches fail or they disagree respectively. For a graph count vector $z$ put $`s=\sum_i z_i`$ and
```math
W_z=\prod_i\binom{N_i}{z_i},\qquad
B_z=W_z(1,z_1/N_1,\ldots,z_d/N_d).
```
Let $`X_{h,z}`$ count the tree words giving rejection at that graph split. For every $`v\le V`$ the equations to meet are
```math
\sum_{h+\sum_i z_i=v} B_z X_{h,z}
=\sum_{h+s=v}\binom Qs(1,s/Q,\ldots,s/Q)(U_h+D_h p_s). \qquad (5)
```
The leading coordinate is the total rejection count, each other coordinate the rejection count with a specified position of that class missing. This follows on the right from the transitive action of vertex permutations on the edges of the target. On the left, all labelings of the counts use the same tree section. Its incidence factor replaces one $`\binom{N_i}{z_i}`$ by $`\binom{N_i-1}{z_i-1}`$, taken as zero at $`z_i=0`$. Thus both the columns and the right side are integers. Subtraction gives counts with that bit present.

## 2. Integer rounding on a down-set of counts

Fix $v$. The allowed region is $`\sum_i z_i\le v-H_v`$, $`0\le z_i\le N_i`$, with $`0\le H_v\le v-1`$. Outside it the entries must already be integral. Suppose (5) holds over the reals. The following pass makes all entries integral, preserves **all** coordinates of (5), and changes each entry by at most $`w^{12}`$. An entirely integral diagonal can of course be left unchanged.

Process graph counts in decreasing sum down to sum two. Pick any two of the units in $z$, with class indices $i,j$, possibly equal. Round the current entry down and write $`\xi`$ for its fractional part. Send to
```math
z-e_i,\quad z-e_j,\quad z-e_i-e_j
\quad\text{with signs}\quad +,+,- .
```
At a receiver $y$ add the signed amount $`\xi W_z/W_y`$, and use the tree rank prescribed by $v$. If the first two receivers coincide both payments are made. Every receiver is valid even when a small class is saturated. The unweighted column $`B_z/W_z`$ is an affine function of $z$, so its alternating difference on this square vanishes, also for repeated indices. Hence the move preserves (5).

Each ratio is at most $`Q^2`$ by the adjacent binomial ratios. At most $`d+d(d+1)/2`$ different senders can reach any one vector, since each sender adds one or two units to it. Each transmits a fraction smaller than one in its **own** units even if previous payments were large. Thus the total absolute change at a cell is bounded by
```math
1+2Q^2(d+d(d+1)/2)\lt w^{12}. \qquad (6)
```
This bound does not depend on the number of cells processed. The final columns are $`(1,0)`$ and $`(N_i,e_i)`$ for every $i$ including the possible remainder. Each residual incidence now fixes one entry directly as an integer. The residual total then fixes the last entry as an integer.

## 3. Order and slack before rounding

We specify precisely which parts of the [two-class real construction](https://github.com/amcnamara/research-complexity/blob/a4825d5274eb9911d8eb0c3d4e0fad4bdbfd9bcb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-interval/lift.md) carry over. Put $`a=\max\{s:p_s\le e^{-\sqrt w}\}`$, $`H=\lceil\sqrt w\rceil`$, $`\Lambda=w^{20}`$ and use $`\lambda,\sigma`$ from [the means](means.md). Start at $`U_h`$ in every cell.

Apply [the rare-jump construction, (6)–(10)](https://github.com/amcnamara/research-complexity/blob/a4825d5274eb9911d8eb0c3d4e0fad4bdbfd9bcb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-interval/rare.md) unchanged. It uses the full graph weight $s$ only. In particular an addition of $y$ per graph at weight $s$ has incidence $`y\binom{Q-1}{s-1}`$ at **each** label for every partition. Its endpoint payments and the total therefore work in (5). We record the bounds used here.

* Its real contributions reproduce the part $`D_h\min(p_s,p_a)`$ in the observations. They are negligible relative to $`U_h`$ to every fixed inverse power and vanish below $`2t`$.
* The real entries are nondecreasing in $s$ at fixed tree rank. At total $v$, changes are confined to $`h\ge H_v^{\rm low}`$ with the nonincreasing cutoff of that proof, absent before the first jump. Each graph step ending in that region at positive graph weight gains at least $`\Lambda`$.
* For a jump of height $`\delta=p_s-p_{s-1}\gt0`$ through $a$, at tree ranks at least $`\lceil3\min(\ln(1/\delta),2w)/(2\ln w)\rceil`$ the graph step at $s$ retains at least $`D_h\delta/2`$.

Next put
```math
b(s)=(\min(p_s,p_\sigma)-p_a)_++\lambda(p_s-p_\sigma)_+ .
```
At $`h\ge H`$ add $`D_h(b(s)+f(z))`$. At these same tree ranks for $`v\ge a+1+t`$ also add $`\Lambda s`$. The scalar term and the real array are increasing. Without the restriction to $`h\ge H`$ and the polynomial addition, (1) gives the remaining required observations exactly since
```math
\min(p_s,p_a)+b(s)+r_s=p_s.
```
The omission and the polynomial addition make no error before $`v=a+1+t`$. After that point the discrepancy vector, target minus current observations, has the form
```math
(E_0,E_1,\ldots,E_1),\qquad
\max(|E_0|,|E_1|)\le\binom Qv\exp(O(\sqrt w\ln w)). \qquad (7)
```
The equalities use (1) **separately at every omitted pair of ranks**, and the polynomial addition is constant on each graph layer. For the bound sum $`2C_h\binom Q{v-h}`$ for $`h\lt H`$, and use $`\binom Q{v-h}\le\binom Qv`$ and polynomial factors for the rest.

## 4. Correct two entire graph layers

Put $`R=\lceil w^{2/3}\rceil`$, $`s_c=\min\{s:p_s\ge1/8\}`$. For every total requiring (7) choose $`s=\min(v-R,s_c)`$, $`h=v-s`$. The real errors in all the incidence columns are equal, so it suffices to use just the following two amounts,
```math
M=QE_1-(s-1)E_0,\qquad N=sE_0-QE_1 .
```
Add $`M/\binom Qs`$ to the entry for **each** split at $`(h,s)`$ and $`N/\binom Q{s-1}`$ at $`(h+1,s-1)`$. The total increases by $`M+N=E_0`$ and every named incidence by
```math
\frac{sM+(s-1)N}{Q}=E_1. \qquad (8)
```
This uses no lower bound on the probability of any particular split. Only the later integer pass needs to handle unequal residual incidences.

For completeness, the estimates protecting these changes follow from [the original margins (12) and (14)–(16)](https://github.com/amcnamara/research-complexity/blob/a4825d5274eb9911d8eb0c3d4e0fad4bdbfd9bcb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-interval/lift.md#3-three-cells-for-the-errors). Here $`h\ge R`$ and $`w/3\le s\le8w`$. For $`h'=h,h+1`$ we have
```math
\frac{C_{h'}\binom Q{v-h'}}{\binom Qv}
\ge e^{-O(1)}\binom v{h'}\ge \exp(\Omega(R\ln w)).
```
Expand falling factorials using $`r\ge Q-2m`$, $`v\le100w`$ and the polylogarithmic seed size $m$. Both selected weights and their complementary weights are at least $R$ eventually. Thus each correction is at most $`C_{h'}\exp(-\Omega(R\ln w))`$ in absolute value.

All graph steps entering or leaving any changed cell have slack at least $`C_{h'}e^{-O(R)}`$ before the correction. In detail the jumps at $`s-1,s,s+1`$ are at least $`e^{-O(R)}`$. Start at $`p_{a+1}\gt e^{-\sqrt w}`$ or $`p_{s_c}\ge1/8`$ and use $`p_{i+1}\le C p_i+e^{-c w}`$ backwards through at most $`R+3`$ steps if necessary. The $`O(w^{-1/2})`$ upper increment bound keeps these probabilities below half, so [the lower increment in (12)](https://github.com/amcnamara/research-complexity/blob/a4825d5274eb9911d8eb0c3d4e0fad4bdbfd9bcb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-interval/lift.md#1-graph-estimates-used-for-the-lift) applies. Through $a$ the cutoff for such a jump is $`O(R/\ln w)\lt R`$, hence the retained half of its step applies. Above $a$ use the fraction at least $`\lambda`$ of each jump included in $`b(s)`$. Also $`D_{h'}/C_{h'}\ge e^{-O(L)}`$ here. Every other graph increment is nonnegative independently of the split. This proves the slack bound for **all** transfers, even changes by a remainder bit. Signed corrections at both ends of a step are negligible within it.

## 5. Completing a single increasing table

On each total take the minimum of the available cutoffs $`H_v^{\rm low}`$ and $H$ (the latter from $`v=a+1+t`$ onwards). If neither is present, leave the diagonal integral at $`U_h`$. Otherwise this is $`H_v`$ of section 2. Once present it is nonincreasing and $`t\ll H_v=o(w)`$ with $`H_v/t\to\infty`$ uniformly. Every graph step ending at positive graph weight in that region still has slack at least $`\Lambda/2`$. A step beginning inside cannot leave the allowed region. Apply (6) to every diagonal. The changes at both ends cost less than this slack, so order in the graph counts survives, and every coordinate of (5) is exact.

For the tree order use [the sufficient shadow bound (3)–(5)](https://github.com/amcnamara/research-complexity/blob/a4825d5274eb9911d8eb0c3d4e0fad4bdbfd9bcb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-interval/layers.md#3-a-sufficient-shadow-bound) for each fixed vector $z$. After rounding, entries vanish below $`2t`$. At or above it, $`X_{h,z}/C_h`$ is within relative $`w^{-3}`$ of
```math
U_h/C_h+(D_h/C_h) f(z)\mathbf1_{h\ge H}. \qquad (9)
```
Indeed $`U_h/C_h\ge e^{-4L}`$ and $`b(s)\le2e^{-8L}`$. The rare changes and the two corrections already satisfy this error bound with room to spare. Every polynomial addition or rounding error occurs only where $`C_h e^{-4L}`$ exceeds every fixed polynomial. The multiplier in (9) is nondecreasing in $h$ and its positive values have the assumed fixed inverse-power floor. Thus the integer counts are legal and their lexicographic initial segments in the same tree order contain the successive upper shadows. The argument uses the multiplicity of minimum witnesses for the actual K3 branches and requires no tree pin.

Use those segments simultaneously in all cells and force rejection at larger active totals. The resulting rule is deterministic and increasing. The ignored suffix multiplies each counting series by $`(1+z)^{n-r-Q}`$, hence preserves exact equality through $V$, also for a named pin including any pinned zero. This completes the lift.

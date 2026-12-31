# The same physical rows can carry every stage's pair tests

**REGISTER · [faces](../../../../../../OBLIGATIONS.md) · author countertest.** A large rank on a single block can be real, stable under deleting small payments, and carried by exactly the same named inequalities at every stage and payload. Even the unit switch demands and the positive witnesses can coexist with this repetition. The example separates adding these ranks from selecting a better path or representation. The [unrestricted decision](../../../../SPRINT.md) remains open.

## 1. Order of choices and conclusion

Start with any nonempty real polytope $Q$ and exact lifts of $Q$ and $`R=Q+C_n`$ of widths $a,b$ on all real prices. Choose one ordinary register layout with parameters $`d,m,r,t`$ in the brief and any path $P$ of masks. There is an alteration of both bodies and a choice of **actual lifts, prices, multipliers and columns**, at total width at most
```math
 2a+2b+4\left(t(d+1)+tm+td+r\binom t2\right)
 +t(2m+3d+5)+2d(2d+m+4),                                      \qquad (7)
```
with the properties below. Real coefficients, unbounded fibers, affine outputs and free equations are allowed. Only this path is singled out, before constructing the new pair. All its sibling prices and **all** of their terminal continuations work at once.

* Use the [scaled DESIGN average](../pr-design/pairs.md) at `b6ba8464f6fe6d1266a40069f21c8302a1d55814` with $`\lambda=n^9`$. For a switch starting at mask $A$ and ending at mask $Y$ in stage $h$, call it off the path when $`A\ne P_h`$ and $`Y\ne P_h`$. On those switches all variation of the physical payments with the data word of the average lies in **one fixed set of $`2d(2d+4)`$ rows**. Dividing the payment vector on this set by the current price scale, one obtains the same vector for equal $`A,Y`$ at different stages and payload steps, regardless of the suffix.
* On the same columns and multipliers just $`2d`$ of those positions suffice for one split of **all** these demands. For any $`0\lt\eta\lt1`$ their share of the *full diagonal loss* can be made at least $`1-\eta`$. This does not prevent using smaller terms at their full raw values.
* There are $`tm`$ distinct positive sources on $P$. For each, exponentially many disjoint blocks offer a common end per block with $`s=\Theta(d^2)`$ alternative starts. **The very same $s$ physical rows give a diagonal minor at every block of every source** with each diagonal entry at least $`\lambda/2`$. One can fix a switch per block and send exponential amounts to each of those same $s$ recipients from every source. This split and the split on $`2d`$ rows are alternatives on one table.
* If $`a\le n^3`$, additional disjoint blocks on those lists can simultaneously force $`\Omega(d/\log n)`$ recipients per source at exponential totals under **every** split. This part uses only the active negative slots of the chosen multipliers. For old $Q$ a point, even the union available on **all** off-path switches has size $`O(d^2)`$. The latter example is expensive. Section 7 exposes the missing cost.

For general $Q$ the old payment slots remain available. No cap on their distinct uses, other choices of dual vectors, or other paths follows. Starting at $`a+b\le n^3`$, (7) can exceed a finite cap. It has constant-factor overhead by dimension and preserves every hypothetical $`o(n^3)`$ sequence. In particular on such a sequence the new widths eventually meet the $`2n^3`$ cap used by DESIGN. We make no assumption of a cheap starting sequence.

**Attribution.** [CHECK](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f` confirms the two historical statements used conditionally in [the crossing argument](crosses.md) at `0118ce689ba69a5a81c6c5ac2207be2afb92bfd4`. This covers $`tm`$ distinct sources on every path, with a simultaneous family fixed before all splits on paths of probability at least $`1-tb2^{-d/64}`$ under the specified distribution and polynomial width. The review does not cover this extension. I use the [first-deviation correction of JOINT](../pr-joint/path.md) at `60067bfc060b26f3dc9fa486c4ef8b1640997756`, [CYCLE's paid displacement](../pr-cycle/payers.md) at `3bc026cf48c6c5f91a76b0115b8f59da670267d6`, and the scaled columns and pair test of DESIGN. The changes below are separate flags for departures from $P$, allocation of the *whole* current box cost to stage-independent products at the tested ends, realization in a physical lift and repeated minors in the **original** physical coordinates.

## 2. The altered bodies and the prices

Write $`l_h,b_h`$ for bits of weights one and two in register $h$. For $`A\subseteq[d]`$ use $`z=A\cdot x-u_h`$, $`F_j=z(z+1)/2-zy_j`$, $`G=z^2`$ as in [the first note](crosses.md#1-one-table-with-all-the-prices-and-columns), with squares reduced. Set
```math
 U=2^r-1,\qquad M\ge d+U+2,\qquad T=d(2M+2U).
```
For $`e_h=E_{b_h}-2E_{l_h}`$ take the sum $Z$ of the following $`t(d+1)`$ segments. Bit coordinates use $E$ and pair coordinates use $E$ with two indices.
```math
\begin{aligned}
 &[0,M g_{hi}],\qquad g_{hi}=e_h+E_{b_h,i},\\[0pt]
 &[0,T v_h],\qquad v_h=(|P_h|-1/2)e_h+
                \sum_i(P_{hi}-1/2) E_{b_h,i}.
\end{aligned}
```
The $`F_j`$ costs on these directions before scaling are $`1-2A_i`$ and $`|A\triangle P_h|-1/2`$. The $G$ costs are twice as much, since $`F_j(e_h)=1`$, $`G(e_h)=2`$ and the pair coefficients are $`-2A_i,-4A_i`$. Other stages see zero. At a segment endpoint let $`B_{hi}`$ denote the binary parameter for $`g_{hi}`$ and $`f_h`$ for $`v_h`$. At every leaf $L$, $`B_h=L_h`$ and $`f_h=[L_h=P_h]`$. Brackets denote indicators.

Let $W$ be CYCLE's addition with unit ranges. For every stage include directions
```math
 D_{hj}=E_{l_h}+E_{l_h,y_j},\quad -E_{l_h,i},\quad -E_{l_h,k}
```
over payloads $j$, data $i$ and bits $k$ in strictly earlier registers respectively. Take the sum of segments from zero to each direction. Choose the parameters at leaf $L$ as zero, $`1-L_{hi}`$, and one respectively. These are terminal optima. Indeed the $D$ direction has unit cost at its own payload step and close, the data direction costs $`A_i`$ at payload steps and $`2A_i`$ at the close, and the earlier register pair has cost zero. Other stages vanish on all three types.

First add $`(\lambda Z+W)/(1+\lambda)`$ to each original body, then perform the scaled padding. The final bodies are exactly
```math
 Q^*=Q+\lambda R+\lambda Z+W,\qquad R^*=(1+\lambda)R+\lambda Z+W
       =Q^*+C_n.                                                  \qquad (8)
```
Use the product presentations shown, including a rescaled output for $R$. Extra negative coordinates are specified below. Fix one cumulative price per tree node, with multiples of previous prices at least one and sufficient to give all the successive optima. Such choices exist by the finite vertex comparison. Previously chosen legal prices on the old bodies already work on these additions when the multiples are at least one, by the sign checks. To preserve old retained positive uses if multiples need increasing, add the corresponding nonnegative combinations of earlier dual vectors as in [Section 2](crosses.md#2-increasing-a-price-without-changing-the-payments-being-compared), also within a stage if necessary. Earlier terms vanish on the relevant disjoint probes. Within-stage increases can change negative losses, so use the resulting actual prices throughout.

For a price ending at a payload step of stage $h$, after the prefix of $P$, let $`\alpha_{gj},\mu_g`$ be the coefficients of $`F_j,G`$ at stages $`g\le h`$, including **all** previous multipliers. Let $`A_g=P_g`$ before $h$ and $`A_h=A`$. Write
```math
 c_g=\tfrac12\sum_j\alpha_{gj}+\mu_g,\qquad
 z_g=\sum_j\alpha_{gj}(1/2-y_j),\qquad c=c_h,\quad z=z_h.
```
Here $`\mu_h=0`$, $`c_g\ge c\ge1/2`$ for earlier $g$, since every earlier stage includes all payloads with weakly larger weights. Define $`H_g(a)=c_g(a-u_g)^2+z_g(a-u_g)`$. The stage contributes $`H_g(A_g\cdot x)`$ to the target gap, $`2Mc_g |A_g\triangle B_g|`$ to the gap of $Z$ from the data segments, and
```math
 T c_g \big\lvert 2|A_g\triangle P_g|-1\big\rvert\,[f_g\ne[A_g=P_g]]
```
from the flag, with the outer bars denoting absolute value. These formulas use support additivity and the common target zero. At an end leaf $L$, $W$ contributes $`\sum_{g\le h}2c_g|A_g\setminus L_g|`$. This is CYCLE's increment at unit range.

## 3. All sampled prices on all columns

Factor the sum of the target and $Z$ gaps on **every** word and independently chosen segment endpoint of $Z$, using at most
```math
 r_0=t(2m+3d+5)+2d(2d+m+4)                                      \qquad (9)
```
nonnegative products. A row may be any of the preceding payload prices on any sibling at any stage of $P$. Actual endpoint bits $`B_g`$ and flags may disagree. All row factors below are independent of the word and segment endpoints, and all column factors are independent of the tested price. Take the first $`\ell`$ with $`f_\ell=0`$. Set $`V=B_\ell`$, $`v=u_\ell`$, $`b_0=V\cdot x`$. If no such flag exists use $`\ell=t+1`$, zero mask and $`v=0`$.

A row with $`A=P_h`$ can pay all its stages directly. On a row with $`A\ne P_h`$ pay every earlier stage directly except for the flag adjustment below. These direct payments share $`t(m+1)`$ products for the known target readings at $`P_g`$, and $td$ products for the data segments using fixed mismatch indicators against $`P_g`$. A row selects only its direct stages. In the remaining description only rows with $`A\ne P_h`$ use the correction.

For those rows put $`a_0=A\cdot x`$, $`J=\{i:A_i\ne V_i\}`$ and $`s_i=(A_i-V_i)x_i`$. Pay $`H_h(b_0)`$ with $tm$ products for elementary readings at the column mask $V$. For each $`i\in J`$ pay the following sum, with $`\kappa=2d+2U+1`$.
```math
 \underbrace{c(2M-\kappa)}_{\text{reserve}}+
 c(d+s_i a_0)+c(d-s_i b_0)+2c(U+s_i(b_0-v))+(c+s_i z).              \qquad (10)
```
The reserve is at least $`3c`$. Split by $`i,p`$ with row test $`[A_i=p]`$ and column test $`[V_i=1-p]`$. Then $`s_i=(2p-1)x_i`$ on the gate.

* The reserve takes one product per gate. The second term takes $2d$ products with row weights $`c[A_j=e]`$ and column factors $`1+s_i e x_j`$ for each data $j$ and $`e=0,1`$.
* The third and fourth terms each need one product per gate. Their column factors are nonnegative since $`0\le b_0\le d`$ and $`0\le b_0,v\le U`$.
* At zero payload use one product with weight $c$ and factor $`1+s_i`$. On nonzero payload use $m$ products with weights $`\alpha_{hj}/2`$ and factors $`1+s_i(1-2y_j)`$. Include the respective payload test on each column factor. This pays the last term.

These $`2d(2d+m+4)`$ rows of the lift carry no stage label. Summing (10) using $`\sum_i s_i=a_0-b_0`$ and adding the base gives
```math
 H_h(a_0)+2Mc|J|+2c(a_0-b_0)(u_h-v).                              \qquad (11)
```
If $`\ell=h`$ this is exact and the current flag costs zero. If $`\ell\ne h`$ debit $`Tc`$ from the flag payments and use $2td$ products indexed by $`h,i,p`$. Their row weights are $`c[A_i=p]`$ at the indicated current stage. The column factor, gated by $`[\ell\ne h]`$, is
```math
 2M+2U+2M([B_{hi}\ne p]-[V_i\ne p])+2(p-V_i)x_i(v-u_h).           \qquad (12)
```
It is nonnegative since the two variable terms are at least $`-2M,-2U`$. Its sum with weights over all data restores $`Tc`$, replaces $`2Mc|J|`$ by $`2Mc|A\triangle B_h|`$ and cancels the last term of (11).

Here are the flag products ensuring the debit is legal even on unrelated columns.

1. At every direct stage $g$ use two column indicators $`[\ell=g]`$ and $`[f_g=0,\ell\ne g]`$. Both normally carry weight $`Tc_g`$. On a deviating row lower the first weight to $`T(c_g-c)`$ for each earlier $g$. This debits exactly $`Tc`$ if $`\ell\lt h`$. These are $2t$ products.
2. For the current deviating stage put $`k=2|A\triangle P_h|-1\ge1`$. Use $`[f_h=1,\ell\lt h]`$ with weight $`Tck`$ and $`[\ell\gt h]`$ with weight $`Tc(k-1)`$, again $2t$ products. This debits exactly $`Tc`$ if $`\ell\gt h`$.

This totals (9). In particular the refund at a strict inequality of stages was paid on the **whole** table. No matching assumption between an endpoint and a word entered the factorization.

## 4. Realizing the products as physical positions

Keep the exact negative product lift in (8). Write the factorization from Section 3 as $`\sum_\nu U_{w\nu} y_\nu`$. Add nonnegative variables $`\xi\in\mathbb R^a`$ and $`y\in\mathbb R^{r_0}`$ to that lift. For output $`q^*`$ and $W$ component $`q^W`$, impose the following affine **equation** for each sampled price, with $`\beta^0`$ the old optimal negative multipliers.
```math
 d^{Q^*}_w(q^*)=(1+\lambda)\sum_i\beta^0_{wi}\xi_i
            +\lambda\sum_\nu U_{w\nu}y_\nu + d^W_w(q^W).             \qquad (13)
```
Here $y$ denotes the vector of new factors, separate from the payload bits. The last gap is the usual nonnegative combination of upper and lower bounds on the $W$ segments. The number of equations can be exponential and is free in this model.

To check the projection, take any negative product point. Its $Q,R$ outputs can be written $`q_1,q_2+c'`$ for $`q_1,q_2\in Q`$, $`c'\in C_n`$. For $`\xi`$ take the slack vector of an old preimage over $`(q_1+\lambda q_2)/(1+\lambda)`$. For $y$ take a convex combination of the column factors for a decomposition of the pair $`(c',q^Z)`$ into word and segment endpoints. A product of the two decompositions works. These choices solve **all** the equations together by additivity. Conversely the retained product constraints still impose the exact negative body. The price-independent pair therefore works for all objectives. At the sampled prices (13) gives legitimate optimal multipliers, since the affine gap is an identity modulo the equations and is attained at zero. At all other prices use the old product formulation's certificates. The extra inequalities cost precisely $`a+r_0`$ if zero slots are kept. This proves (7).

The use of extra variables matters. A low-rank expression on a subset of the **columns** alone need not have extended to (13). Keeping the old exact product is also essential. For general $Q$ a putative substitution of $V$ for $A$ in the old minimum would require a correction for an unknown support value. Charging that scalar difference once per mismatch multiplies it by $`|J|`$. We keep the old term instead.

## 5. One set of columns and positive witnesses

Fix old negative terminal points $`q_L`$ and preimages for all leaves $L$. Let $`c_L(X)`$ be the target word image with data subset $`|X|\le2`$, zero payload and spares, and every register equal to the leaf count on those data. Let $`Z_L,W_L`$ denote the selected endpoints and $`N_0=1+d+\binom d2`$. Take the average over these $`N_0`$ columns with their preimages:
```math
 q_L^*(X)=(1+\lambda)q_L+\lambda c_L(X)+\lambda Z_L+W_L.             \qquad (14)
```
All points win the terminal price. Use $`q_1=q_2=q_L`$ in Section 4. Keep the same $`\xi`$ across $X$ and use the actual word and endpoint column factors. The averaged preimage is feasible by convexity and all its slacks are the actual averages. This is precisely DESIGN's average at the initial pair with the common addition made before scaling.

For an arbitrary row $w$ on the path's sibling lists, (13) is evaluated on (14) with the same $`\xi,y`$ at every row. Thus even a losing cross, before averaging, is exactly
```math
 (1+\lambda)d^Q_w(q_L)+\lambda\left(\sum_{g\le h} H_g(A_g\cdot x)
          +d_w^Z(Z_L)\right)+\sum_{g\le h}2c_g|A_g\setminus L_g|.    \qquad (15)
```
The reverse uses that row's complete prices on the other leaf. Section 2 gives the closed formula for the middle segment loss. In particular for $`i\ne j`$ the second difference on $`\{i,j\},\{i\},\{j\},\varnothing`$ is
```math
 2\lambda\sum_{g\le h} c_g(A_{gi}-L_{gi})(A_{gj}-L_{gj}).           \qquad (16)
```
This is the full value, including earlier register mismatches. Across one path of prefixes, writing $`A=P_h+\Delta`$ on the current stage gives a joint ordinary rank bound of $`\binom d2+td+t`$ on (16). Row features are $`c\Delta_i\Delta_j`$, $`[h=g]c\Delta_i`$ and the $`c_g`$ (zero if absent). The expansion works for all suffixes together. This rank observation alone would give no physical realization.

For a switch away from both path endpoints, the first flag is $`\ell=h`$, $`V=Y=L_h`$, and $`v=b_0=u_h`$. Earlier readings, the base reading, all flags and all refunds vanish. The only payments from $y$ in (13) are (10) multiplied by $`\lambda`$. At zero payload the $m$ nonzero-payload slots per gate vanish. This proves the asserted common $`2d(2d+4)`$ bound and the exact dependence on $`A,Y,X`$ alone after dividing by $`\lambda c`$. In particular a different end suffix does not change these payments. Both $`\xi`$ and the $W$ terms are constant in $X$.

Any one differing bit provides a reserve payment $`\lambda c(2M-\kappa)\ge1`$ at every component column. Only $`2d`$ such slots exist. The normalized share assertion also follows. Let $`L_Q`$ bound the widths of single $`F_j`$ on $Q$ and $`L_C`$ bound their maxima on the target. Previous terms cancel in the old loss on a sibling, so it is at most $`2cL_Q`$. Total reserve is $`\lambda c(2M-\kappa)|J|`$. The remaining loss is at most
```math
 2c(1+\lambda)L_Q+2c\lambda L_C+
 \lambda c\kappa |J|+2c|J|.
```
Choose $M$ sufficiently large, uniformly since $`|J|\ge1`$. The raw variations below still survive this normalization test.

**Positive witnesses.** Use the average of old positive preimages over $`q_L+c_L(X)`$ with weight $`\lambda/(1+\lambda)`$ and one over $`q_L+c'`$ with weight $`1/(1+\lambda)`$. The rescaled output, $`\lambda Z_L`$ and $`W_L`$ give the required average plus $`c'`$. All old retained uses at that mask keep exactly their payments, since the averaged component wins every price on the branch and the old positive dual is scaled by $`1+\lambda`$. The new retention threshold is weakly lower. This also leaves $`(1+\lambda)\beta^0_{wi}\xi_i`$ available on the negative side, so old legal splits can be kept for old switches.

For the explicit unit sources below use CYCLE's other permitted preimage. When $`c'`$ is a disjoint probe at $`h,j`$ with data set $B$, make its current register zero in the last old preimage. In the positive $W$ factor turn $`D_{hj}`$ on, decrease the $`-E_{l_h,i}`$ parameters for $`i\in B`$ from one to zero, and do the same for all active earlier register bits. These changes supply precisely the lost singleton and all its pairs. The changed old word is winning at this price. The sole positive payer is the unit lower-bound slack on $`D_{hj}`$, with multiplier one. Use ordinary product multipliers for the entire positive lift. The source works for every mask and every continuation, with arbitrary tie order. Set the section once per tested column and keep it on all losing crosses. The current register is the last nonzero register of such a probe and the payload specifies its substep. Different leaves can even be separated in output by increasing $M$. The $`g_{hi},v_h`$ are independent within each stage. Subtracting $`\sum_i(P_{hi}-1/2)g_{hi}`$ from $`v_h`$ leaves $`(d-1)e_h/2`$. Distinct stages use independent coordinates. A linear functional extracting a changed box bit sees a difference $`\lambda M`$, while the components outside $Z$ stay bounded independently of $M$.

These two positive preimage rules are choices, never two credits on one unit. One may preserve a previous family while testing the second rule on other probes as detailed below.

## 6. Repeated raw minors and disjoint choices

Use the $`tm`$ positions $`D_{hj}`$ above on one path. At each stage use one anchor bit $o$, a set $`J_0`$ of $`p=\lfloor d/4\rfloor`$ data labels and the remaining labels for tags. Use nonempty tag subsets $F$ different from the projection of $`P_h`$ to the tag labels. Distinct tags give disjoint sets of masks. All masks used below differ from $`P_h`$. The positive multipliers tie, so concatenate whole blocks in the specified order for each list. Empty data give a starting use, and the endpoint marks below are fixed disjoint probes with the indicated single hits. Use the same choices of continuations for repeated masks, for example the suffix of $P$.

**A common diagonal.** Reserve $`K=\lfloor 2^{d/64}\rfloor`$ tags. For each, make a block of starts
```math
 A_{ij}=F\cup\{o,i,j\},\qquad i,j\in J_0,\quad i\lt j,
```
in any order, followed by end $`Y=F`$ marked with data $`\{o\}`$. Every start hits this mark once. Take the product in the second term of (10) at gate $`(i,1)`$ and data choice $`(j,1)`$. Its price factor requires **both** data bits in the start. Among the displayed starts this occurs only at the named pair. Its column factor is $`1+x_i x_j`$ since $`V_i=0`$. Thus on the actual averaged preimage the $`s=\binom p2`$ named positions give the diagonal
```math
 \lambda c(1+1/N_0)\,I_s.                                       \qquad (17)
```
Here the payload substep is fixed on a list and one may take a single sufficiently large multiple throughout the tree. With different multiples (17) has the corresponding positive column scales. No change of basis is needed. Erasing entries smaller than one does not disturb this minor. Dividing the columns by their total payments preserves its rank. Cycle through the pairs in successive blocks and choose that switch. One such switch per block gives disjoint intervals. Sending each unit entirely to its named position gives each one at least $`\lfloor K/s\rfloor`$ from each source. The selected columns already contain all $s$ directions. The *same* named positions work for every source.

**Forcing spread on these lists.** Suppose $`a\le n^3`$. On all the switches away from the path endpoints only
```math
 A_0=a+2d(2d+4)+td
```
physical positions can pay. The last term comprises the negative data toggles of $W$. All other $W$ payments vanish at the chosen terminal columns. No assumption on $b$ is needed here. Put $`k=\lfloor d/(64\log_2(2A_0+2))\rfloor`$. For each subset of at most $k$ of those positions reserve $K$ more tags, all distinct. This fits since there are at most $`(A_0+1)^k\le2^{d/64}`$ sets. For each such tag take the masks $`F\cup S`$ with $`S\subseteq J_0`$ of size $`\lfloor p/2\rfloor`$. Color each mask by the support on the given subset of its actual negative multipliers at this substep. There are at most $`2^k`$ colors and at least $`2^p/(p+1)\gt2^k`$ masks eventually. Take two of one color, the earlier as start. Mark the end by one data bit in the start minus the end. This is a disjoint unit switch and no position of the given subset can pay. Any positive start coefficient there is also positive at the end, whose optimizer has zero slack there. This is CHECK's exclusion principle on actual positions.

Choose all these switches before splitting. Outside every set of at most $k$ recipients the total from the source is at least $K$. Therefore more than $k$ recipients get at least $`K/(2A_0)`$ each in every split. This is exponential, with a different exponent from CHECK's historical guarantee. In particular this holds for the split using just the $`2d`$ reserve positions. It also holds when using (17) in the first blocks and reserves in the rest. The two sets of blocks are disjoint. The $s$ named positions in (17) are not forced in every split.

**Keeping earlier marked columns.** If starting from a polynomial pair, one can retain an original good path and its original CHECK-selected disjoint comparisons simultaneously as separate probes. Choose a good path with at least $`d/4`$ absent data bits in each mask. These paths exist since the probability of more than $`3d/4`$ present bits at some stage is at most $`t2^d3^{-3d/4}`$. For each stage exclude from the new tags the projections of every start and end mask used by those earlier comparisons there. The specific [CHECK block construction](../pr-check/review.md#3-selecting-the-same-rows-and-excluding-every-small-recipient-set) uses at most $`2^{d/64}\lceil2^{3d/64}\rceil`$ intervals per list. Even after multiplying by $`2m`$ this excludes a negligible fraction of the tags. For each path mask choose a separate disjoint data probe for the $D$ uses. At most two old comparisons per old list there touch the path mask, plus the selected path uses, leaving ample choices among $`2^{d/4}`$ data sets. Use the unshifted positive rule on old witnesses, the shifted rule on the designated new ones. Use unshifted columns elsewhere. The old demand and order survive. Newly retained uses can be inserted without spoiling disjoint intervals. No assertion that the old families exclude every new recipient follows from preservation of their old witnesses.

## 7. Scope and verification

For old $Q$ a point take $`a=0`$. In the supplied negative lift under the chosen multipliers, the union for heavy payments from any disjoint lists on $P$ lies in the $`O(d^2)`$ positions above. At most two exceptions per list can use the path mask by [the crossing test](crosses.md#3-forcing-large-crosses-at-every-legal-scale), hence they contribute at most two units. Even the favorable choice of a different off-path switch per block cannot enlarge this union. This satisfies the all-price identities and gives actual simultaneous reuse on a prescribed path. It is **not** a cheap pair.

To see the full cost, pair off the $n$ bits, penalize the square of each paired difference and the odd leftover bit, if any. Pair the two low bits of each register together. On $`g_{hi}`$ this evaluates to $`-1`$ and on $`v_h`$ to $`1/2-|P_h|`$. To remove any ties on $W$ perturb generically within the linear functionals vanishing on the duplicate-word face. Indeed $D$ changes a single bit without its partner. A pure pair direction on two different pairs violates equality of the copied products. A pure pair within a pair violates equality to its singles, and a pair involving the fixed spare violates its zero. Thus none of these directions is in the span of that face. Avoid finitely many hyperplanes with a small perturbation preserving the strict losses on all other words. Both added polytopes have unique optimizers. The negative face of (8) is then a translate of the scaled duplicate-word face, projecting after rescaling to $`C_{\lfloor n/2\rfloor}`$. [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) forces exponential full cost. This restriction also removes the two additions for general $Q$ while leaving a potentially nontrivial old face. The argument does not cover all re-encodings.

The first missing implication for the unrestricted bound is a way to produce many **different** recipients outside the shared positions, using, for example, alternate paths on the same lift. The old $a$ terms in (13) cannot be discarded in applying this test to an arbitrary pair. The [midpoint issue](crosses.md#controls-comparisons-and-checks) is respected by keeping one set of columns and specifying a split per switch, without assuming any price-independent routing. No crossed-zero or incidence estimates are added to one another. The tested rank signal can recur on identical coordinates even with all positive losing columns present. Neither this nor a small chosen split excludes a successful operation after redesign.

**Verification.** [Exact arithmetic](alignment.py) checks 21,840 flag and data readings, 524,288 full entries with independent words and box and flag choices, 1,008 matched tests with shared normalized vectors, 432 entries of 48 repeated scaled minors on the $`n=24`$ layout and 6,912 displacement checks. The smaller entry tests use doubled prices and factor out the common $`\lambda`$ from the target and $Z$ portion. [Lean](Alignment.lean) checks the reserve, refund sign, (11), the refund identity and the pair-difference step. With Lean 4.19.0 and trust zero the five declarations report only `propext`, `Classical.choice` and `Quot.sound`. The geometry, product counts, physical lift extension, switches and joint selection are hand arguments with no independent verdict. The earlier [search record](crosses.md#controls-comparisons-and-checks) and the pinned comparisons above apply. No priority determination.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-register
python3 -B "$d/alignment.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Alignment.lean")
node graph/github_math.cjs "$d/alignment.md"
```

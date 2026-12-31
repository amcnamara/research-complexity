# When a failed cut survives all the splits

**CUT · [recourse](../../../../../../OBLIGATIONS.md) · countertest and controls.** A shared addition to a genuine pair can produce a bad split while preserving every old opportunity to pay. For a stronger test, keep **every register price** at fixed banks, all translations and an actual pair of lifted polytopes. Require the sum identity on those prices only, plus containment at every price. In this relaxation a small cut can survive even arbitrary optimal dual choices and scaled padding on paths specified before the presentation. The construction fails an explicit price outside the experiment. It leaves the [unrestricted decision](../../../../SPRINT.md) open.

## 1. The old payments can still be used

Use the notation and common columns of [the cut argument](cut.md) at `844ebd73eb356ae8a7cbff358c1feb0fdb336bdf`. For an actual pair $`R=C_n+Q`$ of widths $`a,b`$ in the full real model, add a common summand with a lift of $c$ inequalities. Pay $`a+b+2c`$ for product presentations. Fix prices implementing the successive minima on the summand too. At each end take its terminal optimizer and use the same added preimage in the old negative and translated positive columns. Use product multipliers. The new part pays zero at the end price. Every old retained positive witness survives and the entire negative table is the sum of the old and added tables.

Fix the old sources, orders, switch universe, caps $`L,B`$ and the same amount threshold $s$. Write $`F_{\rm old},F_{\rm new}`$ for the optimal selected counts, allowing both the disjoint families and shares to change on these lists. Then

```math
                 F_{\rm old}(s)\le F_{\rm new}(s)
                 \le F_{\rm old}(s)+cB .                             \qquad (14)
```

The old terms cover every demand separately, proving the first inequality. Conversely delete the selected edges into the new block, losing at most $`cB`$. Keep all old shares of every switch. The remaining old capacities sum to at least its deficit, so fill the deficit from them. All selected old edges survive, including those exactly at threshold. In a cut, the omitted old payments are literally $`\beta_{w_e\ell}z_\ell(q_e)`$ for old $`\ell`$. Suppression of these entries after normalization does not remove their raw capacity. See [DESIGN's scaling identity](../pr-design/deletion.md) at `c4bf3a2e3063d6b783dc3f4251d825f003a8e82f`.

This applies also to the [earlier alteration](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-113034-separated.md) at `55c00c3a1a8808b606add2e417e9718e2b0c3c2f` when testing inherited switches. It does not assert that the special new representatives there are inherited. [REGISTER's cross-stage guards](../pr-register/crosses.md) at `0118ce689ba69a5a81c6c5ac2207be2afb92bfd4` can make the interaction in the energy test one. They still cost only their number of added rows times $B$ in (14). Likewise [CYCLE's shift](../pr-cycle/payers.md) at `3bc026cf48c6c5f91a76b0115b8f59da670267d6` gives new unit-paying positive positions. The weight-one register bit has zero single coefficient in $`F_j`$, its pair with $`y_j`$ has coefficient one and the negative of its pair with a data bit reads that mask bit. Thus a single hit backs the shift at a data toggle of length at least one. The old terms remain present, but old coverage of the **new** unit demands is not implied by (14). The comparison excludes wholesale redesign, a change of source witnesses and extra switches admitted by a lower retention threshold.

## 2. Every register price, with a missing direction

Use the fixed-bank version of the REGISTER box, also evaluated in [JOINT's table](../pr-joint/path.md) at `60067bfc060b26f3dc9fa486c4ef8b1640997756`. Coordinates $`l_h,b_h`$ are the weight-one and weight-two bits of register $h$. Write $`E_s,E_{s,i}`$ for coordinate vectors. Take the old negative body to be a point at zero, and put

```math
 Q=Z=\sum_{h,i}[0,Mg_{hi}],\qquad g_{hi}=E_{b_h}/2+E_{l_h,i},\qquad
 M=64(d+1)^2.
```

Here $`d,m,t,r`$ are exactly the register dimensions of the [sprint](../../../../SPRINT.md). The product cube uses $`a=2td`$ inequalities. Its vertex $`q_V`$ chooses endpoint bits $`V_{hi}`$. The readings at stage $h$ have values $`1/2-A_i`$ and $`2-2A_i`$ respectively on $`g_{hi}`$ for $`F_j,G`$, and other stages vanish there. Thus the optimizer at a leaf matches the entire leaf, with a unique endpoint choice. On a sibling comparison the actual negative loss is $`M c_e |A\triangle V_h|/2`$, where $`c_e`$ sums the current payload weights. Earlier coordinates agree. On general crosses use every visited stage with its actual mask, its payload weights and its closing weight. These are the actual nonnegative products of the cube lift.

We build a polytope $`\widehat R\supseteq Q+C_n`$ with the correct minima on the **entire branching tree** of ordinary register prices, including all continuations. Use any previous-price weights at least two, in particular sufficiently large choices. The estimates work for every permutation of the payload readings. First take the finite basis of all cumulative prices with each previous weight exactly two. A cumulative price with larger weights is a nonnegative combination of the basis prices on its branch. Indeed at a step of weight $`c\ge2`$, the excess over the basis price is $`c`$ times the preceding excess plus $`c-2`$ times the preceding basis price. All those prices have a common optimizer on the true sum. Consequently exact minima and inclusion for the basis imply exact minima for all the indicated prices. The changes in lexicographic weights need no further rows.

### A factorization that works on all branches

It suffices to treat $`F_j`$ and $`G+2F_j`$, where $j$ in the latter is the last payload index in the chosen order. The close absorbs twice the final reading. To allow all orders, index that combined loss by $j$ too. Put $`v=V_h\cdot x`$, $`u=u_h`$ and let the elementary phase be

```math
 f(z)=\alpha z^2+(c-\gamma y_j)z,\qquad
 (\alpha,c,\gamma)=(1/2,1/2,1)\ \text{or}\ (2,1,2).
```

At the sum column $`q_V+p(x,y,u_{\rm all})`$, take the target loss $`f(v-u)`$ at the **column** mask as one column factor. It is nonnegative at every integer argument. For each mismatch $`A_i\ne V_{hi}`$ put $`\sigma=A_i-V_{hi}`$, $`s_i=\sigma x_i`$. The box loss at that bit is $`N_\sigma=M/2`$ for the first phase and $`N_\sigma=M(2-\sigma)`$ for the second. Add

```math
 \begin{aligned}
 &N_\sigma+s_i(\alpha v-2\alpha u+c)-\alpha d-\gamma\\[0pt]
 &\quad+\alpha\sum_{k=1}^d
  \left(A_k(1+s_i x_k)+(1-A_k)\right)
       +\gamma(1-s_i y_j).                                          \qquad (15)
 \end{aligned}
```

This is $`N_\sigma+s_i(\alpha(A\cdot x+v-2u)+c-\gamma y_j)`$. Summing uses $`\sum_i s_i=A\cdot x-v`$ and gives exactly the correction from $`f(v-u)`$ to $`f(A\cdot x-u)`$ plus the cube loss. Every term displayed in the second line is nonnegative. The first line is nonnegative since $`0\le u\le 2d`$, $`0\le v\le d`$, $`|s_i|\le1`$ and $`N_\sigma\ge16(d+1)`$.

Split each sign by requiring the corresponding bit on the row and the opposite bit on the column. For fixed sign $`s_i`$ is then read by the column. The first line takes two column factors, one for each phase type. The sum takes two per data index, using row weights $`\alpha A_k,\alpha(1-A_k)`$. The final term takes one per payload index with row weight $`\gamma`$ at the selected index. With the $`2m`$ column-mask losses the width on **all** stages is at most

```math
                   b_0=t\left(2m+2d(2+2d+m)\right).                  \qquad (16)
```

Take the corresponding nonnegative weighted sums of row coefficients for cumulative prices. The column functions do not change. All words, even losing ones, are included and all nonvertex negative points are covered by convex combinations.

### Actual physical inequalities

Use a variable $`z_\ell\ge0`$ for each factor and impose, at every basis price $w$, the equation

```math
      w\cdot p-\min_{q\in Q}w\cdot q=\sum_\ell U_{w\ell}z_\ell .       \qquad (17)
```

Here $p$ is the output variable and $U$ the nonnegative left factor. The target minimum is zero. Add a single factor whose row coefficient is the left side evaluated at $`p^\dagger=E_{1,2}`$, the pair of two data bits. This coefficient is nonnegative because data-pair coefficients are nonnegative and $`0\in Q`$. Use this extra variable alone at value one to include $`p^\dagger`$, and set it to zero on the original columns. Bound every output coordinate by $`\pm(1+Mtd)`$ using $`2D`$ inequalities. Projection gives a nonempty bounded polytope of width at most $`b_0+1+2D`$. All generating sum columns lift by (15), so it contains the true sum. Equation (17) gives the opposite bound on each tested minimum, attained on the true sum. This is the elementary factor-to-lift direction of [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) for nested polyhedra. Its sandwich guarantee does not certify the whole sum identity.

The price $`x_1-x_{1,2}`$ has minimum zero on $`Q+C_n`$ and value minus one on $`p^\dagger`$. This explicitly exposes the missing hypothesis. The known exponential true positive cost in this box example also follows from [JOINT's duplicated words](../pr-joint/path.md#3-what-changes-when-more-rows-are-required). The outer width in (16) is $`O(n^3/\log n)`$, inside the cubic cap for large $n$ but already above the benchmark. The construction challenges a demand for a successful negative cut from the register constraints alone. A disjunction allowing a large positive width need not fail.

### Cut before padding and a different split after padding

Before padding take $`X=[I]`$ and all $`2td`$ physical negative rows as the recipient side. Excluded raw slack payments are identically zero. In fact for a switch at $h$ all terms outside that stage are zero. The cut costs at most $`2tdB`$ for **every** path, choice of witnesses, multiplier lists, split, interval selection and threshold. For $`I=tm`$, $`L=\Theta(n/\log n)`$ and $`B=o(n/\log^3 n)`$, this is $`o(IL)`$.

In the explicit lift (16) every disjoint probe at stage $h$, substep $j$, pays one on the column-mask $`F_j`$ factor for that stage. At its own terminal optimizer there are no mismatches. The earlier losses vanish and the new row weight is one. The same source works across all masks and the other substeps have distinct sources.

Now pay for the change

```math
 Q^*=Q+\lambda\widehat R,\qquad R^*=(1+\lambda)\widehat R,\qquad
 \lambda=n^9 .                                                     \qquad (18)
```

Use a product and a scaled output as in [DESIGN](../pr-design/pairs.md) at `b6ba8464f6fe6d1266a40069f21c8302a1d55814`, costing at most $`a+2b`$ for actual positive width $b$. This is [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9` with a scale. Both containment and all register minima persist. The failure at $`x_1-x_{1,2}`$ persists too, since the positive minimum there is negative before scaling.

Take the common negative terminal column with the cube endpoint and the positive preimage of $`q_V+p(0)`$. A translate by a probe $c$ on the scaled lift uses weights $`\lambda/(1+\lambda)`$ on that zero-word preimage and $`1/(1+\lambda)`$ on the preimage of $`q_V+c`$. The multiplier scales by $`1+\lambda`$, so the positive source still pays one. All these preimages work across all prices.

Reserve $`\lceil\log_2 d\rceil`$ data indices as tags. For each of the remaining indices $i$ use a different tag and order masks in consecutive pairs with that tag, first bit $i$ one then zero, all other bits equal. These pairs are disjoint within a source order. The unit source multipliers permit the tie order. Take the end probe with data $`\{i\}`$. The start hits it once. On the negative column, the $`(h,i,+,j)`$ payload factor in (15) has slack one at the zero word, with raw payment $`\lambda`$. Allocate the entire demand to it. Each such edge receives $`2^{d-\lceil\log_2 d\rceil-1}`$ units. Thus any $`L\le d-\lceil\log_2 d\rceil`$ is feasible with $`B=1`$. The very same comparisons also admit a bad split on the old cube rows. This control uses the zero word, not the averages in the next section. The new recipient block in (18) costs a copy of the positive lift.


## 3. A cut that persists after scaled padding on prescribed paths

Fix a nonempty list of $p$ complete mask paths **before building the presentation**. We give a second outer lift at the same fixed banks and scales. It still includes every translated column, satisfies (17) at all basis rows on **all** branches, and includes $`p^\dagger`$. Its size is at most

```math
 b_1=b_0+1+2D+p(C+6td),\qquad
 C=12td+t+2t(m+1)+2d(2d+t+m+2).                                    \qquad (19)
```

On every prescribed path, at every payload price on any sibling, **all** optimal multipliers on this lift vanish on a designated block of $`b_0`$ physical rows. Consequently in the supplied product presentation (18), every comparison on the prescribed paths has zero negative payments off a common set of size at most

```math
                        2td+1+2D+p(C+6td).                          \qquad (20)
```

This holds for every optimizer, all lifted columns, all dual choices, all disjoint lists and every split. It includes the average in [DESIGN's experiment](../pr-design/pairs.md#fix-columns-before-selecting-any-switches) at the stated $`\lambda=n^9`$. There are genuine terminal witnesses for that experiment. At the cube optimizer $`q_V`$, each $`q_V+c_V(X)`$ with matched registers on data $X$ belongs to the outer body and wins every price of that branch. Thus $`(1+\lambda)q_V+\lambda c_V(X)`$ lifts to the product. Taking the same convex average across prices preserves the conclusion. No restriction on the resulting positive preimages is needed.

**Classify the basis prices.** A sampled row at stage $g$ has preceding masks matching at least one listed path through $`g-1`$, and an arbitrary current mask. Assign each sampled row to one such path once. Use [JOINT's path factorization, Sections 1–2](../pr-joint/path.md) at `60067bfc060b26f3dc9fa486c4ef8b1640997756` for this class of rows, with its own copy of the $C$ positions per path. This author input is used only for the upper count in (19). Its old body is a point, $`N=td`$, $`2^r-1\le2d`$, and our $M$ is at least $`3d(2d+2(2^r-1)+1)`$. All previous weights are two. Its common columns cover all points of $Z$ and all target words. The factors there are keyed by the first stage where the column mask differs from the prescribed path. A deviating row corrects the target loss at that mask using the mismatch or an earlier mismatch reserve. The dependence on one path is why we pay one copy per listed path. Pad the lists with unused rows if necessary.

For the **other** basis rows use (16) in a disjoint block. Put zero row coefficients in the opposite blocks throughout. These choices give a common preimage for every original column, including all losing words. Add the coordinate bounds and the $`p^\dagger`$ factor from Section 2. The $`6ptd`$ correction positions below have column values zero on these original preimages. Simply putting the two factorizations side by side would leave open whether an alternative optimal dual could exploit the large block.

### A strict witness for each sampled optimum

A special column is indexed by a listed path $P$, a stage $h$ and an arbitrary mask $V$ at that stage. Take the target word zero and the cube point with bits

```math
 s_{ji}=
 \begin{cases}
 P_{ji} & j\lt h,\\[0pt]
 V_i & j=h,\\[0pt]
 1/2 & j\gt h .
 \end{cases}
```

It optimizes every sampled price following this prefix through the mask $V$ at $h$. Retain the ordinary sampled-block preimages, coordinate bounds and zero extra-point variable. Change all $`b_0`$ column coordinates in the other block to the **same strictly positive** number $`\delta`$. We verify feasibility for all the other rows at once.

For such a row $w$ at $g$, write $`A_j`$ for its visited masks. Its loss on this column is entirely from the box,

```math
               \sum_{j\le g,i}W_{wji}|s_{ji}-A_{ji}|,
        \qquad W_{wji}=M|w\cdot g_{ji}|\gt0 .
```

The strict signs follow from the payload readings. Write $`Y_w`$ for the sum of the row coefficients on the $`b_0`$ positions. Finiteness of the basis permits taking $`\delta\gt0`$ small enough that $`2\delta Y_w\le W_{wji}`$ for every listed positive weight on every such row. Zero sums need no restriction.

For path $P$ create $`6td`$ positions indexed by $`(j,i)`$, a bit $e$ and the three cases $`h\gt j,h=j,h\lt j`$. The column supplies $`|s_{ji}-e|`$ in the indicated case for this path, zero otherwise. For every path, the row initially supplies coefficient $`W_{wji}`$ for bit $`e=A_{ji}`$ and visited stages, zero otherwise. Because this row is outside the sample, it first disagrees with $P$ at some $`k\lt g`$. Mark one differing bit $i$ at $k$. With $`R_w=\delta Y_w`$ make two changes for this path.

1. For $`(k,i)`$ in the case $`h\gt k`$, lower the coefficient by $`R_w`$.
2. For $`(k+1,1)`$ in the case $`h\lt k+1`$, lower the coefficient by $`2R_w`$.

These are nonnegative row coefficients decided without the column index $h$. If $`h\gt k`$, the marked bit differs by exactly one. Otherwise the bit at $`k+1`$ differs by exactly one half. Exactly one deduction takes effect. Hence these positions pay the box loss minus $`R_w`$, and the strict block pays $`R_w`$. No sampled row uses correction coefficients. The same lifted column works in every equation (17). This is a second feasible preimage when a projected column already occurred. Only existence at the indicated optimum is required.

**Why reselection fails.** At the indicated price the loss is zero on this strict witness. For any optimal nonnegative dual the sum of its payments is zero on **every** optimal preimage. Each of the $`b_0`$ strict positions therefore has multiplier zero. The argument applies directly to all cumulative weights at least two, since the column still wins. It also works at the corresponding product optimum in (18), using the special column in the second factor. No choice of a different preimage elsewhere can revive any of these multipliers. In particular this proof does not assume uniqueness of dual witnesses.

Take $`X=[I]`$ in [the network](cut.md#1-common-data-and-the-cut) on any prescribed path. Use all cube rows and all rows outside the strict block as the recipient side $H$. Then $`I-|X|=0`$, every excluded physical payment is zero on every compared column, and the cut costs at most $`B|H|=O(BpD)`$ by (20). For the sprint quotas it is $`o(IL)`$ whenever $`pB=o(n/\log^2 n)`$. A fixed number of paths works throughout the requested cap range. For quadratic quotas the same ratio tends to zero if $`pB=o(n^2/\log n)`$. The supplied polynomial budget is $`2td+2b_1`$, below $`n^3`$ eventually for $`p=o(n)`$. These are cuts in the supplied lifts, with every inequality charged. They are not lower bounds on the minimum extension complexity of these bodies.

## 4. Scope of the countertest

The first outer lift permits a successful choice after padding. The second can preclude it on any prescribed small list of paths while keeping full branching for all **price equations**. This refutes the inference that the calibrated equations, common translations, polynomial budget and paid scaling suffice for a cap on any such prescribed path. It does not refute the existence of a good path chosen after seeing the presentation. Changing the lift can change the cut. Extending the proof to all prices would require the missing equality of bodies. Even the unpadded example can already be rejected by the single price in Section 2.

The genuine all-price examples have different quantifiers. [REGISTER's alignment](../pr-register/alignment.md) at `f92e0f7715f0c446c1383f4251d825f003a8e82f` supplies repeated physical minors together with positive witnesses and the CYCLE shifts. [DESIGN's auxiliary lift](../pr-design/shared.md) at `85c78756134e512c8f20a7486f1c179f09afbd64` localizes the second differences for one prescribed path. These examples preserve the old residual. A term independent of the data word disappears under second differences but can still finance new edges. Under scaling it contributes $`(1+\lambda)d^Q_w(q_V^0)`$ on the indicated columns. Setting the original body to a point in those genuine tests leaves an expensive true positive formulation. Our second test instead uses a polynomial outer presentation and rules out every alternative multiplier on its designated rows, at the price of the explicit failure outside the register objectives. No ranks from separate sources or stages are added in any of these comparisons.

**Evidence.** [Box.lean](Box.lean) checks the difference and refund identities, nonnegativity of the base in (15), the two reserve deductions and the strict-coordinate implication at positive scale. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact tests](box.py) cover 3,072 phase entries for one payload order, 1,536 cumulative crosses, 960 unit switches with 60 distinct padded recipients at scale one and 2,592 strict-witness crosses. The tests use the smaller sufficient scale $`32(d+1)`$ for the local identities. The positive rescaling, all orders, JOINT input, physical lift construction and asymptotic claims are hand arguments. No independent review.

For prior work use the [search record](cut.md#5-checks-and-attribution) and the papers and actual transfer limits above. The nested-polyhedra Theorem 1 was checked in the 16 May 2014 preprint and is used only in its proved-here construction direction. Both [the preprint](https://arxiv.org/abs/1204.0957) and [journal identifier](https://doi.org/10.1287/moor.2014.0694) were checked for references and citations. The same offline sources plus an OpenAlex update of 30 December returned incoming links but no S2AG reference links. Earlier coverage and priority remain open.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cut
python3 -B "$d/box.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Box.lean")
node graph/github_math.cjs "$d/box.md"
```

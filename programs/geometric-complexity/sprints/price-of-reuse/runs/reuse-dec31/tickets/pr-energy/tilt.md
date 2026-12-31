# Signed reconstruction can be expensive at unchanged payments

**ENERGY · [Slack](../../../../../../OBLIGATIONS.md) · author stress test.** A large signed reconstruction cost on given component preimages need not count physical positions. Two versions of this statement hold in the **same presentation** on a full tree after paid padding. The estimates apply to the *best signed coefficients* on the given readouts. In the second version one can even leave the lifted terminal averages, every raw payment on them and every allowed graph selection unchanged.

1. In [JOINT (14)–(18)](../pr-joint/many.md) at `44c1da91880bb871a68d6bd066969f918b492cfa` use one list for the full tree and one translation per prefix chosen **before the next mask**. The normalized sum of squares $W$ can be made arbitrarily large at every nonempty next mask, even after the permitted deletions.
2. In the separate proposed incidence test take [DESIGN's component averages](../pr-design/adaptive.md) at `42d91187e36af7a0418cebdeb1d03a87e68b59e1`. Permit a **different end after each step**, chosen after the start. The normalized squared cost defined below can likewise be made arbitrarily large even with entrywise error $`1/4`$.

The scale is arbitrary for each fixed $n$. Width does not depend on that scale. This is an obstruction to converting a lower estimate for an arbitrary supplied presentation and fixed component lifts into a physical count by bounding that estimate from above in terms of width. Optimizing the actual preimages remains a different question. No cheap all-price pair is assumed to exist.

## One pair and two uses of an average

Take any starting lifts of $Q$ and $`R=Q+C_n`$ of sizes $a,b$ in the [full model](../../../../SPRINT.md). Write $`\lambda=n^9`$ and take $`L\ge1`$. First apply padding with $L$ to get $`Q'=Q+LR`$, $`R'=(1+L)R`$. Then apply the prescribed padding with $`\lambda`$ to this pair. Put $`M=(1+\lambda)L+\lambda`$. The actual final bodies are

```math
               Q_*=Q+MR,\qquad R_*=(1+M)R.
```

Represent each appearance of $R$ by its supplied lift, replacing every inequality by an equation writing its slack as the sum of two new nonnegative variables. The two variables are the two physical positions. This is exact with free equations, affine output and arbitrary fibers. Cost across the final pair is $`a+4b`$, counting the two copies separately. Each original optimal multiplier goes on both halves times the scale of that summand. Their two payments sum to the ordinary payment for every choice of split. The same cumulative prices legal on $`Q,R,C_n`$ work for all scales, by separate minimization. We can fix the original multipliers before varying $L$. The construction preserves any benchmark sequence in order and eventually below the cubic cap. It may change a sharp finite budget.

For each full leaf $V$ fix one optimizer $`q_V`$ of $Q$ there. Use the same $`N=1+d+\binom d2+m(d+1)`$ matched words as in DESIGN. They have data empty, singleton or pair with zero payload, or empty or singleton with unit payload. Every register matches its subset count, and the spare bits vanish. Write $`c_s=c_V(X,y)`$ for the target vector of label $`s=(X,y)`$. All these words win the entire branch. Let

```math
 r_s=q_V+c_s\in R,\qquad \bar r=N^{-1}\sum_s r_s,\qquad
 q'_V=q_V+L\bar r,\qquad q^*_V=q_V+M\bar r .
```

Both $`q'_V`$ and $`q^*_V`$ win at their leaf on their respective negative bodies. Our two component grids in the final lifts are

```math
 \begin{aligned}
 \text{positive:}\quad &q^*_V+c_s=M\bar r+r_s ,\\[0pt]
 \text{negative:}\quad &(1+\lambda)q'_V+\lambda c_s
       = q_V+(1+\lambda)L\bar r+\lambda r_s .
 \end{aligned}                                                      \qquad (16)
```

The negative average is exactly $`q^*_V`$. The positive test at each parent uses the leaf given by the prefix and then all empty masks. Its menu has just the pair $`(q^*_V,\varnothing)`$, fixed before the current mask. The negative test uses the components for **all** leaves. No union bound over adaptive ends is needed.

### Common preimages

Choose one lift of every old $R$ point in use, identifying equal points. In (16) use the indicated convex mixtures in that lift after dividing by the sum of the two coefficients on $R$. Use a fixed old $Q$ lift of $`q_V`$ in the negative block. Only the division of each original slack between its nonnegative copies remains to be specified.

If two leaves differ, choose a stage and a singleton data word witnessing the different counts. The matched word for one leaf loses at the close on the other. All other target readings are nonnegative with simultaneous zero minima, and the close has strictly positive weight in its terminal price. Thus $`\bar r`$ for one leaf strictly loses at the other terminal price on $R$. Every designated point on either side, including the negative average, wins on its own leaf and loses on every other leaf. Equality of points across leaves on the same side is impossible. Within a leaf different words are distinct and their mean has fractional data coordinates. Repeated uses of a leaf at earlier prefixes require exactly the same points. Give each point one preimage, also when the full joined table lists it with another decomposition. The positive retained disjoint probes on that leaf lose at their paying step and are distinct from its matched grid. They cannot coincide with another leaf's matched points either, since their translation already loses there. All remaining points can be assigned preimages once, leaving the full lists intact.

## How the split changes the mixed differences

Suppress the leaf and old physical index for now. Let $`z_s\ge0`$ denote an original inequality slack on $`r_s`$, $`\bar z`$ its grid average and $`D^0`$ the $`d\times m`$ matrix of mixed differences of $`z_s`$ at $`(\{i\},e_j),(\{i\},0),(\varnothing,e_j),(\varnothing,0)`$, signs $`+,-,-,+`$. In particular $`|D^0_{ij}|\le N\bar z`$. In the new $R$ copy the unsplit slack is $`(T\bar z+z_s)/(1+T)`$, with

```math
 T=M\quad\text{on the positive side},\qquad
 T=(1+\lambda)L/\lambda\quad\text{on the negative side}.
```

In both cases $`T\ge L`$. Fix $`L\ge 16N`$. Choose a matrix $F$ with entries in $`[0,1]`$. Put $`\phi_s=F_{ij}`$ on $`(\{i\},e_j)`$ and zero on the other components. With $`\bar\phi`$ its mean, assign the two slacks

```math
 z_s^\pm=\frac{T\bar z+z_s}{2(1+T)}
       \ \pm\ \frac{T\bar z}{4(1+T)}(\phi_s-\bar\phi),
 \qquad D^\pm=\frac{D^0/2\ \pm\ T\bar z F/4}{1+T}.                  \qquad (17)
```

These are nonnegative and sum to the correct slack. Their averages are both $`\bar z/2`$. The mean lift is exactly the same as with equal halves, coordinate by coordinate. The formula for $`D^\pm`$ follows by mixed differences. For $`\bar z=0`$ both matrices vanish. The old $Q$ component is constant on this grid, so it also has zero mixed difference. In particular this modification changes neither the actual total losses at any price nor any physical payment on the negative terminal averages. The negative dual choices, positive witnesses, tie breaks, demands and capacity graphs can stay fixed as we change the negative component lifts.

## First decision · a fixed menu and arbitrary deletions

On the positive side take $`F=\mathbf1_d e_1^\top`$. Write $r$ for the number of positions on the full list, for instance $`r=a+4b`$ using separate factors. For each mixed matrix $`D_\ell`$ at the menu, each data coordinate $i$, and any orthogonal projection $P$ with $`P e_1=0`$,

```math
 \|P D_\ell^\top e_i\|_2\le\delta\|D_\ell\|_F,\qquad
 \delta=8N/L .                                                       \qquad (18)
```

Indeed the numerator is at most $`\sqrt m N\bar z/(2(1+T))`$. The first column alone gives a denominator at least $`\sqrt d T\bar z/(8(1+T))`$, and $`m\le 2d`$. Positions from the negative block are extended by zero here.

At $`A=V_h=\varnothing`$ the right side of JOINT (14) is zero and the best cost is **zero**. Otherwise take any $`i\in A`$. For any signed solution on the permitted positions, the slice at $i$ is

```math
                 \sum_\ell u_\ell (D_\ell^\top e_i)^\top=I_m .
```

The genuine elementary multiplier differences supply one such solution. Earlier active positions have zero slack on these prefix-winning columns, and changing the split preserves that zero. Even allowing all positions would give the lower estimate below.

After solving, erase any set $E$ with $`|E|\le\lfloor m/2\rfloor`$ from the count. Take $P$ to project perpendicular to $`e_1`$ and the erased $`u_\ell`$. Taking the trace after multiplication by $P$ and using (18),

```math
 m-1-\lfloor m/2\rfloor
 \ \le\ \mathrm{tr}(P)
 \ \le\ \delta\sum_{\ell\notin E}\|u_\ell\|_2\,\|D_\ell\|_F .
```

Cauchy therefore gives JOINT's normalized squared size

```math
 W\ge\frac{(m-1-\lfloor m/2\rfloor)^2}{dm\,r\,\delta^2}.              \qquad (19)
```

This is uniform over the signed solutions and deletions on the given columns. It holds on every stage of every path with nonempty masks, whose probability is at least $`1-t(2/3)^d`$ in the path law. Only a single pre-mask menu per parent has been used.

## Second decision · different ends after the mask

Use [CUT (26)](../pr-cut/adaptive-cut.md) at `9a6d2e431fd2697e1a6ebd8b745cb81326ed0531`, including **unnormalized** mixed differences. In (17) on the negative side take $`F=h\mathbf1_m^\top`$, $`h_1=1/2`$ and $`h_i=1`$ for $`i\gt1`$. Each $`D_{p\ell}`$ is now the single column indexed by the payload of source $p$, on this source's own end leaf. Its distance to the line through $h$ is at most $`\delta\|D_{p\ell}\|_2`$: the norm of the first term of (17) in that column is at most $`\sqrt d N\bar z/(2(1+T))`$, and the entire norm is at least $`\sqrt d T\bar z/(16(1+T))`$. This holds at every leaf regardless of how the step's end is selected.

Every nonzero ternary difference $`x_p=A-v_p`$ has maximum-norm distance at least $`1/3`$ from that line for $`d\ge2`$. Indeed an error strictly below $`1/3`$ for $`ch`$ would force $`|c|\gt4/3`$ if the first entry is nonzero, impossible at every other coordinate. If the first entry is zero it forces $`|c|\lt2/3`$, impossible at any nonzero entry. Distinct sibling masks give exactly the required nonzero difference.

For $`I=tm`$ sources use any sets $`E_p`$ of available positions, including the raw unit incidences of CUT, and write $`R_\ell^2=\sum_{p:\ell\in E_p}\|D_{p\ell}\|_2^2`$. If $`\sum_{\ell\in E_p}\eta_{p\ell}D_{p\ell}`$ approximates $`x_p`$ within $`1/4`$ in every entry, the triangle inequality gives

```math
 1/12\le \delta\sum_{\ell\in E_p}|\eta_{p\ell}|\,\|D_{p\ell}\|_2
     \le\delta\sqrt{a_*}\left(\sum_{\ell\in E_p}\eta_{p\ell}^2R_\ell^2\right)^{1/2}.
```

Here $`a_*=a+2b`$. The first inequality uses maximum norm bounded by Euclidean norm on each error from the line. Sum the squared estimate over sources and minimize. The resulting normalized cost is

```math
 C=\frac{1}{Id}\min_\eta\sum_p\sum_{\ell\in E_p}\eta_{p\ell}^2 R_\ell^2
       \ \ge\ \frac{1}{144d\,a_*\,\delta^2}.                          \qquad (20)
```

This lower estimate has no menu restriction. The feasibility assertion for the unit incidences uses the actual price identity. Every original coefficient pair is equal and the tilt cancels, so $`\sum_\ell\beta_{p\ell}D_{p\ell}=-\lambda x_p`$. Discarding all raw entries smaller than one costs at most $`a_*N/\lambda\lt1/4`$ in each normalized coordinate for the stipulated polynomial budget. Alternatively for fixed finite data choose $L$ sufficiently large. Every slot with a positive old multiplier and nonzero mixed difference has raw value $`M\beta^{\rm old}_{p\ell}\bar z_\ell/2`$, hence is eventually retained. Zero multipliers and zero differences need no retention.

The existence of simultaneous legal switches under the budget invokes the cited adaptive arguments conditionally. For any proposed benchmark sequence, both intermediate and final costs fit their respective bounds eventually. The algebraic conclusion itself applies whenever the indicated starts and ends exist. If one additionally requires nonexceptionality as in CUT Section 2, its span test is on the actual chosen component readings and can change with the split. One can exclude the union of the two exceptional sets in the same counting argument: each count in (27) has strict exponential slack below $`2^{d/32}`$, enough for a factor two. The payment graph itself was unchanged.

## Which modifications survive?

**Thinning.** As in [the compatible cancellation test](marks.md) at `964edf491e816c7d49e009f6bb415a8c58d61b87`, take one scalar $`s_\ell^V\in[0,1]`$ per position and grid, shared across its component words, payloads and tested rows. Require preservation of the mixed sums for every relevant cumulative row. This suffices for the elementary identity too by taking differences of the cumulative rows. The new readings are $`s_\ell^V D_\ell^V`$. Both directional bounds are homogeneous, including at zero. Hence (19) holds for every surviving signed solution. Use the new $`R_\ell`$ for (20), which only compares an incident norm to that position's total. Even arbitrary subsets of incidences are covered if reconstruction remains feasible. These are subpayments on the original list, with no assertion that a thinned column is an actual feasible lift. Component-dependent scalings need not preserve the mixed identity or the directional bounds. Choosing a different scaling at every step need not give a common matrix for (19).

**Removing the artificial size.** Keeping the bodies, menu, old preimages and multipliers fixed, choose the two halves equal at every component. This retains every negative average exactly. For (19) the mixed matrices scale as $`1/(1+M)`$ and the genuine elementary coefficients scale as $`1+M`$. For (20) the matrices scale as $`\lambda/M`$ and the genuine coefficients divided by $`\lambda`$ scale as $`M/\lambda`$. In both cases the squared sizes of these solutions stay bounded independently of $L$ for fixed $n$ and the starting lift. For (20) all needed positions are eventually present as just shown. One can change only the negative component splits in the second test, keeping **all** positive choices. Even the normalized payment vectors at the negative averages are identical. The preimage change is a modification of the mixed readings, not a signed optimization on the previous readings.

**A different pre-mask menu.** There is also a choice with bounded size in $L$ on the *same* positive preimage list. For the same empty continuation, replace $`q^*_V`$ by $`(1+M)q_V`$. This is eligible since the zero word also wins all these ordinary readings. The new positive columns are $`M q_V+r_s`$. Choose their positive preimages with equal halves, mixing old lifts at $`q_V`$ and $`r_s`$. The old point $`q_V`$ in $R$ uses the zero word. For sufficiently large $M$ the new columns avoid all tilted ones. Indeed $`q_V\ne\bar r_W`$ for every leaf $W$: the latter loses at $V$ if $`W\ne V`$, and for $`W=V`$ the average target data is nonzero. There are finitely many points, so a nonzero difference of these leading coefficients cannot be offset by bounded word shifts for large $M$. If two new columns coincide, then for sufficiently large $M$ their leading old points are identical, and so are their added words. Identical old lifts then give identical new preimages. One can therefore specify these extra preimages initially. The same cancellation of scales as for equal halves bounds (19)'s tested size independently of $L$ on this alternative menu.

Thus the two lower estimates do **not** imply an upper bound on the best achievable sizes as functions of $n$. They also do not invalidate JOINT's large-tree lower estimate or CUT's sufficient criterion. In particular a good upper estimate after joint optimization of the presentation and actual columns could still change the unrestricted cost. Neither that estimate nor a new unrestricted lower bound is proved here.

## Nonvacuity and verification

For an explicit expensive instance use the [labeled simplex control](register.md#nonvacuity-and-limits) at `72e4b560cd85d5e006c5542876050c73a12a83a1` as the **starting** pair. Its old $Q$ is the high-bit box. Choose a terminal corner per leaf. Use the path with mask $`\{1\}`$ at every stage and the empty sibling with all other stages fixed. Prescribe one switch per step, with empty data at the start and singleton one at the end. Both probes have the specified earlier counts, current register one, unit payload and zero later registers. The old negative cross losses on the two translated labeled vertices are at least one by the segment signs. Add the redundant inequality summing the two corresponding simplex coordinates for each switch. With $b$ now counting the old positive list including those inequalities, give it old multipliers $`1/b`$ then $`1/(2b)`$ at its two prices. On any touched simplex coordinate the total subtracted is at most one against a loss of at least one. The remaining multipliers are the nonnegative residuals.

For either final positive probe use the old convex mixture of the matched mean lift and its labeled simplex point in ratio $`M:1`$. Use equal slack halves at that probe. The price multiplier on each copy has gained the factor $`1+M`$ and its slack is at least $`1/(2(1+M))`$. Thus even at the end each copy pays at least $`1/(4b)=1/(2b_*)`$ in the right order, with $`b_*=2b`$. This gives legal switches sharing the same final terminal averages as (20), with the demand cover at the negative lift guaranteed by the original gap comparison. The artificial size can grow at these switches. No assertion that this exponential-width example passes CUT's nonexceptionality or has a cheap starting pair is intended.

The closest control is [JOINT Section 3](../pr-joint/many.md) on changing the mixed basis on a restricted tree. Here the freedom is in the lift of a fixed component point. It applies to **all** paths at a supplied menu and separately to the adaptive incidence cost. [REGISTER's prescribed paths](../pr-register/contact.md) at `ff8d72f7f562645bdc0a08a1307c87962ac49097` have different quantifiers. The adaptive input and these extensions are author arguments. The [earlier independent review](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f` does not certify them.

[Exact replay](tilt.py) checks 998 positive slices and 1,246 negative columns for concentrated slack vectors on the small component grids, including preservation of the averages, and all 728 nonzero ternary differences on six bits. The width accounting, common preimages, trace projection, incidence bound and alternative choices are hand proofs. No independent verdict or priority claim.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-energy
python3 -B "$d/tilt.py"
node graph/github_math.cjs "$d/tilt.md"
```

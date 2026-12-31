# Joint cost at a largest admissible space

**CHECK · [signed](../../../../../../OBLIGATIONS.md) · confirmed in the assigned scope.** Start from any largest admissible space in the obstructed branch. Recovering $q$ missing bottom proposals together costs exactly $`2q`$ new comparisons and $q$ new outside dimensions. Allowing changes on the entire inactive region preserves the lower bound. A child within the full budget must discard at least $`r-B`$ independent prefix directions. The unrestricted rates for both the scalar graph and the two lifts remain open.

I reviewed [ir-block](../ir-block/result.md) at `3187fd946dcdeea8b30e05a2f79b70f0cba5e9b8`, specifically [the construction](../ir-block/patch.md) and [the simultaneous test](../ir-block/maximum.md), Sections 1–3 and 5–6. This verdict excludes the optional implementation retaining every position, the proposal swaps and the general sufficient rules in `glue.md`. I had previously reviewed strict bypass, zero pins, signed probe lists and the frozen prefix. I froze the sharing, local restriction, integer budget and discard tests on the new statement before seeing its proof.

One placement detail matters. The pinned construction makes its common input change **after** the two projections in the child. This is a legal charged rewiring with identical scalar output in each execution. Section 2 also gives an independent version with a single common input at the external terminals of the unmodified directional executions. It costs three more parent comparisons and keeps the stated orders. The original price change cannot simply be moved there.

## 1. The two probes and the all-price identity

Let $`h_m`$ be the support function of the binary hull at all real prices. Start from any minimum graph, count each physical maximum once and write $`M=G(m)`$ for its size. Fix an integer $`C=\Theta(M)`$ with $`C\le M`$. A direct compressed child of size at most $C$ settles the first alternative. Otherwise the unshifted test below uses a larger equivalent parent. Section 6 treats shifted proposals on the original minimum separately.

Write $`D_j=j(j+1)/2`$, $`D=D_m`$, $`k=\lceil 2\log_2(m+1)\rceil`$, $`n=m-k`$, $`a=D-D_n`$ and $`p=\lfloor n/2\rfloor`$. The hull uses binary singles and unordered distinct pairs. Scaling every wire at price $`tw`$ by $`1/t`$ as $`t\to+\infty`$ removes biases and any bounded uniform absolute error. All remaining maps are linear or physical binary maxima. Write $`H(v)=\max(0,v)`$ and use the second slot plus the hinge of the gap, with signed bypasses and arbitrary sharing.

Choose the spanning list $`0,e_1,\ldots,e_p`$, taking just the first two probes and base weight $`-1`$. For probe $`j=0,1`$ substitute the prescribed completion $`z=jx_1`$ at the low register bit $z$ and zero at all higher bits. Let $`T_j`$ extend the resulting retained price by zeros. This is linear after reducing binary squares. On the normal cone the completed score is always zero because the origin wins. Thus $`T_j`$ kills the center, by evaluation on singletons and doubletons. The ordinary right derivative on retained prices gives $`h_n`$ since every retained word is completed. A strict comparison passes its winning derivative and a tie takes the maximum. This works for all directions with one fixed graph.

**Retractions.** I checked [simplex Section 2](../ir-internal/simplex.md#2-make-two-directional-inputs-agree-at-zero) at `89754e41e1547341321780aa8361183a4a5e91d9`. The residual $`w-T_jw`$ has $a$ free auxiliary coordinates. The basis there consists of the square price $`q_j`$ perturbed by $`1/(2a)`$ times each free coordinate residual except $z$, and a last price with the negative sum of these perturbations. Each perturbing residual scores a difference of bits. The unit gap off the completions survives, and every basis price vanishes on them. The coefficients $`\beta_l`$ sum to $`-w_z`$ and each other coordinate determines $`\beta_l-\beta_{\rm last}`$. Thus the basis is invertible. At its own square all coefficients equal $`1/a`$.

With $`c=2H(\min_l\beta_l)`$ replace each coefficient by $`\beta_l-H(\beta_l)+H(\beta_l-c)`$, keeping $`T_j w`$. For $`c=0`$ this changes nothing. For $`c\gt0`$ both lists of coefficients are nonnegative, so the prescribed completion is optimal for each fixed retained word before and after. The map preserves $`h_m`$ everywhere. Near its own square it is $`T_j`$ by strict slack. Near the other square some coefficient is negative because the residual is positive on a competing completion with $`x_1=1`$. Each map costs $`(a-1)+1+2a=3a`$ comparisons.

Apply them in order zero then one. The centers map to zero, and each derivative passes $`(u,0)`$ unchanged, as does the base. Compute the control $`A=H(\alpha)`$ and $`A'=A-\alpha`$ from $`\alpha=-w_z-w_{x_1z}`$ on the original price. Just $A$ is positive at the first center and just $`A'`$ at the second. Both directional increments vanish on the retained input. The assertions hold throughout sufficiently small relative neighborhoods, allowing generic choices after construction.

**Pinned common input.** At this point insert $`\ell(u)`$, copying retained prices and putting $`-H(u_{y_1}/3)`$ at all register singles and $`x_2z`$, with zero elsewhere in the auxiliary coordinates. Charge the one shared hinge, giving $`b_0=1`$. Here $y$ denotes the selected labels among the other retained bits. Register zero attains the original score and no completion improves it. The ordinary part now starts at zero at both centers, and the controlled comparisons below reproduce ordinary maxima in each separate run. Thus all three return $`h_m(\ell(u))=h_n(u)`$ on every price. The unshifted proposals use their actual gaps **after this same paid preparation**.

## 2. Checking the external input convention separately

At the raw input the previous penalty could reduce the required score at the second face. Put $`u_{x_1}=2`$, $`u_{y_1}=3`$, other prices zero. The true child scores five. Imposing the penalty before the derivative with $`z=x_1`$ gives four.

For a literal common direction at the external input, keep the same two selected probes. Replace the extra $`x_2z`$ penalty by a rebate on $`x_1z`$. Let $P$ be the price with score

```math
 -\sum_{\rm high} z_l-z+x_1 z,
 \qquad \ell^+(u)=(u,0)+H(u_{y_1}/3)P .
```

This score is everywhere nonpositive and vanishes on **both** completions. Thus the external input works for the base and the two selected directional supports. It also leaves the raw control increment zero. To transmit it through the retractions, make the following change to the **parent**. Compute $`h=H(w_{y_1}/3)`$ once on the original price. After each retraction add $`\min(c,h)P`$ using that stage's cap. This costs one shared hinge and one minimum per stage. When the cap is positive the corresponding completion already achieves the optimum, so this addition preserves the scalar. Otherwise it is zero. Neither stage changes the $`y_1`$ single.

On $`\ell^+(u)`$ the residual is a nonnegative multiple of $P$. Each cap is zero, since $P$ vanishes even on a word outside that stage's completion set while every basis element is strictly negative there. At its own center the stage has positive cap and $`h=0`$. Locally it acts as $`T_j w+hP`$, so its derivative restores exactly $`\ell^+(u)`$. At the opposite square it is locally the identity. If the first stage has already sent a center to zero, the second stage at zero passes the lifted direction by homogeneity. This proves the claim for the actual composition. Both centers are still sent to zero. Both selected derivatives and the base use the same external direction, with no intervening child rewiring.

In what follows use either convention consistently, including for the initial direct-child test. In the external version the reference price has the same rebate in place of the extra penalty, and its trimming radius follows that entry. The count of hits in the initial stages may change. Their hinge proposals may all be omitted.

## 3. A large generated prefix with an affine restriction

Use $s$ other retained labels $y$, taking $s$ largest at most $p$ congruent to three modulo twelve. Then $`l=\binom{s}{2}=2r+1`$ is an odd multiple of three, $`j=l/3`$ is odd, and $`r=\Theta(m^2)`$. Use the reference price $`w^*`$ with retained singles three on $y$, minus one elsewhere, retained pairs minus two inside $y$ and zero otherwise. Its auxiliary part is that of the chosen lift at this price. At the pinned reference the residual coefficient difference at $`x_2z`$ is $`-2a`$ for both maps. In the external version the difference at $`x_1z`$ is $`2a`$ or $`-2a`$. The coefficient sum is one, so both maps act as identities near the reference in either version.

The contribution of $t$ chosen $y$ bits is $`3t-t(t-1)`$, uniquely maximizing at two with margin one. Any outside retained bit costs at least one, and with just the two $y$ bits a nonzero register also costs at least one. Thus precisely the $l$ pair words win. For the transformed price $w$ put $`\tau=w_{y_1}/3`$, $`\delta=1/(16D)`$, $`v_i=w_i-\tau w_i^*`$ and

```math
 d=H\left(\tau-16\sum_i\big(H(v_i-\delta\tau)+H(-v_i-\delta\tau)\big)\right),
 \qquad w'_i=H(w_i-\gamma_i d)-H(-w_i-\gamma_i d).
```

Set $`\gamma_i=4/3`$ on the nonzero auxiliary entries of the lift and four elsewhere. For $`d=0`$, $`w'=w`$. Otherwise $`\tau\gt0`$ and $`\|v\|_1\le D\delta\tau+\tau/16=\tau/8`$, so twice the maximum perturbation of a word score is less than the scaled margin. One of the pair words wins. The fallback $`F=h_m(w')-4Dd`$ never beats the true support since each coordinate moves by at most $`4d`$. Taking the maximum over the pair scores and $F$ therefore works on all prices. Near the reference $`d=\tau`$, all trim hinges are strictly off, the old copy receives zero, and the fallback loses.

Let $`\phi(u)`$ be the retained trimmed vector after the lift. The whole trimmed vector equals the same lift of $`\phi(u)`$ because shrinkage commutes with scaling by one third and with sign reversal. In particular the positive part of the shrunk $`y_1`$ single gives the required new penalty amount after division by three.

**Surjectivity test.** For a requested $u$ increase each nonzero coordinate in magnitude by $c$, leaving zeros fixed. Call the result $`x(c)`$. At zero, four times the margin on this lifted input is at least $c$. At $`c=\max(1,u_{y_1})`$ the margin vanishes. Indeed either $`\tau\le0`$, or $`c/3\le\tau\le2c/3`$ and the $`x_2`$ single is zero or has magnitude at least $c$. Its distance from $`-\tau`$ is then at least $`c/3`$, forcing zero margin by the formula. Continuity gives an intermediate shift equal to four times the margin, hence $`\phi(x(c))=u`$. Choosing this root is only an argument about function independence.

Apply the original minimum directly to the chosen lift. Compress the signal list in order over raw child prices by replacing a dependent hinge by its linear expression in previous signals. This preserves every downstream value, including skipped connections. The cost $`d_0`$ is exactly the resulting dimension over raw prices, including the lift hinge. If $`d_0\le C`$ the first branch succeeds.

Otherwise the pre-tree trim and old-copy hinges, all tied at both centers, have identical actual gaps in the three child executions. Their unshifted proposals and common inputs span the pullback of all direct signals by $`\phi`$, including the trimmed coordinates and the lift hinge read from a trimmed register single. This pullback has dimension $`D_n+d_0`$ by surjectivity. It vanishes on an open neighborhood, so has trivial intersection with raw linear functions. Adding the common lift hinge to the raw span to form $L$ loses at most one further dimension. Thus there are more than $C$ independent ordinary proposals over $L$. Select the first

```math
 u=C-1-r-B,\qquad B=\lfloor r/2\rfloor
```

independent proposals in physical order. Here and below $u$ denotes the dimension. It is positive for large $m$ by $`C=\Theta(M)`$ and the [reviewed face bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. With $L$ they generate $`U_0`$. Every member is affine near the reference, since the lift, margin and trim hinges have fixed branches and the old copy vanishes there. This also checks the case in which an attempted choice of prefix would already contain the scalar. Here that is impossible by the local pair maximum.

## 4. Actual inputs, nominal savings and paid restoration

Arrange the $l$ two-label scores as leaves of a full ternary tree, grouping triples first. It has $j$ bottom nodes, evaluated before any upper node, and $r$ internal nodes in total. For competitors $b,c$ against a first child $`a_1`$ compute $`p'=c+J(b-c)`$ where

```math
 J(v)=H(H(v+A)-A+A')-A'.
```

At the root also take $`F+J(p'-F)`$ in place of $`p'`$. On the parent $`J(v)=H(v)`$ by splitting on which control vanishes. At both centers $v$ is zero. At the first center the inner gate is strictly positive, the outer tied, and at the second these statuses reverse. The control increments vanish. Both true derivatives and the base therefore apply the ordinary hinge, while the gatewise uncorrected combination passes its current argument. Each of the two positions is strict exactly once.

For $`f=p'-a_1`$ the last hinge returns $`Y=H(f)`$ at upper nodes. At the bottom use $`D_*=J(-f)`$, $`E_*=H(D_*-A)`$, and $`Y=H(f-2D_*+E_*)`$. The node outputs $`a_1+Y`$. On the parent $`0\le E_*\le D_*=H(-f)`$ gives $`Y=H(f)`$. The control in $`E_*`$ makes that gate strictly negative just at the first center. For $`d_-=H(-f)`$ I obtain the following last gaps.

| Execution | Bottom gap |
|---|---|
| Base | $`f-d_-`$ |
| Zero probe | $`f-2d_-`$ |
| Unit probe | $`f-d_-`$ |
| Sum of actual probe gaps minus base | $`f-2d_-`$ |
| Uncorrected combination evaluated on its changed inputs | $`3(b-a_1)`$ |

In the last row $`p'=b`$, $`D_*=a_1-b`$ and $`E_*=0`$. The first three rows give identical true outputs, so induction gives identical true values of every higher competitor as well. Every last hinge ties at both centers and its unshifted proposal is exactly $`H(f)`$. Restoring the ordinary competitor by $`c+H(b-c)`$ and then taking $`H(f)`$ works on the entire domain. On the positive region the aggregate input is unchanged. Else the new input remains nonpositive.

A position survives when it is strict at a number of selected probes different from one. Its unshifted proposal is the hinge of the weighted sum of actual gaps. Keep just the independent prefix and these last hinges. Let $W$ span $L$, the kept proposals and the scalar, with $`T=\dim(W/L)`$. Writing $`F_v`$ for node maxima, including the root fallback, gives

```math
 W=U_0+\mathrm{span}\{F_v:v\text{ internal}\}.
```

Indeed every selected tree hinge is the node maximum minus the first child's value. The change of coordinates is triangular and leaves are linear. The root already supplies $`h_n`$.

For the pinned version let $b$ count positions strict exactly once in the two retractions. Then $`0\le b\le 6a`$. The control is strict twice. The margin and trim use $`4D+1`$ positions. The competitors use $`r+1`$ controlled pairs, the last hinges use $r$ slots and the additional bottom operations use $`3j`$, all three extra slots per bottom node hit once. Thus the supplied parent size $P$ and unique-hit count $Q$ give

```math
 P=M+6a+4D+3r+3j+4,\qquad Q=b+2(r+1)+3j,
 \qquad P-Q+1+(r+1)=M+6a-b+4D+2r+4.
```

The last expression charges a replay keeping all budgeted slots, one common preprocessing hinge and the restored competitors. The external version adds three to $P$ and allows $`b\le6a+3`$ for the enlarged preprocessing. Either replay exceeds $M$. The overhead is $`O(m^2)=o(M)`$, which can still exceed the desired loss. Removing the two-control identities first or dropping the entire added construction is legal.

## 5. An independent lower bound by translations

A generated space $S$ starts with $L$ and adjoins hinges of available linear combinations, in any order. Set $`i=\dim((S\cap W)/L)`$ and $`e=\dim((S+W)/W)`$. After preprocessing the space costs $`i+e`$ comparisons, since each new hinge adds at most one dimension and dependencies can be skipped. Admissibility means $`Te\le Bi`$. A largest space maximizes $`i+e`$ under this condition. The ceiling $`b_0+T+B=C`$ in both constructions counts preprocessing separately.

Near the retained reference, vary only the $l$ independent pair coordinates in small increments. The leaves read four plus their respective increments. The fallback loses and $`U_0`$ is affine. For two leaves below different children of a chosen node, take them tied above all the other leaves of that subtree. Put the outside leaves distinctly higher and the remaining inside leaves distinctly lower. On either side of the tie only that node switches winners. This isolates each node coefficient, proving independence modulo $`U_0`$ and hence $`T=u+r`$.

For an arbitrary generated $S$ let $`i_0=\dim((S\cap U_0)/L)`$ and $`d=i-i_0`$. The projection of $`S\cap W`$ to the node coefficients has dimension $d$. Mark every node occurring in any projected vector, and close downwards under internal descendants to form $`\mathcal A`$. Process the generating list in order. Discard every hinge dependent on the previous span together with $`U_0`$, substituting its linear expression. Granting $`U_0`$ locally costs only affine terms. The number of remaining hinges is

```math
 \dim((S+U_0)/U_0)=i+e-i_0=d+e.
```

On the slice collect the linear parts of the remaining raw gap terms as rows of a matrix $R$, after substituting all intervening affine wires. By induction every reading of $S$ there has the form $`\ell(x)+g(Rx)`$ with $`\ell`$ linear and with constants absorbed into $g$. Thus translation by a small multiple of any $`z\in\ker R`$ produces the same increment at any two points inside the patch. This avoids assuming differentiability at an internal tie.

Apply this test on the two sides of the isolated switch for a reading whose projected coefficient there is nonzero. The two leaf coordinates of $z$ must agree. Every pair of leaves from different children can be tested. Within a child compare both leaves to a leaf of a different child. Consequently $z$ is constant on each maximal marked subtree. Include untouched leaves as singleton classes. A full ternary subtree with $t$ internal nodes merges $`2t+1`$ leaves into one class. There are $`l-2|\mathcal A|`$ classes. Appending one coordinate per class makes $R$ injective, so

```math
 d+e\ge2|\mathcal A|\ge2d,\qquad e\ge d.
```

No gate attribution, disjoint computation or restriction on new inactive inputs is used. If $S$ contains the scalar, the root is marked and the bound is $`2r`$.

### All maximizers and the exact joint price

Assume $`0\lt B\le r/2`$. With $`s_*=\lfloor Bu/(T-B)\rfloor`$, admissibility gives

```math
 Te\le B(i_0+d)\le B(u+e),\qquad e\le s_*\lt B\lt j,\qquad
 \dim(S/L)\le u+2s_*.
```

The strict floor bound follows from $`T-B\gt u`$. Starting at $`U_0`$ take any $`s_*`$ bottom triples and supply the ordinary competitor and last hinge at each. This adds at most $`2s_*`$ dimensions and at least $`s_*`$ desired directions. The translation bound forces $`d=e=s_*`$, admissible by the floor definition. Thus every largest space contains $`U_0`$, has $`i_0=u`$, $`d=e=s_*`$ and uses exactly $`s_*`$ marked nodes. Its projected space is the full coordinate space on those nodes. In particular at least $`j-s_*\ge r/6`$ bottom proposals are missing, including the first missing proposal in the specified order.

In any generated enlargement, subtract equality at the starting space from $`e\ge d`$. Since the prefix remains, $`\Delta e\ge\Delta d=\Delta i`$. There is no strict admissible enlargement. Even without that constraint, $q$ untouched bottom outputs are independent modulo the starting space. Thus they require at least $q$ new outside directions and $`2q`$ comparisons. Computing their $q$ ordinary pairs realizes equality. This is a simultaneous claim even if the computation changes basis or interleaves new readings. With only the total cost ceiling $C$ retained, the exact number of *additional bottom outputs* recoverable while keeping that space is

```math
 \min\left\{j_{\rm missing},\ \left\lfloor\frac{C-b_0-u-2s_*}{2}\right\rfloor\right\}.
```

Here $`j_{\rm missing}`$ counts its untouched triples. The space itself costs $`b_0+u+2s_*`$ after deleting dependencies. Requiring the scalar is a different test.

### Discard under full redesign

Let $X$ be the raw span and $E$ the signal span including $X$ of any independently built exact child of cost at most $C$. Grant all of $`U_0`$ in the same local substitution argument. The scalar alone forces $`\dim((E+U_0)/U_0)\ge2r`$, even if no old signal is used. Thus

```math
 C\ge\dim(E/X)\ge\dim((E\cap U_0)/X)+2r.
```

Since $`\dim(U_0/X)=b_0+u`$ and $`C=b_0+u+r+B`$, at least $`r-B`$ dimensions of $`U_0`$ are missing. Here the common preparation is counted by its independent signals. The one hinge in the first version is nonlinear. For biased networks apply the scaling limit to the entire signal span. Every member of the intersection with the homogeneous prefix survives unchanged, even if originally obtained using constants. The limit graph has no more comparisons.

## 6. Shifted proposals on a minimum at records

Use $`f(m)=m^3/\log_2^2(2m)`$ and $`C=\lfloor Mf(n)/f(m)\rfloor`$. At a strict record $`G(n)\gt Mf(n)/f(m)\ge C`$. Every single original directional child is exact and removes its strict positions, so on the stipulated sequence of records tending to zero the individual strict count is bounded above by

```math
 M-G(n)\lt M(1-f(n)/f(m))\le 3kM/m=o(m^2/\log_2 m).
```

The last inequality uses $`f(n)/f(m)\ge(n/m)^3`$. The [earlier independent list count](../ir-check-lists/review.md) at `c1a800900120086390a9e19579d1fa20d8e64c04` gives a sublist with at least $`H_0=\lfloor c_0m^2/\log_2 m\rfloor`$ unique hits for an absolute $`c_0\gt0`$. Add its probes until first reaching this threshold. The count can decrease, but its upward step is bounded by the new probe's strict count. Thus $`B=Q`$, the actual hit count of this prefix, is $`\Theta(m^2/\log m)=o(r)`$. Rounding costs less than one and $`M-C=o(Q)`$.

I checked [maximum Section 6](../ir-block/maximum.md#6-a-control-with-no-change-to-the-minimum-parent) with separate accounts. The original minimum and actual averages use raw retained prices extended by zero throughout. Only the proposed child computes the retained trim, with $`D_n`$ in place of $D$ and radii four. Compress its preparation in order for $`b_0\le4D_n+1`$. Its signals are affine near the reference. The same common shift proves surjectivity. If $`d_0`$ now counts independent base hinges on raw retained input, then $`d_0\gt C`$ by the strict record. The pulled-back base and coordinates have dimension $`D_n+d_0`$ and vanish on the open patch. Modulo all preprocessing and raw inputs at least $`D_n+d_0-b_0`$ dimensions remain.

Choose $`u=C-b_0-r-B\gt0`$ independent such hinges as before, followed by the $r$ tree proposals with the trimmed child support as fallback after subtracting $`4D_n d`$. The same two margin cases give the scalar. There is room because $`T=u+r=C-b_0-B\le M-Q`$. At each assigned survivor the shift is the desired new gap minus the old actual average. These are specifications. One can directly compute the new gaps in their own graph and output the scalar at its root. All necessary differences then cancel algebraically without executing the old probes. A full implementation costs at most $`b_0+d_0+2r+1`$, a replay whose stated price exceeds $C$. No supplied shift or residual is treated as a free wire.

This has the same local restriction and budget identities, so Section 5 applies verbatim. The simultaneous obstruction is substantive. The discard statement also follows directly but quantifies over an empty set of cheap exact children at these records. This is an adverse choice allowed by the shifts on an unchanged minimum. It gives no obstruction for every choice of shifts or for that minimum's unshifted proposals.

## 7. What follows for the two costs

A successful argument still needs one legal path from a true minimum to a whole child within $C$, including preprocessing, replacement slots and the final scalar. The required net saving is at least $`M(1-f(n)/f(m))`$ for the corresponding record test. Neither keeping the constructed prefix nor counting the nominal hits proves this. The stronger exposure and affordable repairs needed at cubic records, records for every fixed $`m^A`$ with $`A\ge4`$, or a fixed fractional deletion are also missing. The first useful next test is whether an **unshifted** list at a minimum admits an alternative generated prefix that can finish the scalar after discarding the obstructed directions.

The minimum total inequality count $V$ allows arbitrary real lifts of $Y$ and $`C_m+Y`$, with $Y$ any nonempty polytope, free equations and possibly unbounded fibers. The local proof needs an ordered sequence of hinges in one space of functions. A pair of lifted faces at a shared price supplies no such order or common activation signals. Hertrich and Loho, [preprint v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12), [journal](https://doi.org/10.1137/25M180130X), bound virtual extension complexity from above using network size. This direction cannot convert the present obstruction into a lift lower bound. No unrestricted rate beyond the reviewed $`\Omega(D_m\log D_m)`$ follows for either cost. There is no class conclusion.

### Comparison and evidence

* [Progress (6)–(8)](../ir-internal/progress.md#2-a-simultaneous-inequality) at `89754e41e1547341321780aa8361183a4a5e91d9` gives the ratio test at a maximum. Here the affine restriction and the marked subtrees force a full new outside dimension per independent recovery. This is stronger for the particular supplied space. Grigsby, Lindsey and Rolnick, [Figures 3 and 4](https://proceedings.mlr.press/v202/grigsby23a/grigsby23a.pdf#page=6), describe changes hidden by inactive neurons. Those mechanisms do not pay for producing several prescribed functions together.
* Golovnev, Hirsch, Knop and Kulikov, [ECCC Theorem 2](https://eccc.weizmann.ac.il/report/2016/119/download/#page=8) and [MFCS Definition 4 and Theorem 5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol058-mfcs2016/LIPIcs.MFCS.2016.46/LIPIcs.MFCS.2016.46.pdf#page=8), allow substituted variables to depend on untouched ones. A disjoint stable Boolean block can recover a designated bit up to negation by fixing positions outside a small set. The register specifies winning words, while graph inputs include all real pair prices. No such decomposition of the actual inputs has been supplied. The transferable test is to price simultaneous recovery.
* On 31 December 2026 I checked the program index, the earlier proof files, semantic searches on exact maxima and neural network size, and title and citation searches. Both citation directions were sampled for `2411.03006`, `2306.06179`, the Hertrich–Loho journal DOI and the MFCS and JCSS records. S2AG CS v2 of 10 November 2026 begins citing years at 2020. The arXiv snapshot runs through 29 December, Crossref links through July 2026. The JCSS DOI did not resolve locally and outgoing journal and older conference edges are incomplete. Primary statements were checked separately. Priority remains open.

I verified all 11 pinned hashes. The pinned Patch and Maximum Lean files passed. Replaying `patch_check.py` and `maximum_check.py` reproduced 90 parent and child trials with 79 erroneous uncorrected mixtures, 160 contrasts and 396 budget triples. I checked the imported retraction arithmetic against the earlier `ir-internal` revision above.

[Review.lean](Review.lean) checks equality of kernel coordinates from two finite differences, the dimension bound from a component partition, the exact joint price under saturation and the compensated score inequality. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported only subsets of `propext`, `Classical.choice` and `Quot.sound`. The factorization of the local graph, tree isolation, retraction, surjectivity, prefix construction and asymptotic uses are hand arguments.

[stress.py](stress.py) uses two register bits and fifteen leaves in a small instance, with an explicit maximum over the word scores for the old copy. It exercises the algebra independently of the large-size parameter choices. There were 36 rational trials for each input convention including perturbed normal centers and 12 active child patches per version. The added costs were 374 and 377 respectively. It also checks the misplaced-penalty example and all 128 node subsets for the component count. These examples make no minimality assumption.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-check-block
python3 -B "$d/stress.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Review.lean")
node graph/github_math.cjs "$d/review.md"
```

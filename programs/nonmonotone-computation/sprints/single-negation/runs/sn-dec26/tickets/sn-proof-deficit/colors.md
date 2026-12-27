# A smaller proof budget pays for growing deficit

**Unconditional sufficient bound.** Under the [two-circuit hypotheses](https://github.com/amcnamara/research-complexity/blob/a701adc2855f0d1a76e435a808f984e7c8104618/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/statement.md#the-two-representations) let $`D=n+m+c+1`$ and $`a+b=m-1-d`$. Put $`A=\min(a,b)`$. There exists a fully charged total majority code with $`2((n+1)m+n)`$ ports and

```math
O\left(D^7\binom{A+d}{d}^{6}\right)
\qquad (14)
```

gates. One may also use the existing split bound or the trace bound, whichever is cheaper. In particular for $`d=\lceil\log_2 m\rceil`$ this is polynomial whenever $`A=O(\log D)`$, even with unrestricted shared DAGs, no trace lists supplied and no ordinary circuit for the raw bit given. In general $`\binom{A+d}{d}\le D^{O(1)}`$ suffices. The exponent six is a convenient upper estimate.

**Antecedents.** Use the perfect colorings and sharing of cleared color sets in [Artsemyeu's SparseWindow](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L727-L804), [size statement](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L1024-L1036), together with [COMPOSITION (3)–(6)](https://github.com/amcnamara/research-complexity/blob/763e3e4b42dce84f804b017fc1d9e0daecf13ee5/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/criterion.md#a-positive-test-through-a-chosen-number-of-layers). The former theorem starts with an ordinary circuit computing an increasing bit, then truncates a weight interval. Applying it to $U$ would truncate **acceptance**, whereas (14) needs **existence of a short accepting support**. The latter can fail even at a word accepted by $U$. We use the colors on the budgeted supports themselves. Gate sharing is over the physical DAG.

## Color the labels before pruning

For a single positive circuit $U$ on $m$ labels, budget $a$ and depth $h$ with $`r=a+h\le m`$, seek a positive $L$ with the two properties

```math
J_a(z)=[\exists S\subseteq z,\ |S|\le a,\ U(S)=1]\le L(z)\le U(z),
\qquad |z|\le r\ \Longrightarrow\ L(z)=J_a(z).
\qquad (15)
```

When $`h=0`$ use $U$, and when $`a=0`$ use the constant $`U(0)`$. Otherwise put $`t=\min(a,h)`$ and $`q=\lceil r^2/t\rceil`$. Take a family of maps $`\pi:[m]\to[q]`$ such that each set of at most $r$ labels has an injective map in the family. For any such fixed set one independent uniform map succeeds with probability at least

```math
\prod_{i=0}^{r-1}(1-i/q)\ge \exp(-r(r-1)/q)\ge \exp(-t).
```

Indeed $`q\ge2r`$ and $`\ln(1-x)\ge-2x`$ through $`x=1/2`$. At most $`(m+1)^r`$ sets need coverage by encoding them as padded lists. A union bound gives a family of size at most $`\lceil\exp(t)(1+r\ln(m+1))\rceil`$. Fix the wiring once. There is no random input or error in the resulting code.

For each coloring and each $z$, define a positive function of a **color set** $F$,

```math
U_z(F)=U(z\cap\pi^{-1}(F)),\qquad W=\pi(z).
```

Take $`W`$ by OR of occupied labels of each color. We need to test whether some $`F\subseteq W`$ of size at most $a$ has $`U_z(F)=1`$. It suffices to be exact for $`|W|\le a+h`$ and never lose such an acceptance outside this range.

* If $`t=a`$, OR the tests $`U_z(F)`$ over all $`|F|\le a`$. The intersection with $W$ is implicit since $z$ has no labels of the remaining colors.
* If $`t=h`$, apply (3) to the **color set** of size $q$ with budget $a$ and depth $h$, evaluated at $W$. Explicitly, $`D_0(F)=U_z(F)`$ and a next round requires $`U_z(F)`$ and at least $`q-a`$ successful preceding tests at $`F\setminus\{i\}`$. A short color support survives at least that many deletions. For exactness at depth $j+1$ and weight at most $`a+j+1`$, either the current set already fits the budget or fewer than $`q-a`$ colors are absent. A successful deletion of a present color is then exact by induction. Equally small $a,h$ permit either method.

At each call the actual color word is $W$ minus a fixed set of deleted colors. Its $`U_z`$ test is just a copy of $U$ with labels of those colors set to zero, all other labels reading $z$. This uses no comparison with a changing witness and no negative literal.

Take the AND over all colorings. A short label support always gives a short color support, even if its labels collide. Conversely, at weight at most $r$ use a coloring injective on **all present labels**. That coloring is exact for the color test. Pulling back at most $a$ occupied colors under it selects at most $a$ present labels. Positivity also gives the upper bound by $U$ in (15). This proves (15) everywhere it is needed.

**Cost.** Within one map share each deleted set and remaining depth, including unchanged sets at smaller depths. There are at most $`(h+1)\sum_{j=0}^t\binom qj`$ states in either method. Each costs $`O(c+m+q^2+1)`$ gates including a binary prefix threshold if needed. Disjunctions over the states and conjunctions over colorings are binary and fit the same bound. For the product of the two potentially large factors use

```math
\exp(t)\sum_{j=0}^t\binom qj
\le (\mathrm e^2 q/t)^t
\le (2\mathrm e^2(r/t)^2)^t
\le (r/t)^{6t}
\le \binom rt^6 .
\qquad (16)
```

The first inequality follows from $`(1+t/q)^q\le\exp(t)`$. Next $`q\le 2r^2/t`$ and $`r/t\ge2`$. Finally each factor $`(r-i)/(t-i)`$ for $`0\le i\lt t`$ is at least $`r/t`$. The remaining factors cost at most $`O(D^2)`$ from the family, $`O(D)`$ for depth and $`O(D^4)`$ for a state. In (16), $`\binom rt=\binom{a+h}h`$.

## Totality and price

Split $`h+k=d`$. Take (15) for $U,a,h$ and the same test $R$ for $V,b,k$. Use $`R^*`$ on the high side of threshold $`a+h+1`$ and $`R^*\lor L`$ below it. A fall from $`z\subseteq w`$ would require $`L(z)=R(\bar w)=1`$ and

```math
|z|\le a+h,\qquad |\bar w|\le b+k .
```

Thus (15) would give disjoint short supports, prohibited even on independent words. A supplied left proof on an encoded input forces $L$ and on a high word precludes $R$ on the complement. A supplied right proof forces that $R$ and on a low word precludes $L$. Here $`Q(\bar x)\subseteq\overline{P(x)}`$ suffices. No raw complement enters the encoder.

Apply [the majority projection and payment (6)](https://github.com/amcnamara/research-complexity/blob/763e3e4b42dce84f804b017fc1d9e0daecf13ee5/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/criterion.md#paying-for-raw-majority-and-all-original-inputs). The two tests replace the two pruning costs there. The encoder, all independent ports, decoder, majority and branch combinations including the NOT fit $`O(D^4)`$. In (14) allocate the entire depth $d$ to the smaller budget and zero to the other. This pays for a single total output. The same construction may replace each individual pruning in [the trace test](https://github.com/amcnamara/research-complexity/blob/32534ef1588b275e82f3b41349632ecb02f92cbe/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/traces.md#the-switch) using its own **remaining** budget and depth. If that budget already reaches the number of remaining labels, use the circuit itself. If just the depth overshoots, truncate at that number minus the budget.

**Control.** Injectivity only on a chosen short support cannot protect a rejection. With $`m=7,a=2,b=1,d=3`$ take $`U=z_1\lor(z_2\land z_3\land z_4)`$ and $`V=z_1`$. Short proofs intersect. Take the first label to be the raw bit, the next three constant one and the rest zero, with dual right tests. If all colorings merge labels 2 and 3, the false label word $`\{2,3,4\}`$ passes the color test for $a$ though it has no short acceptance. Its color count is at most two. Assigning depth three on the left makes this a low word. The high word $`\{2,3,4,5,6,7\}`$ rejects. Injectivity on the sole minimal left support $`\{1\}`$ is automatic. The correct family prevents the fall.

For balanced budgets of order $m$ and $`D=m^{O(1)}`$, at logarithmic $d$ the factor in (14) is still superpolynomial. This is a limitation of the estimate. It gives no lower bound on any optimal implementation.

## With ordinary decisions on sparse words

There is a second use of the same idea. The edge consequence at the end of [the decision comparison](https://github.com/amcnamara/research-complexity/blob/dae211a12f12ebfd2d815c4a3d620a48410d9960/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/decision.md#another-necessary-consequence-of-free-redesign) already follows from $T$ and [the published sparse-window theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L1024-L1036) by ordinary decision and truncation. Use the displayed colored bound with lower endpoint zero and upper endpoint equal to the edge weight. It is not an additional hardness premise. Here is the version needed when a classifier can give inconsistent answers at holes.

Let $G$ be **any** ordinary circuit on $\ell$ coordinates of size $g$. For $`1\le b\le\ell`$ there is a positive circuit $J$ of size $`2^{O(b)}(\ell+g+1)^{O(1)}`$ such that

```math
|z|\le b\ \Longrightarrow
J(z)=[\exists S\subseteq z,\ G(S)=1].
\qquad (17)
```

Use the same injective families with $`r=b,q=2b`$, at most $`\lceil\exp(b)(1+b\ln(\ell+1))\rceil`$ maps. For each coloring OR over all subsets $F$ of its colors. Require every color of $F$ occupied. For labels with color outside $F$ use constant positive and negative rails zero and one. For a label $i$ in the selected colors, use $`z_i`$ and the OR of **other** labels in its color as the two rails. Propagate the two polarities through $G$ positively, swapping at NOT, and take the positive output. This costs $`O(\ell^2+g+1)`$ per choice, including occupation tests. AND the results over colorings.

If $`S\subseteq z`$ is accepted, use its color image for $F$. The rails dominate the true literals at $S$, even when colors collide. Conversely an injective coloring on $z$ makes every qualifying choice simulate $G$ exactly on the subword of the selected colors. This proves (17). The alternate-label rail is the one in SparseWindow. The present variant takes a closure through a weight cutoff and does not assume $G$ is increasing.

**Application to [the partial band](https://github.com/amcnamara/research-complexity/blob/dae211a12f12ebfd2d815c4a3d620a48410d9960/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/fixed.md#from-an-ordinary-separator-to-a-positive-switch).** Put $`b=k+w=O(\log N)`$. Given an ordinary separator of the middle closures there, use $L$ below the middle and that separator inside, obtaining $G$ through weight $b$. The case $`b=0`$ is immediate. Apply (17), and use high branch $`A=H\land[|z|\ge b+1]`$, low branch $`A\lor J`$ and threshold $`b+1`$. The positive closure agrees with all low and middle prescriptions because no subword of a prescribed zero is accepted. No accepted subword can lie below a high zero either, by the negative closure condition. Thus the switch is increasing, including across holes, and the paid projection gives a total code.

This permits logarithmically many layers at that edge given the ordinary separator. For a complete band $T$ suffices, and with holes $P$ suffices by the witness count in the fixed-width comparison. The other edge follows by dualizing the intermediate switch and interchanging its two dual branches, with threshold $`\ell-b`$ for a reflected cutoff $`b+1`$. Perform the majority projection **after** this operation. The single-layer necessity reductions for $P,T$ allow a central layer and give no corresponding necessity claim for these edge-only statements.

The sparse conversion in (17) overlaps [COMPOSITION's two-copy statement (1)](https://github.com/amcnamara/research-complexity/blob/c113a4e2ff3c3c041c1818948db3b78f72b42f17/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/statement.md#claim). I compared that statement after deriving the support estimate (14). Count color-based positive completion of a sparse ordinary separator once. In the two-copy application the sparse inputs are additions to a fixed false word, and agreement is needed only on specified axis tests. Here we need the full middle closures for the switch. **No ordinary separator is assumed in (14).**

## Checks

[Color.lean](Color.lean) checks survival of a label support under any coloring, recovery using injection on the whole word and combination under the stated coverage and color-test hypotheses. The three reports use only `propext`, `Classical.choice` and `Quot.sound`. The family size, construction and circuit estimates are hand arguments. The direct antecedent was read at `377e003c2f0a2316cacab66131eab604dc40ad76`, file blob `988f30defad6f4007ebd6689c69c77bf47b650d8`. This comparison does not certify a new build of the library.

[colors.py](colors.py) tests all 168 increasing tables on four bits with every positive budget and depth whose sum is at most four. The two circuits on colors pass 45,696 colored checks. On the 256 arbitrary three-bit tables the variant (17) passes 14,336 checks. The finite families use one map per upper-size support with just enough colors to be injective there. They check the logical conditions independently of the probabilistic family-size estimate. Merging the two indicated labels in the seven-label control does produce a spurious one.

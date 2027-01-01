# The full rate at one fixed set of singleton frequencies

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author argument.** There is one explicit mixture $`w_0`$ with every pair positive and a nonsingular incidence second moment. Freeze **every singleton frequency** at this mixture. The full direct price at a constant fractional size is still a lower bound on the price in **any** neighborhood, even if only full-support laws in that slice are tested. All nonzero word losses can therefore be strictly positive at the tested rows. There is no lower bound on their positive margins.

There is an indicator version on the one exposed face at $`w_0`$. Use only global winners which also win, possibly with ties, on relatively open patches at these exact singleton frequencies approaching $`w_0`$. The requested uniform super-counting assertion is equivalent to the same assertion for this local test. The argument allows changes in the outer body, free equations, arbitrary preimages, unbounded fibers and real coefficients. It does **not** establish the super-counting assertion.

## 1. A mixture with exactly the designated tight words

Use [direct pair coordinates](incidence.md#1-which-supports-are-charged), $`r=\lfloor n/12\rfloor`$, $`k=3r`$, with $r$ sufficiently large. Keep [the pin and matching](anchor.md), but vary just $`m=\lfloor r/2\rfloor`$ of the $r$ pairs. Partition the labels as follows.

* $T$ consists of the pin and one fixed endpoint of each nonvarying pair, of size $`t=r-m+1`$.
* $U$ consists of the endpoints of the $m$ varying pairs.
* $N$ consists of all remaining labels, of size $`f=2r-m-1`$.

Use mode $01$ words selecting $T$ and **one endpoint of each varying pair**. Their loss slopes are denoted by $b$. Let $`w_0`$ be the pair frequencies of the following law. Choose among four types with equal probabilities. The counts on $`(T,U)`$ are

```math
                    (1,0),\quad(2,0),\quad(1,1),\quad(0,3).
```

Within a type choose uniformly and independently across pools, filling the mask to $r$ from $N$. In the last type take a uniform whole varying pair plus one uniform endpoint outside that pair. Each designated word gets one or two hits with equal probabilities. These are exactly the words with nonzero direct slope and zero loss at $`w_0`$.

Indeed every pair occurs, so only mode $01$ needs inspection. A tight selection has at most two labels from $N$ or a mask can hit three. The first type can avoid both of those labels in $N$, so every member of $T$ must be selected. The second type now excludes every member of $N$. If a varying pair is entirely missed, the last type forces every endpoint outside it to be selected, allowing three hits with another whole pair. Hence at least one endpoint per pair is selected. Selecting both on any pair then permits three hits. The resulting slopes are distinct, for example by testing a mask with just one varying endpoint and all other labels from $N$.

The singleton probabilities on the three pools are $`1/t,1/(2m),(r-2)/f`$. For all labels and all distinct pairs we have

```math
          1/r\le p_i\le 2/3,\qquad w_{0,ij}\ge 1/(4r^2).             \qquad (1)
```

Within $T$ the pair value is $`1/(2t(t-1))`$, and between $T,U$ it is $`1/(8tm)`$. The last type gives $`1/(4m)`$ on matched pairs and $`1/(4m(m-1))`$ between varying pairs. Each filler has conditional frequency at least $`(r-3)/f`$, with the corresponding two-draw bound inside $N$. These orders of the minima are sharp for this test. In any law keeping even one designated word tight, the singleton sum on its $`r+1`$ labels is at most two and the pair sum there at most one.

**Conditioning.** Let $X$ be the incidence vector of the mask, $`p=\mathbb E X`$ in this paragraph, and $`D(a)=\min_c\sum_i p_i(a_i-c)^2`$. Then

```math
       D(a)/48\le\mathrm{Var}(a^\top X)\le 6D(a).                    \qquad (2)
```

Subtract the mean over $N$ from the coefficients. Write $`\alpha,\beta`$ for the new means on $T,U$, and $L$ for the new weighted sum of squares with weights $`p_i`$. The two pools each have expected count one, so $`D(a)=L-(\alpha+\beta)^2/r`$ lies between $`(1-2/r)L`$ and $L$. The first three conditional means are $`\alpha,2\alpha,\alpha+\beta`$. The variance of the four means is at least $`(\alpha^2+\beta^2)/16`$ by the two differences from the first. The third type alone contributes a quarter of each within-pool mean square deviation on $T,U$ by independence. Over $N$, sampling $j$ labels without replacement contributes $`j(f-j)/(f(f-1))`$ times the sum of the centered squares there, by the singleton and pair probabilities. Since $`j\le r-1`$, averaging gives at least a third of the weighted filler term. This proves the lower bound. For the upper bound use at most three selected nonfillers and Cauchy–Schwarz, plus the same filler variance formula and zero conditional filler mean. This gives at most $`3L`$. In particular $`\mathbb E XX^\top`$ dominates $`\mathrm{diag}(p)/48`$ after restoring the squared mean.

## 2. The smaller family inside one slice

Put $`r'=\lfloor(m-2)/3\rfloor`$, $`n'=12r'`$, $`q=r'+2`$. Choose **any** $`3r'+2`$ varying pairs and one distinguished endpoint on each. Call their endpoints so distinguished $J$. Use $`3r'`$ for data and two for fixed hits. Choose also two labels $`a,c\in T`$ and a set $`H\subset N`$ of $`q-1`$ fillers. Only pair entries with **both ends** in the following block need change,

```math
                  L=J\cup\{a,c\}\cup H,\qquad |L|=4r'+5.              \qquad (3)
```

For any smaller mask take the $`r'`$ corresponding distinguished endpoints and both fixed endpoints, giving $`S\subset J`$ of size $q$. Adjoin a fixed set $`E\subset N\setminus H`$ of $`r-q`$ fillers. Denote the resulting mask by $`M_S`$. For each smaller word $`(s,t',V)`$ use the designated large word which takes the distinguished data endpoint exactly on $V$ and the distinguished fixed endpoint on the first $`s+1-t'`$ of the two fixed pairs. Make arbitrary fixed choices on unused varying pairs. The number of hits on $`M_S`$ is $`|V\cap A'|+s+1-t'`$ for the smaller mask $`A'`$. Thus **every smaller loss** is the corresponding mode $01$ loss there.

We now keep this reading and freeze the marginals. Write $`[M]`$ for unit mass at a mask. Begin a signed reweighting $`R_S`$ of the original support with mass one at $`B=E\cup H\cup\{a\}`$. For **each** $`j\in S`$ add $`1/q`$ times the sum of the following differences.

1. For each $`e\in H`$ use $`[B-e+j]-[B]`$, with minus and plus on labels denoting removal and insertion.
2. Choose one fixed $`e_0\in H`$ and put $`C=B-e_0+c`$. Use $`[C-a+j]-[C]`$.

All masks in these differences have positive mass under the four-type law. The singleton change from the differences summed over $S$ with the indicated weight removes $H$ and $a$ and inserts $S$. Thus $`R_S`$ has mass one and exactly the singleton vector of $`M_S`$. All its masks have the same exterior labels $E$. Consequently

```math
                 \lambda_0+\theta([M_S]-R_S)                           \qquad (4)
```

is an **actual law** for sufficiently small $`\theta\gt0`$, with $`\lambda_0`$ the four-type law. One choice works for every mask by finiteness. Every singleton and every pair outside the block in (3) is unchanged. All mass subtractions are from already positive masses. The new mask itself is added with positive weight.

Average (4) under any smaller mixture. The resulting pair vector has the form $`L_\theta w'`$ for a fixed linear map on smaller readings. Indeed the terms involving $`R_S`$ use only mass and singleton probabilities. Those from $`M_S`$ use at most pair frequencies. For the chosen large word slope $`b_x`$ for each smaller word $x$,

```math
                   (L_\theta w')^\top b_x
                        =\theta (w')^\top a'_x .                      \qquad (5)
```

All reweighted masks are tight for every such word. The block choice is made before the smaller mixture and word. No nonphysical price is required.

## 3. Direct price on full-support laws

Let $`B_\rho`$ be the [same direct price](../../../../MODEL.md) restricted to full-support mask laws at the prescribed singleton vector at distance less than $`\rho\gt0`$ of $`w_0`$ in pair space. The successful body and factorization can depend on the radius. Then

```math
                      B(n')\le B_\rho\le B(n).                         \qquad (6)
```

For the first inequality the same fixed column factors work on the closure, since their finitely generated cone is closed and the support deficits are continuous. Every law in the fixed singleton slice strictly within the radius can be approximated there by full-support laws. Indeed the singleton vector lies in the relative interior of $`\{p:0\le p\le1,\ \sum_i p_i=r\}`$ by (1). Its vertices are exactly the mask vectors, since two fractional coordinates would allow a two-way perturbation. Thus one can mix in a small weight of their uniform average, compensating by another point in that polytope to obtain the prescribed vector. Mix the resulting full-support law into any law with those frequencies.

Take (4) small enough to lie strictly within the radius. A physical negative body can first be mapped to its pair readings, since the direct objectives are linear in the pair frequencies using mass and singletons. Conversely any such readings can be placed with opposite sign on the physical pair slots and zeros elsewhere. Both maps preserve support evaluations and cannot increase lift cost. For a supplied negative body $Q$ in pair space take $`L_\theta^\top Q/\theta`$ at the smaller size. Every vertex has a vertex preimage. The support deficits pull back and divide by $`\theta`$ exactly, so (5) restricts the whole table and scales the rows by $`1/\theta`$. This includes every losing column and every tie. Lift cost does not increase. The upper bound in (6) is restriction. One can instead test just the rows (4) and their averages, freezing the additional pairs in (3), **without** the full-support proviso. The closure argument above only uses the larger fixed-singleton slice. The [four-label exchange](exchange.md) shows that one can also impose full support and the block restriction simultaneously.

## 4. A single face and its actual marked incidences

Let $P$ be any full-dimensional admissible outer in the question, $`F=P^{w_0}`$, and $Z$ its global open winners. Retain $`Z_0\subseteq Z\cap F`$ winning on relatively open patches of the fixed-singleton slice arbitrarily close to $`w_0`$. Allow ties on that slice. This list supplies the support of $F$ throughout the slice sufficiently near $`w_0`$.

Indeed all vertices off $F$ have strict gaps at the center. Inside a small ball those gaps persist, and $Z$ supplies the support everywhere by [the original density argument](anchor.md#1-there-is-always-a-facet). Away from the finitely many tie hyperplanes that do not contain the entire slice, a winning member of $Z$ wins on a patch. Contract such a patch toward the center to see that its winner belongs to $`Z_0`$. Density and continuity give all other prices in this neighborhood. In particular one may take (4) inside it. No uniqueness on the slice is assumed.

Restrict any lift of $P$ to $F$ by an equation, dropping identically zero coordinates as in [anchor, section 2](anchor.md#2-what-one-projection-at-the-facet-pays). Write $`p_0`$ for its live size. Mark facets of $F$ in its affine hull by negative pairing with at least one designated $b$. This is well-defined. For a retained vertex each direction $`-b`$ permits a small step in $P$ by admissibility, and the step stays in $F$ by tightness. Hence all these slopes are parallel to $F$. Every facet of $F$ is obtained by restricting some facet of $P$ not containing $F$, by the original halfspace description. A local mark therefore comes from a genuine original mark.

Take the indicator price $`h_0`$ on these facets and just $`Z_0`$. With inherited certificates and preimages $`h_0\le h`$ by setting the dropped bits to zero. For **any** local choices one has

```math
                           B(n')\le h_0+2p_0 .                         \qquad (7)
```

Use the [reverse coupling](carriers.md#3-from-the-cut-to-a-physical-body) directly on the partial indicator. For the outer slacks impose the affine equations and lower bounds by a small common positive multiple of the indicators. The physical projection $`Q\subseteq F`$ costs at most $`h_0+p_0`$, includes $`Z_0`$ and avoids every local mark by complementary slackness. Consequently $`Q-\gamma b\subseteq F`$ for every designated slope with one $`\gamma\gt0`$, by finiteness. At all mapped prices $Q$ and $F$ agree. Taking $`Q/\gamma`$ as negative body and $`F/\gamma`$ as outer gives joint width $`p_0`$ by supporting duality at preimages of all translated vertices, for the designated words. Apply (5) and the same image and scaling as in (6). The same coupling also improves the additive $`4p_A+1`$ in [anchor, (2)](anchor.md#2-what-one-projection-at-the-facet-pays) to $`2p_A`$.

This proves the claimed equivalence over **all** fixed budget constants. An unrestricted failure restricts to a local failure with inherited choices. A local failure on an unbounded sequence gives $`B(n')=O(D\log D)`$ by (7), with $`n'=\Theta(n)`$. The [capped outer implication](../../reports/2027-01-01-facet-shrink.md#from-any-successful-table-to-a-shifted-matrix) then supplies a failure of the full assertion, allowing redesign. Nothing here combines prices on different blocks additively.

**Comparison.** [KERNEL's full-rank centers](../om-kernel-radial/contacts.md#the-centers-and-the-claim) include the one- and two-hit laws with one distinct vanishing normalized form. Here $`2^m`$ different tight words coexist. [The fixed-frequency order test](../om-outer/orders.md) forces a counting bound. Equations (5)–(7) retain an entire smaller direct family, with one common scale and its actual negative body. Positive pair entries, full moment rank and fixed singletons therefore do not remove the uniform question. The minimum over bodies and the charge above counting order remain unpaid. The [one-way transfer, fixed layout and evidence pin](incidence.md#scope-and-comparison) are unchanged. This is a hand argument with no external comparison-body premise or priority claim.

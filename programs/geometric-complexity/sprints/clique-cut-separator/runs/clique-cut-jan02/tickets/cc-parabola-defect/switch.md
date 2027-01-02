# A forced increase between two mixed prices

PARABOLA · [slack](../../../../../../OBLIGATIONS.md) · author argument. The [pure-to-mixture decrease](drop.md) costs only a logarithmic factor. Trying to keep that property **again** between intermediate rows costs cubic width. Even preserving zeros under these interpolations suffices. Below, a quantitative version uses the actual deficit at a losing vertex as denominator.

## What has to increase

Use the [real triple model](heights.md#exact-price) with an arbitrary body, arbitrary joint width $b$, and dictionary $`F_i(x,q)`$. Write $`f_i(q)=F_i(\ast,q)`$. A payment at $y$ means **any** nonnegative row $`c(y)`$ giving the full table there. In particular
```math
         d_q(y)=h(y)-q\cdot y=\sum_i c_i(y) f_i(q).
```
Here $y$ is a unit pair reading. Alternatively take $y$ to be a probability law itself and pull all linear scores back to laws. Both statements below hold even for the latter interpretation, allowing different payments for the same reading. Work inside the relative interior, so all tests can use mixtures with strictly positive mass on **every** triple.

Let $z$ be a genuine unit price at which some partial coloring guarantees zero word loss while leaving $N$ labels free, regardless of their colors. Allow $z$ on the boundary. Use any relatively open convex neighborhood of $z$, as small as desired. For $N$ a fixed positive fraction of $m$, one has the following alternative.

1. The width is $`\Omega(m^3)`$.
2. Inside the neighborhood there are a vertex $q$, a mixed price $y$ with $`d_q(y)\gt0`$ and a common fraction $`0\lt\alpha\lt1`$ such that **every** $i$ with $`f_i(q)\gt0`$ has a pair of mixed endpoints $`A_i,B_i`$ there with
```math
 \begin{aligned}
   y&=(1-\alpha)A_i+\alpha B_i,\qquad
   \delta_i=(1-\alpha)h(A_i)+\alpha h(B_i)-h(y)\gt0,\\[0pt]
   d_q(A_i)&=0,\qquad c_i(A_i)=c_i(B_i)=0 .
 \end{aligned}                                                       \qquad (1)
```
The endpoint zeros hold for **every** admissible payment there. For **any** admissible payment at $y$ some one of these interpolations has
```math
   f_i(q)\big[c_i(y)-(1-\alpha)c_i(A_i)-\alpha c_i(B_i)\big]
                     \ \ge\ d_q(y)/b .                              \qquad (2)
```
The endpoints can be fixed before the payment at $y$ is chosen. They may differ by coordinate. The increase in (2) contributes to a **single actual column**. The complete column has decreased by $`\delta_i`$, just as every other column has. The statement survives optimization, real rescaling of dictionary entries and adding any other body with its costs counted. It imposes no hypothesis on the size, precision or regularity of factors.

The second conclusion holds on open sets adjacent to many distinct hyperplanes if $`b=o(m^3)`$. A more general restriction also costs cubic width. Suppose that for each $i$ the prices where $`c_i`$ must vanish by a winning zero-word column can be covered by convex sets throughout which the selected $`c_i`$ is zero, with polynomially many sets in total. Only the portion inside the neighborhood and relative interior is needed. Then $`b=\Omega(m^3)`$. This applies to convex zero sets and to polynomial unions of convex sets. In particular subcubic width requires a genuinely different response to mixing intermediate rows from the response achievable for **every** law on pure rows.

## A facet with two possible orientations

Work first on the relative interior of the price domain intersected with the chosen neighborhood. This is a relatively open convex set $V$ in its affine span. The support is the maximum of finitely many linear scores. A wall here means the affine hull of an interior facet between two full-dimensional regions of different maximizing scores. Identify identical restricted scores and fix vertex representatives. At an ordinary point $`x_0`$ in the relative interior of the facet there is a small ball with two open sides where the corresponding scores win. This follows by discarding tie planes distinct from the facet plane. Scores tied throughout the plane but strictly lower off it cause no problem.

Call the representatives $`q,r`$ and orient the wall by $`H(y)=(r-q)\cdot y`$, with $q$ winning on the negative side. For each coordinate set
```math
  K_i=\{t\in V:\ \text{some winner }s\text{ at }t\text{ has } f_i(s)\gt0\}.
```
Every payment vanishes at $i$ throughout $`K_i`$, by the zero word and nonnegativity. We may even use only open winning regions in this definition for (1). In that case take closures for the next counting argument. Let $`I_q=\{i:f_i(q)\gt0\}`$ and define $`I_r`$ similarly. Both are nonempty since the respective vertices incur strict deficits across the facet.

If for some $`i\in I_q`$ there is no point of $`K_i`$ with $`H\gt0`$, its closure lies in $`H\le0`$ and contains the facet patch. If also some $`j\in I_r`$ has no point of $`K_j`$ with $`H\lt0`$, the two closures intersect exactly on a subset of the wall containing this patch. The affine hull of their intersection **determines the wall**. In this case $`i\ne j`$ because their closures contain the respective open sides. Thus at most $`\binom b2`$ different walls can fail in both orientations. These sets and this count are local to $V$.

For every other wall choose the successful orientation, interchanging $`q,r`$ if needed. For **each** $`i\in I_q`$ take $`B_i\in K_i`$ with $`H(B_i)\gt0`$. Fix $`\alpha\gt0`$ so small that
```math
                        A_i(y)=(y-\alpha B_i)/(1-\alpha)
```
at $`y=x_0`$ belongs to the ball for every $i$. It has $`H(A_i)\lt0`$. This remains true for all $y$ sufficiently close to $`x_0`$ on the positive side, simultaneously, since the list is finite. There $`d_q(y)=H(y)`$, $`d_q(B_i)\ge H(B_i)`$ and
```math
              \delta_i=\alpha d_q(B_i)-d_q(y)
                   \ \ge\ \alpha H(B_i)-H(y)\ \gt0 .
```
This proves (1) using actual mixed endpoints. The sum over $`I_q`$ of the left sides of (2), with the respective endpoint choices, equals $`d_q(y)`$. At least one term is at least $`d_q(y)/|I_q|`$. This proves the quantitative statement. In particular requiring the existence of **one** payment at $y$ inheriting all these zero coordinates is already too strong at such a wall.

## Allowing a convex cover

Use the full $`K_i`$ including ties. Suppose each is covered by a finite list of convex subsets of $`\{t\in V:c_i(t)=0\}`$, with $L$ pieces in total. No closedness or continuity is needed. At any wall patch the entries in $`I_q\cup I_r`$ all vanish compulsorily. Choose one covering piece per entry so their intersection contains a relatively open subpatch in the wall. Indeed the finitely many joint choices give convex intersections covering the patch. If each intersection with the patch had lower affine dimension, finitely many proper affine subspaces would cover an open set. Use a ball within the wall for the patch.

Some chosen piece for $`i\in I_q`$ must lie wholly in $`H\le0`$. Otherwise each has a point with $`H\gt0`$. The convex hull of the common subpatch and any such point contains a short segment from the center of the subpatch along the **same** transverse normal into $`H\gt0`$. To see this, subtract the required small fraction of the point from a normal displacement and divide by the remaining weight. This gives a point in the wall tending to the center. With finitely many pieces the displacement can be common. Then every coordinate in $`I_q`$ vanishes at a strict loss, impossible. Likewise some chosen piece for $`j\in I_r`$ lies wholly in $`H\ge0`$. The intersection of these two pieces spans the wall and lies in it. A piece confined to the wall could serve twice. Hence the number of distinct walls is at most $`L(L+1)/2`$.

This argument uses only zero sets of **row coefficients**. It makes no convexity assumption on where a vertex uses particular products, nor does it count a region as a physical inequality.

## Why there must be many different walls

Use the [fixed-wall result](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/walls.md) at `bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf`. Let $M$ count our distinct wall planes. The support is affine on each part cut out in $V$ by these planes. Indeed a generic path inside one open part changes full-dimensional winning regions only across facets. It cannot cross one there. Continuity gives the assertion on common faces as well. The statement extends up to the boundary of the genuine domain **inside the neighborhood**. For clarity, take any two such points with the same signs, including equalities. Perturb each by the same small fraction toward a generic interior point. All perturbed points and their joining segment have common strict signs. Pass the affine identity along that segment to the limit.

In the law version every facet equation is the difference of two actual vertex scores and hence factors through the pair observations. It gives one affine comparison on those observations. On the neighborhood restrict to the copy
```math
                         (1-\rho)z+\rho W ,
```
where $W$ ranges over all unit triple laws on the $N$ free labels and $`\rho\gt0`$ is sufficiently small. Here and in the law version use the indicated affine map on the input coordinates. Every test word has loss exactly $`\rho U_W`$ under the partial coloring. A vertex still pays its full deficit from the restricted support, even if its restricted score fails to be a vertex after restriction. Affine constant terms on unit readings are linear by the mass identity. Keep preimage vertices for the restricted body, or simply use the common winner on any affine subcopy. Divide the rows and scores by $`\rho`$. The $M$ comparisons restrict to at most $M$ fixed hyperplanes on free pair readings, ignoring constant tests. Thus the hypotheses of the cited result apply to the full word test, with no assumption about cell vertices.

In particular, for all integers $`u\ge3`$, $`s\ge1`$ with $`2su\le N-6`$,
```math
         b\lt\tfrac85\binom u3\quad\Longrightarrow\quad
                         M\ge u^{2s-1}.                              \qquad (3)
```
This is [equation (1) there](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/walls.md). The proof freezes the comparison signs on a copy of all moving triple laws by using opposite copies of labels and a positive tight background. A common actual vertex then pays the monochromatic tests for four sign patterns per moving triple. The rectangle count gives the stated constant.

For any polynomial bound on $M$, choose constant $s$ sufficiently large and $`u=\lfloor (N-6)/(2s)\rfloor`$. This gives the claimed cubic price for the convex-cover condition and for exclusion of (1)–(2). If $`b=o(m^3)`$ choose $`u=\lceil(10b)^{1/3}\rceil+4`$ and $`s=\lfloor(N-6)/(2u)\rfloor`$. The width is at least $`\binom m2`$ by [the word difference argument](drop.md#checks-and-limitations). Hence (3) gives at least
```math
                  \exp\big(\Omega(m b^{-1/3}\log m)\big)
                            -\binom b2
```
distinct planes admitting the quantitative test. With a convex cover, $`L(L+1)/2`$ must instead be at least $`u^{2s-1}`$. This charges a prescribed cover when available. A general list of $b$ products does not impose polynomial $L$.

### Anchors and direct transfer

The partial coloring exists at any pure triple by fixing two labels opposite. It exists at the common reading of the two parity laws by giving opposite colors to two banks. It also exists at the normalized corrected test $`W(2J+t_0+\mu_x)`$ in the [packing correction](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/packing-correction.md) at the same pin. All its atoms select one label per bank. Fix two banks opposite and leave the largest bank and all unused labels free. This is a separate coloring from $x$ used in proving the repaired bound. For disjoint blocks make these choices per block. At least a third of the labels remain free. The argument thus applies even if no labels outside the banks were reserved. The numerical test takes place arbitrarily close to the indicated reading, with no assertion of a switch **at** that reading.

For the direct price $`B(n)`$ take $`m=3r+2`$ proportional to $n$ with $`2m\le\lfloor n/12\rfloor`$. Use [the real section](../cc-parabola-section/transfer.md#the-local-price) at `61f5a64c04869fa19a8d228bf81601e7e651d110`, including [common padding](heights.md#exact-price). Fix the same small positive radius for the whole normalized triple copy. The map into actual direct prices is affine. It scales deficits of all retained vertices and interpolation drops by that radius, maps the zero word to the original zero word and leaves the width bound unchanged. Padding preserves the table by switching off appended labels in the tests. If one works with mask laws, choose one genuine law above each embedded triple and mix them affinely on the triple simplex. Hence both (1) and (2) hold on genuine direct mixtures in the second alternative, with actual original vertex columns. A polynomial convex cover of the required zeros on the direct domain pulls back to one on this copy. This gives a direct cubic price **under the condition**. It does not obtain such a bound for arbitrary $B$, or use any grid conversion.

## Why compare with the remaining deficit

A cheap comparison can swamp the change relative to the interpolation drop. On six labels put $`u=p_1-p_2`$, $`v=p_3-p_4`$ and consider the support
```math
       h_T=(2+T)|u|+(v-|u|)_+
         =\max_{\sigma=\pm1}\{(2+T)\sigma u,(1+T)\sigma u+v\},
                 \qquad T\ge0 .
```
This adds just the segment with support $`T|u|`$ to the body at zero scale. Use the four scores listed, and the following four row coefficients.
```math
         c_1=(v-|u|)_+,\quad c_2=(|u|-v)_+,\quad
         c_+=|u|-u,\quad c_-=|u|+u .
```
The deficits in the two families are $`c_1+(2+T)c_\sigma`$ and $`c_2+(1+T)c_\sigma`$, respectively. All ties and losers are included. This costs four simplex inequalities and four products, plus $`\binom63`$ products to pay the word losses directly from the true law. When indexing by readings choose one law per reading. The first four coordinates are independent of that choice. The dictionary entry for $`c_1`$ already has maximum one.

For any interpolation with $`c_1=0`$ at both ends and $`c_1=d\gt0`$ inside, let $R$ be the average endpoint absolute value of $u$ minus its value in absolute value inside. Then $`R\ge d`$ by linearity of $v$ and the endpoint inequalities $`v\le|u|`$. Thus
```math
             \delta=(2+T)R-d\ \ge\ (1+T)d .
```
Yet if $`u\gt0`$ inside, the entire positive deficit at the first positive-sign vertex is exactly $d$.

[switch.py](switch.py) uses strictly positive laws on the line $`u=(1-2t)/4`$, $`v=1/8`$ for $`0\le t\le1`$. Half the mass is uniform on all triples and half independently chooses one label per pair. For the latter, use mean signs $`(1-2t)/2,1/4,0`$ within the respective pairs, with the first label positive. Use $`t=1/3`$ at the common target, $`\alpha=2/5`$ and right endpoints $`5/6,23/48`$ for the two active coordinates $`c_1,c_+`$. The corresponding left endpoints are $`0,17/72`$. Each coordinate is forced to be zero at its own two endpoints by the two winning vertices. The deficit at the first positive-sign vertex is $`1/24`$. Its entire value comes from the new $`c_1`$ in this list. The two interpolation drops are $`(27+16T)/120`$ and $`1/240`$. All 1,560 column identities passed at $`T=0,100,10^{60}`$, including every zero word. This is an example of a change of scale. It makes no lower bound claim about the size of this particular witness.

[Switch.lean](Switch.lean) verifies the scalar crossing sign and drop, compulsory zero, extraction of (2) from the sum and the last amplification inequality. The four axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The existence of the endpoint configurations, hyperplane count, use of the earlier theorem, localization and transfer are by hand.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-defect
python3 -B "$d/switch.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Switch.lean")
```

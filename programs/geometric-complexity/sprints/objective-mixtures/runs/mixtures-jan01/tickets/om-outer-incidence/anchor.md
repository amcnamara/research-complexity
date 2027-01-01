# The full rate question on the ridges of one pure facet

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author argument.** Fix **in advance** one pure mask $A$, one pin $`a\in A`$ and a partition of the other $2r$ labels outside $A$ into $r$ pairs. In [direct pair space](incidence.md#1-which-supports-are-charged), every full-dimensional admissible outer body has a facet exposed at $`w_A`$. For a local indicator test keep only

* the open winners on this facet,
* neighboring facets along its ridges whose normals pair negatively with a mode $01$ word selecting the pin and one label from each prescribed pair.

The proposed uniform $`\omega(D\log D)`$ lower bound for all fixed lift budget constants is **equivalent** to the same bound on this local test. The equivalence allows a constant change of size and of the budget constant. It persists for refinements where the actual neighboring normals are arbitrarily close to the pure price, even after removing the inexpensive sublists in [traces](traces.md) and [edges](edges.md).

Already on the local winners alone the full [GLUE counting term](../om-glue/blocks.md) survives. An obstruction above that term still requires a new argument.

## 1. There is always a facet

Use $k=3r$, $`r=\lfloor n/12\rfloor`$, $`d=\binom k2`$ and $`D=n(n+1)/2`$, with $r$ sufficiently large. Write $`P^v`$ for the face maximizing $`v^\top y`$ on $P$. Let $`F=P^{w_A}`$, $Z$ the open winners on the entire mixture simplex and $`Z_A=Z\cap F`$. This list is nonempty by continuity. It supplies the support of $F$ on **every** actual mixture $v$, since for sufficiently small $`\theta\gt0`$,

```math
      P^{(1-\theta)w_A+\theta v}= F^v .                              \qquad (1)
```

Indeed the finitely many vertices off $F$ have strict gaps at the anchor. Every listed vertex wins on open regions arbitrarily close to the anchor, by taking segments toward its strict wins. Conversely an open winner with that accumulation property belongs to $F$.

For any $`z\in Z_A`$ and any word slope $b$ with $`w_A^\top b=0`$, a small step $`z-tb`$ lies in $F$, by the signs on incident facets and strict slack elsewhere. The span of these slopes is exactly $`w_A^\perp`$. To check this, a vector $y$ orthogonal to them vanishes outside the pairs within $A$, by the individual pair words. Write $`m,p_i`$ for its mass and singleton readings. The two-label absence words on $A$ are tight too, so

```math
   y_{ij}=p_i+p_j-m \quad(i,j\in A,\ i\ne j).
```

Sum over the other endpoint. Since $`\sum_{j\in A}p_j=rm`$, this gives $`(r-1)p_i=(r-2)p_i+m`$. Thus $`p_i=m`$ and $`y=m w_A`$. The steps from $z$ now give $`\dim F=d-1`$.

Each facet of $F$ is a ridge in $P$, contained in precisely one other facet $G$ of $P$ by the two extreme rays of its two-dimensional normal cone. Its defining inequality in the affine hull of $F$ may be taken from $G$. For any tight word, its sign there is unchanged by adding any multiple of $`w_A`$ to the normal. Thus marking the ridge by the designated list of tight words uses exactly the original signs.

## 2. What one projection at the facet pays

Let $p$ be the size of any lift of $P$. Restrict to the inverse image of $F$ by an equation. Let $L_A$ index the inequalities with positive slack **somewhere** on that inverse image. Write $`p_A=|L_A|`$. All other constraints there can be replaced with equations. This gives a lift of $F$ of cost $`p_A`$. At listed points keep the originally chosen preimages. For a neighboring facet keep its supporting certificate on the indices $L_A$. It still gives exactly the slack, since the discarded terms vanish identically, and the inequality attains equality on the ridge.

Let $`h_A`$ be the indicator price in $`[0,1]^{L_A}`$ for the listed points and ridges. Every valid full indicator body projects to a valid local one **after restricting to the face where coordinates outside $L_A$ vanish**. This face contains the required indicators, and a forbidden local intersection would give a forbidden original one. In a lift of the indicator body we may therefore also charge just the inequalities with positive slack somewhere over this face. In particular $`h_A\le h`$. The same conclusion holds if one first cuts also by the zero support of any dual optimum for $`w_A`$, that is, imposes zero coordinates at all its positive multipliers.

For $`r'=\lfloor(r-2)/3\rfloor`$ put $`n'=12r'`$. Then

```math
                   B(n')\le h_A+4p_A+1.                              \qquad (2)
```

First consider only the designated word slopes $b$ and zero. Let $S$ be the slack table of the marked ridges on $Z_A$. It is strictly positive by admissibility. The [single-shift argument](incidence.md#1-which-supports-are-charged) gives a nonnegative factorization of $`S-\epsilon\mathbf1\mathbf1^\top`$ of width at most $`h_A+2p_A+1`$ for some **one** $`\epsilon\gt0`$. No rows means no charge. All other ridge slacks are paid unchanged with $`p_A`$ factors, using the lift of $F$.

Impose those two blocks of factored inequalities as slack equations with a common vector of nonnegative variables, in the affine hull of $F$. As in [facet shrink](../../reports/2027-01-01-facet-shrink.md#from-a-shifted-matrix-to-every-physical-column), the projection $Q$ costs at most $`h_A+3p_A+1`$, contains $Z_A$ and lies in $F$. Thus (1) gives support agreement at every actual price. By finiteness one dilation $`\gamma`$ gives

```math
                  \gamma Q-b\subseteq\gamma F
                   \quad\text{for every designated }b\text{ and zero}.
```

All these translations are parallel to $F$. Every unmarked ridge has the correct sign on this very list. The positive margin pays for every remaining ridge. Preimages in the lift of $`\gamma F`$ and supporting multipliers therefore give a common joint width $`p_A`$ for these words and every vertex of $`\gamma Q`$. This charges ties and losing sums, with free equations and possibly unbounded fibers.

**The smaller direct family.** Designate a first and second endpoint of each pair in the bank outside $A$. Reserve $`3r'`$ pairs for the smaller labels and two more for fixed hits. Choose $`r-r'-2`$ labels of $`A\setminus\{a\}`$ as padding. Each smaller pure mask gives one actual original mask comprising this padding, the two first endpoints for fixed hits and the first endpoints for its $`r'`$ selected labels. Take averages with the same weights.

For a smaller word $`(s,t,V)`$ take the pin and exactly one endpoint from every pair. On the label pairs take the first endpoint just on $V$. Take the first endpoint on the first $`s+1-t`$ fixed-hit pairs, and the second endpoint on all remaining pairs. At the anchor the hit count is one. At a mapped mask it is exactly $`s+1-t+|V\cap A'|`$ for the smaller mask $`A'`$. Thus the mode $01$ loss is the smaller direct loss in **all four modes**.

The price map on smaller pair vectors is linear. Frequencies on two data endpoints are entries, those on one with a fixed label are singletons, and fixed pairs use the mass or zero. Project the negative body by its transpose. The cost cannot increase, support deficits pull back exactly and every image vertex has a preimage among vertices. The preceding joint width restricts to the required table at the smaller size. This proves (2).

For a less restricted word list one can take $`r'=\lfloor(2r-2)/3\rfloor`$ instead. Use $`3r'`$ bank labels and two fixed hits, keeping the pin and allowing **any** subset of the bank. The same padding and counts work.

## 3. Equivalence and proximity

Suppose first that the local super-counting claim holds for every budget constant. Then so does the full one, since $`h_A\le h`$. Conversely a failure locally gives, along an unbounded sequence of sizes, $`p,h_A=O(D\log D)`$. Equation (2) gives the same order for the full direct price at an unbounded sequence of smaller sizes, since $`n'=\Theta(n)`$. The [capped outer lift](../../reports/2027-01-01-facet-shrink.md#from-any-successful-table-to-a-shifted-matrix) and [indicator comparison](incidence.md#1-which-supports-are-charged) then give admissible bodies with both charges at counting order, contradicting the full claim. This implication allows changing the body. It does not say that one local lift completes the original supplied body.

There is a version using **only actual neighbors as close to the anchor as desired**. For any prescribed $`0\lt\delta\lt1/2`$, refine by adding segments from zero for the four forms per pair $e$,

```math
             w_e+\delta m,\quad w_e-\delta m,\quad
             w_e-(1-\delta)m,\quad w_e-(1+\delta)m .
```

Every pure anchor has strict signs. On any normal cone meeting the anchor in the sense that the vertex is exposed there, the same signs hold weakly by the summand's forced endpoints. Thus every incident normal $y$ has $`|y_e-w_{A,e}m(y)|\le\delta m(y)`$ throughout. A nonzero one has positive mass. The normalized neighborhoods of different pure masks are disjoint. This is one $`O(d)`$ refinement for **all** anchors simultaneously. Admissibility is preserved as in [traces, section 4](traces.md#4-the-residual-question-after-arbitrary-redesign).

For a full uniform lower bound, it suffices to prove the local one just on refinements by these segments and the summands of [traces](traces.md) and [edges](edges.md). In fact a failure of the full bound gives a cheap sequence of physical pairs via the single shift. Adding common summands preserves every translation and the required supports. The indicator cost of the refined outers remains at counting order by the same comparison. Conversely (2) still applies to all such refinements. On their local tests one may also discard the two inexpensive sublists there, since their indicator bodies restrict to the local face as above. Intersecting with these restrictions costs only $`O(D\log D)`$ and restores the omitted exclusions. The [pure ridge construction](incidence.md#2-forcing-many-marked-ridges-with-one-zonotope) can use tilt sufficiently small to preserve all additional strict signs.

## 4. The leading counting term still occurs locally

For **every** admissible body with polynomial $p$, even with no marks, the local point test inside its box forces

```math
             h_A\ \ge\ (2-o(1))r^2\log_2 r .                           \qquad (3)
```

Use a possibly larger word list for this proof **only**. For every word tight at the anchor, all $`\gamma z-b`$ with $`z\in Z_A`$ belong to $`\gamma F`$ for one sufficiently large $`\gamma`$. This follows from the same sign test as section 1. With $`\gamma\,\mathrm{conv}(Z_A)`$ as negative body for the width argument, (1) gives joint width $`p_A`$ on these words and zero for all mixtures. No price for that negative hull is inferred.

Here are the details of applying [GLUE's incomparable lists](../om-glue/blocks.md#many-arrays-each-leaving-whole-blocks-free) to this restriction. Its item, gap, selector and filler labels use at most $`3r-5`$ places, since the items and gaps use at most $`r-1`$ and the selectors and fillers use $`2r-4`$. Its selector count $`2(r-2)-2\lceil r^{2/3}\rceil`$ exceeds $`r-1`$ for large $r$. Choose the unused pin $a$ and put **all other anchor labels among the selectors**. Add the unused pin to every mode $01$ test word of that proof. The pin is absent from all defining and rival masks. Exactly one selector is active in each test word, so the anchor hits once or twice. Hence all required words belong to our width restriction.

In the [containment contradiction](../om-glue/blocks.md#why-containment-would-put-a-hard-table-in-one-cell), take the generic tight mixture for these enlarged words. The defining masks are still tight. In the padding argument the extra pin is a constant one. The other selectors still give at least $`r+2`$ constant zeros. The exchanges using a constant one, the opposite pair, and the product-bit triples remain available with the extra pin omitted unless chosen as that constant. The rival masks give exactly the original zero or three constant hits for the dummy and zero or two besides the tested bit for each variable item. Consequently the same quadratic differences vanish on the padded independent subsets, where the extra pin is again omitted. A containment would give the same width $`(3/2)^{\lceil(\log_2 r)^2\rceil}`$ lower bound in one cell, exceeding $`p_A`$. This checks the uses of additional words and rows in that argument.

Thus the $`(2+o(1))r^2\log_2 r`$ logarithmic count applies to winner lists of $Z_A$ on $F$. For each such price use a supporting certificate in the face lift. Zeroing its positive support intersects the local indicator body in a face containing exactly the corresponding required indicators. Distinct lists force distinct faces by complementary slackness. Counting active sets in its extension proves (3) as in [traces, section 5](traces.md#5-what-the-indicators-cost-even-without-any-marks). The same counting argument gives the bound for $`p_A`$. No charges on different anchors have been added.

**First missing implication.** One has to force super-counting cost for avoiding the remaining marked ridge supports **at this one facet**, with all its open winners in the same indicator projection. The box alone handles all the counting traces. Neither (2) nor (3) adds an independent charge for avoidance. The result uses the [same run pin](incidence.md#scope-and-comparison), the same one-way transfer and the same fixed-order limits. The face and rate deductions are by hand, without an external comparison-body premise.

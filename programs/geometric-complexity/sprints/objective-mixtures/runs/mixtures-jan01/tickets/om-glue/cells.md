# A small common dictionary with exponentially many interpolation formulas

**GLUE · [slack](../../../../../../OBLIGATIONS.md) · author result.** Even on a segment of the [specified mixtures](../../../../MODEL.md), the number of scalar affine formulas used in interpolation can be exponential in the number of fixed factors. The separation holds with actual support losses at every negative vertex. It also holds on the whole simplex if one pays separately for all pure target rows. This last charge is exponential in the number of labels.

## Which finite test is exact

Use `8260d9f6d8e0fdb95caf9871c93a1034d85aece1` for the model. Let $P$ be the convex hull of its direct prices, with $`r=\lfloor n/12\rfloor\ge 1`$, $`k=3r`$, $`D=n(n+1)/2`$. Write $`H_x(u)=-u(p(x))`$ and $`T_q(u)=h_Q(u)-u(q)`$. For fixed $Q$ one may keep just the **distinct** prices $u$. Choosing any mixture over each price preserves every entry, and the same price row can be copied back to all its mixtures.

For each vertex $q$ use the closed cell $`K_q=\{u\in P:T_q(u)=0\}`$. On it **all** the columns $`H_x+T_z`$ are affine, including those with $`z\ne q`$. The joint width equals the nonnegative rank on the union of cell vertices, with every word and every negative vertex retained. Indeed a single table of column vectors on that union extends by interpolating its row coefficients in the chosen cell. Pick one representation on a tie. One may also triangulate the complex with a common ordering of its vertices and interpolate consistently on common faces. No bound on the number of cells follows. The same proof in the probability simplex gives the same width.

Here are the checks behind this reduction.

* For $`j=\lvert A\cap V\rvert`$, substitution gives $`H_x(u_A)=t(1-s)+(s-t)j+\binom j2`$. Its three forms for equal bits, $`(s,t)=(1,0)`$ and $`(0,1)`$ are respectively $`\binom j2`$, $`j+\binom j2`$ and $`g(j)=(j-1)(j-2)/2`$. All are nonnegative and the zero word always wins. Thus $`h_{C_n}(u)=0`$ for every mixture, with no assumption about its other winners.
* A lift of $`C_n+Q`$ supplies the inequality slacks of any fixed preimage of each word plus vertex. Each pulled back support is attained and finite. Duality supplies nonnegative inequality multipliers, with equality residuals zero. This uses no boundedness of the fibers. It proves $`B(n)\le V(C_n)`$ after charging the same negative lift. It imports no lower bound for $B$.
* For one fixed order, the [specified old extensions](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md#padded-prices) at `19ff3ae9718fda1dc943a945b74c47ec05f5613e` have quadratic readings in the mask on all directions. Their image contains all direct readings by subtracting a common winning word on the [second part](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-target-rows/rows.md#a-single-face-with-two-families-of-tests) from its words. Those direct moment vectors span the relevant coordinates by singles and doubletons. Conversely the direct coordinates $t$, $`tv_i`$, $`v_iv_j`$ span all quadratic mask readings. Choosing sections of the common image gives linear maps of negative bodies preserving all readings and hence all deficits. Lift cost cannot increase. Each image vertex has a preimage and convex interpolation provides all other points using fixed weights. Duplicate columns suffice for the direct table. In reverse, first-part losses at the fixed order add one row-independent nonnegative term to the common-word deficit. Thus $`B\le\widetilde B\le B+1`$ at the prescribed sizes, with no simultaneous conclusion over orders or identity of the actual bodies.
* The [complete columns](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-complete-columns.md) at `4da9a12d2695bc44a1b1b56aa968f02750b50a3a` use **integral** pure coefficients to compensate a failed local condition. The [later intervals](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md) at `5cb26f97436ee5a16be9c8e44627db583e8f5ff2` exploit common negative winners across different intervals on those particular bodies. The latter comparison allows width at most three on each interval. Here one interval has many changes of optimizer. Neither earlier estimate prices an arbitrary redesigned dictionary on the entire simplex.

## One frequency, all its optimizer cells

Fix an integer $`p\ge2`$ and $`N=2^p-1`$. Put $`x=N\Pr_\lambda(1\in A)`$. In the next calculation $x$ is the frequency coordinate and words are denoted by $w$. Use the following negative body with vertices indexed by $`0\le j\le N`$,

```math
 Q=\mathrm{conv}\{q_j\},\qquad q_j=2Nj\,e_{tv_1}+j^2 e_t,
 \qquad u(q_j)=2xj-j^2 .
```

The winning interval of $i$ is $`[i-1/2,i+1/2]\cap[0,N]`$ since the score is $`x^2-(x-j)^2`$. All vertices win strictly somewhere. On a common boundary exactly two win and every other vertex loses. For example at $`x=1/2`$ vertices zero and one tie and vertex two loses two.

The [consecutive parabola reflection](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-witness-vertices.md#a-sufficient-condition-on-a-finite-set-of-prices) at `5d38de6a4f5cc3281c40407d6522312370ebc94d` costs $`2p`$ inequalities. For completeness, double the list ending at $`(N-1)/2`$ by attaching $`y\le j\le N-y`$ over an old point $`(y,z)`$ and mapping to $`(j,z+N(j-y))`$. Both affine endpoint maps send the old parabola vertices to the required vertices. Intermediate points are convex combinations of endpoints. Start from a point. Scaling the first output coordinate by $`2N`$ and embedding gives $Q$.

The following **same two factors per level** give every negative loss. Put $`y=\min(j,N-j)`$, $`a=(2x-N)_+`$, $`b=(N-2x)_+`$. Write $`T^{(p)}(x,j)`$ for the negative deficit. Then

```math
 T^{(p)}(x,j)
 = T^{(p-1)}(x-a,y)+a(N-y-j)+b(j-y),
 \qquad T^{(0)}=0 .                                                 \qquad (1)
```

At the two endpoints over $y$ the score difference is $`(2x-N)(N-2y)`$. The larger score is $`2(x-a)y-y^2+aN`$, and the last two terms of (1) pay exactly the difference to the chosen endpoint. Taking the support over all $y$ proves (1), also at equality. This calculation holds for real arguments, including the folded arguments at subsequent levels. The two row entries depend only on the folded frequency, and the two column entries only on the folded index. They are nonnegative. Concatenating across the $p$ levels counts the entire union once. In particular these formulas at the exact cell vertices extend by the finite test above, even if different choices of interpolation coefficients are made in the interiors.

On the segment between any pure mask excluding label one and any pure mask including it, add the two endpoint target profiles, weighted by $`1-x/N,x/N`$. On the whole simplex, instead add one target profile per mask, with its probability as coefficient. For $`M=\binom{k}{r}`$ the bounds are

```math
\begin{aligned}
 p &\le b_{\text{segment}}\le 2p+2,\\[0pt]
 p &\le b_{\text{simplex}}\le 2p+M,\qquad \mathrm{xc}(Q)\le 2p .
\end{aligned}
```

The lower bounds hold for this $Q$. The positive index set of the row vector determines the zero-word columns of zero loss, and the $`2^p`$ unique winners give distinct sets. Each cell separately on the segment needs at most two factors, by its endpoints. A separate list per cell would miss the logarithmic scale. The choice $`p=M`$ gives a separation on every mixture, at total cost at most $`5M`$. This does **not** attain the sprint budget.

## A count that cannot be charged to width

Allow a finite list of scalar functions $`\ell(u)+c\,h_Q(u)`$ with $`\ell`$ affine. Any row slot may select any member independently at every price. On the segment even an affine dependence on the entire mixture instead of $u$ is allowed. If the list supplies all row coefficients of any exact factorization, its length is at least $`N/2`$.

Indeed just to the right of $`x_i=i+1/2`$, the zero-word column at $`q_i`$ has strictly positive loss tending to zero. Some slot paying it uses the same list member along a sequence approaching the switch, by finiteness of both lists. Its fixed column value is positive. Nonnegativity forces the chosen function to vanish at the switch by continuity, though the slot need not itself be continuous. The same function takes positive values along the sequence. Restricted to the segment its values at switches have the form

```math
                  a+b(i+1/2)+c\,i(i+1) .
```

Three distinct zeros would give $`a=b=c=0`$ and contradict payment. Each member therefore serves at most two of the $N$ switches. This argument permits all signed kernel corrections for the shared columns. In particular a lower bound on the number of affine formulas, even modulo one common support, requires a further argument before it can charge distinct nonnegative factors.

## Verification and attribution

[Bogomolov, Fiorini, Maksimenko and Pashkovich, v2, Lemma 1, 20 February 2015](https://arxiv.org/pdf/1401.8138v2#page=3) give the polygon lift ([published edition](https://doi.org/10.1007/s00454-015-9682-1)). [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1, 16 May 2014](https://arxiv.org/pdf/1204.0957v3#page=7) give the polyhedral pair comparison up to one inequality ([published edition](https://doi.org/10.1287/moor.2014.0694)). Here attained supports give exact dual prices. The explicit simultaneous gap calculation and the contrast with the number of scalar formulas are the claims tested here. The shared index, semantic queries, preprint statements and sample citation checks used arXiv 316 through 29 December 2026, S2AG CS v2 of 10 November and Crossref links through July, with partial OpenAlex updates. Some reference lists were empty and the local historical index reported staleness. Journal numbering and priority remain open.

[Exact replay](cells.py) checked 175,968 direct price evaluations, 254 cells, 247 switches, 21,096 losing entries at switches, 65,532 gap comparisons and 4,986 triples. [Lean](Fold.lean) checks the local fold algebra, signs, endpoint and switch identities and the three-zero obstruction. Five axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. Interpolation, the geometric reductions and the asymptotic comparison are hand arguments. No independent review is claimed.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue
python3 -B "$d/cells.py"
(cd lean && LEAN_PATH="$`(printf '%s:' "`$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$`HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../`$d/Fold.lean")
```

# Two excess dimensions and a lift bound for triple prices

CHECK of [GLUE, equations (1) and (5)](https://github.com/amcnamara/research-complexity/blob/04006cf0ccfc4be27d4274dbfc609f1b84f8d6ac/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover/overlap.md) at `04006cf0ccfc4be27d4274dbfc609f1b84f8d6ac` for [slack](../../../../../../OBLIGATIONS.md). The review pin records 37 file digests. The verdict covers only the three requested inequalities.

## Verdicts

Use the [triple and contact definitions](https://github.com/amcnamara/research-complexity/blob/04006cf0ccfc4be27d4274dbfc609f1b84f8d6ac/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover/contacts.md#counting-patterns-with-row-dependent-masses). Every probability law on physical triples is allowed. Its price $w$ consists of pair frequencies. Write $`h(w)=\max_{z\in R}w^\top z`$ for an arbitrary nonempty real edge polytope $R$. For a fixed labeling by constants and signed bits, a tight triple is always mixed. A display has positive total mass on one signed three-bit pattern, up to simultaneous reversal, and all other mass on tight triples. The maximum number of distinct patterns admitting displays at one labeling and one common maximizer is $H$. The laws may differ.

Use natural logarithms. The dimension excess $j$ is the affine dimension of the lift after quotienting by lineality, minus $`\dim R`$. Each factor excess is the dimension of the span of its vectors minus the ordinary rank of the entire table.

| Statement | Finding |
| --- | --- |
| Lift of $R$ with $a$ inequalities and dimension excess $j$ after removing lineality | **Confirmed.** For sufficiently large $N$, $`H\le 2^{-48} N^3/\log^3 N`$ suffices for $`a(j+N(1+H)^{1/3}\log N)\ge N^4/(4\cdot 8^4\cdot 84)`$. |
| Row excess $u$ of a width $b$ factorization | **Confirmed.** $`(s^2-s)^2\le b(u+3s+1)`$. |
| Column excess $v$ of the same factorization | **Confirmed.** $`(s^2-s)^2\le b(v+3s)`$. |

Both factor statements hold for every prime $`N/8\lt s\le N/4`$, with no condition on $H$. They use the full real nonnegative factorization on all colorings and all vertices, including the losing columns. The table is

```math
 S(w,x,z)=\Pr_w(\text{monochromatic in }x)+h(w)-w^\top z .
```

The notation $`\Pr_w`$ is well defined here by the edge identity below. All costs and equalities are exact. Random choices below only establish existence.

**Review independence.** The freeze preceded the parent reading and the single pin. I disclosed twenty earlier checks in this run, including signed ranks, simultaneous restrictions, pattern counts, edge projection, centered prices and the original-vertex case. I knew earlier common-maximizer arguments and the six-label trade. The frozen competing explanation was that restricting the table hides extra dimensions, or leads to paying one lost dimension repeatedly. I tested that by splitting just one side of an exact factorization, keeping the opposite coordinate duplicated. I also tested varying support heights, equal prices from disjoint laws, ties, redundant unbounded fibers, small primes and rounding of the contact threshold. The exact controls appear below.

## Charging a reused coordinate

Take $s$ pairs of spaces $`U_i,V_i`$ in width $M$. Assume disjoint coordinate supports within each pair. Every pairing of $`U_i`$ with $`V_j`$ for $`i\ne j`$ has rank at least $`t=s^2-s-D\ge0`$, with $`D\ge0`$. Write $`Y=\sum_i V_i`$ and assume $`\dim Y\le 2s^2+k`$.

Restrict the ambient coordinate functionals to $Y$ and merge equal restrictions, leaving at most $M$ distinct functionals. From the support of $`U_i`$ take the span $`A_i`$ of the available restrictions. It annihilates $`V_i`$. Its restriction to every other $`V_j`$ has rank at least $t$ since it includes every pairing against $`U_i`$. Hence one can choose $t$ independent members $`J_i`$ from that list on $Y$. The chosen list need not retain rank on every other space.

For distinct indices, $`V_i\cap V_j`$ lies in the kernel of $`A_i`$ on $`V_j`$ and of $`A_j`$ on $`V_i`$. Each space has at least $t$ dimensions outside the intersection, so their sum has dimension at least $`2t`$. Members common to both chosen lists annihilate that sum and are independent. Thus $`\lvert J_i\cap J_j\rvert\le\dim Y-2t`$.

For two independent uniform indices the expected intersection is the sum of squared inclusion probabilities. The probabilities sum to $t$. Cauchy–Schwarz and the diagonal contribution give

```math
 t^2\le M\,\mathbb E\lvert J_i\cap J_j\rvert
 \le M(\dim Y-2t+t/s)\le M(k+2D+3s). \qquad (1)
```

This includes zero width. The same proof works after exchanging the spaces. No local dimensions have been summed as if the spaces were disjoint.

## Actual nonnegative rows and columns

Index modulo $s$. Give labels $`L_i,R_{i+c}`$ the opposite signs of bit $`z_i`$ at shift $c$. Give $`B_l^+,B_l^-`$ the opposite signs of an independent bit $`y_l`$. Spare labels copy $`B_0^+`$. Let $`T_c`$ be the tight triples. For any array, a triple reading is the sum on its three edges.

Choose a positive law on $`T_c`$ avoiding ties among vertices with different lists of tight readings. Each excluded equality is proper on the simplex or has empty zero set. All tight readings are constant on the full winning face $`F_c`$. Finitely many strict gaps keep that whole face winning under sufficiently small moves within the simplex. This uses only the vertices of the given $R$.

For each $i,l$ move the law by the same sufficiently small positive fraction $`\epsilon`$ toward the triple $`(L_i,R_{i+c},B_l^\pm)`$ with either sign. Let $`U_c`$ be spanned by differences of the actual row factors divided by $`\epsilon`$. For an edge unit vector $e$ the corresponding price change is

```math
 p_{cil}=\sum_{A\in\{L_i,R_{i+c}\}}(e_{A B_l^+}-e_{A B_l^-}).
```

All changes use at most $`2s^2`$ fixed edge directions. For a real $`s\times s`$ matrix $X$, define $`E_d(X)`$ by assigning $`\eta X_{jl}`$ from $`L_j`$ to each sign $`\eta`$ copy of $`B_l`$, and $`-\eta X_{jl}`$ from $`R_{j+d}`$ to that copy. Use zero elsewhere. Every tight triple at shift $d$ contains an opposite pair and reads zero. All the arrays over every shift use at most $`2s^2`$ fixed directions. Directly,

```math
 p_{cil}\cdot E_d(X)=2(X_{il}-X_{i+c-d,l}). \qquad (2)
```

Between distinct shifts the map on the right has kernel the matrices constant down each column. A nonzero translation modulo a prime visits all indices. Rank is $`s^2-s`$, or at least $`s^2-s-D`$ on a subspace of codimension at most $D$.

In both uses below, the actual columns at the same shift give zero against every actual row there. Nonnegativity forces each coordinate product to vanish on the entire rectangle. This proves disjoint supports before any signed combinations, even for nonlinear choices of factors.

## Full table, two separate verdicts

Replace binary colors by signs. For three signs the indicator is $`(1+x_1x_2+x_1x_3+x_2x_3)/4`$. Its mean is determined by $w$, even when the law is ambiguous.

Fix a vertex $`q_d\in F_d`$ and use the actual column vector $g$ at that vertex. For each $j,l$ hold all bits other than $`z_j,y_l`$ fixed arbitrarily. Form a column change using just four words,

```math
 \frac12 \sum_{\alpha,\beta=\pm1}
     \alpha\beta\,g(x(z_j=\alpha,y_l=\beta),q_d).
```

Take their span $`V_d`$. Against any row the support deficit is constant on the four words and cancels. Of the edge terms, only a product involving both free bits survives. The result is $`w\cdot E_d(X)/2`$ for the matrix unit at $`(j,l)`$. The mixed difference therefore gives (2) divided by two against the row changes. Pairing the two generating lists factors through the pairing of their actual spans. Any dependencies among generators are already reflected in the displayed rank. All the actual entries at the matched shift vanish by tightness and optimality. We may take $`D=0`$.

Let $`r_0`$ be ordinary table rank. Evaluating the full row-factor span on all columns gives exactly the row space of the table. Evaluating the full column-factor span on all rows gives its column space. Both have dimension $`r_0`$, since there are finitely many columns and a finite basis of rows suffices to detect every column relation. Thus the evaluation kernels have dimensions $u$ and $v$. For a subspace, its evaluation kernel is its intersection with the corresponding global kernel.

* The row changes evaluated on **all** columns depend on $`p_{cil}`$ through the sign products and the vertex term, plus the height difference divided by $`\epsilon`$, a scalar common across columns. The change of total probability is zero. This bounds $`\dim\sum_c U_c`$ by $`2s^2+1+u`$. Applying (1) on this side gives $`(s^2-s)^2\le b(u+3s+1)`$.
* The column changes evaluated on **all** rows are linear readings of the fixed array space by the four-word calculation. This bounds $`\dim\sum_d V_d`$ by $`2s^2+v`$. Applying (1) on this side gives $`(s^2-s)^2\le b(v+3s)`$.

The scalar allowance on the row side requires no linearity of the support function over different shifts. This proves the two charges without asserting that either offset is optimal.

## Contact bound and the dimension of one face

For the lift statement write $`m=2s`$ and set

```math
 r=\min\{h\ge3:4\binom h3\gt H\},\quad
 L=\lceil 2r\log(4N^3)\rceil,\quad D=2mL+1,\quad
 \rho=1-\frac1{2r}.
```

The minimum is over integers. We will have $`L\le s/16`$ and $`r\le L`$. Work separately for each shift. The needed component of [the face argument](https://github.com/amcnamara/research-complexity/blob/04006cf0ccfc4be27d4274dbfc609f1b84f8d6ac/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover/incidence.md#why-the-dimension-bound-survives-on-every-branch) is that the direction space of $`F_c`$ has codimension at most $D$ inside all arrays vanishing on $`T_c`$. I checked the change of contact range directly, using an expectation bound that retains incomplete spans.

**One scalar.** With both signs present for each bit, an array $A$ vanishing on all tight triples has a common entry $g$ on opposite pairs. Sum the two tight equations for the first pair with either endpoint of a disjoint pair, then exchange pairs. The four cross terms agree. Overlapping pairs can be compared through a third block. Two distinct copies of one sign have entry $`-2g`$ by using an opposite. Across different bits $`A_{ij}+g/2`$ changes sign upon replacing one endpoint with its opposite and is constant across identical copies. Conversely these formulas suffice. There are exactly $`1+\binom m2`$ parameters, one scalar and the entries between positive representatives. These statements also apply to later identifications with both signs present.

**Equations on the representatives.** Project the directions of $`F_c`$ to one positive representative per bit. Suppose the projected codimension exceeds $`2mL`$. Keep annihilator equations whose coefficients sum to zero, losing at most one dimension. Echelon reduction in lexicographic order of pairs $`(i,j)`$, $`i\gt j`$, gives at least $`2mL`$ distinct last pivots. At least $L$ first indices have at least $L$ pivots each, since fewer would give at most $`(L-1)m+m(L-1)`$. Fix these indices and $L$ pivots per selected index before drawing any signs.

Assign these $m$ representatives independent uniform signed basis vectors $`Z_i\in\{\pm e_a:1\le a\le r\}`$. If both signs occur for each new bit, any projected array that also annihilates the new tight triples has, for $`i\ne j`$,

```math
 A_{ij}+g'/2=Z_i^\top B Z_j,\qquad B_{aa}=-3g'/2 .
```

Here $`g'`$ is the new opposite value and $B$ is symmetric. In particular, $`B=0`$ forces the entire projected array to vanish. The shift by $`g'/2`$ drops out of the retained equations. Enlarge the candidate space to all $`r\times r`$ matrices, so it is defined even before checking the signs. At selected row $i$ the equations become

```math
 Z_i^\top B Y_j+A_j(B)=0,\qquad
 Y_j=Z_j+\sum_{\ell\lt j}c_{j\ell} Z_\ell .
```

For fixed $i$ the linear maps $`A_j`$ use only labels preceding $i$. The coefficients of $`Y_j`$ were fixed by the pivots.

**Two expectations.** Let $`d_i`$ be the final codimension of the span of those $L$ vectors $`Y_j`$. Reveal labels in order for that row. At current codimension $d$, at least $d$ basis vectors lie outside the current span. For each of them at least one sign stays outside after the already known translation, by subtracting the two choices. Thus each pivot multiplies the conditional expected remaining codimension by at most $`\rho`$ relative to the current one. In particular $`\mathbb E d_i\le r\rho^L`$.

Now process the selected rows in increasing order. Just before revealing $`Z_i`$ let $f$ be the dimension of the matrix space surviving the preceding rows. On this space take all $`2r`$ possible linear maps to the current list of equation values. Opposite maps differ by twice the corresponding row of $B$ evaluated on the $`Y_j`$. A matrix in their common kernel has all its rows in a $`d_i`$ dimensional annihilator. Thus common nullity is at most $`r d_i`$. The stacked map has rank at least $`f-rd_i`$, bounded above by the sum of the separate ranks. Averaging gives

```math
 \mathbb E[f_{\rm next}\mid\text{earlier labels}]
       \le \rho f+d_i/2 .
```

There is no conditioning on future span successes. Taking expectations and iterating from dimension $`r^2`$ bounds the expected final dimension by $`(r^2+Lr/2)\rho^L`$. The chance any sign is absent is at most $`2r\rho^m`$. The choice of $L$ gives $`\rho^L\le\exp(-L/(2r))\le 1/(4N^3)`$. Since $`r\le L\le m\le N`$, the probability of a nonzero surviving dimension or a missing sign is at most

```math
 (r^2+Lr/2+2r)\rho^L
 \le (r^2+Lr/2+2r)/(4N^3)\lt1 .
```

This proves existence for a single space even when the pivot rows have strongly dependent spans.

**Common maximizer.** Fix a successful assignment and extend it to all old opposite labels and copies consistently. Old tight triples stay tight. Inside $`F_c`$ expose with a generic positive law on the new tight triples of the representatives. Mixing a sufficiently small amount of this law into the original law realizes exactly this subface in $R$. Its directions annihilate the new tight readings on representatives by genericity. The surviving space there is zero, so **all** triples on representatives have constant readings on the subface. For each pattern choose one physical representative and move toward it by a sufficiently small positive amount. All external gaps persist, so one fixed point wins for all these laws. Only the chosen display can be nontight. Both signs occur, giving $`4\binom r3\gt H`$ distinct contacts, a contradiction.

The projected codimension is therefore at most $`2mL`$. Restoring at most one further dimension for the old opposite value proves the claimed $D$. No common optimizer among different shifts or uniform lower bound on display mass is needed.

## Lift verdict and constants

Use a real polyhedral lift with $a$ inequalities. Fix one preimage of every vertex. Take column factors equal to inequality slacks there. For each of the selected laws choose any optimal inequality multipliers for maximizing the price on the projected body. The lift is nonempty, the maximum is attained over a winning preimage and all recession directions project to zero by boundedness of $R$. Linear duality gives exactly $`h(w)-w^\top z`$ on these columns, since the equations have zero residual. In the affine hull every lineality direction has zero directional slack and projects to zero. The induced projection on the quotient direction space is onto the directions of $R$ and has kernel dimension $j$.

For each $d$ take the preimage of the directions of $`F_d`$ under $`X\mapsto E_d(X)`$. Its codimension in the matrix space is at most $D$ by the previous section. On a basis, write each image as a combination of vertex differences in that face. Use the same coefficients on the fixed preimages, and let $`V_d`$ be the span of their slack differences. At matching shifts every underlying column is winning. Against the row differences the slack pairing is the negative of (2), as the height cancels. Thus crossed rank is at least $`t=s^2-s-D`$.

The span of all these preimage differences in the quotient projects into the fixed array space of dimension at most $`2s^2`$. Restricting the projection to this span loses at most $j$ dimensions in total. Taking directional slacks cannot increase dimension, giving $`\dim\sum_d V_d\le 2s^2+j`$. This is where the quotient and the use of one lift across the shifts matter. Equation (1) now gives $`t^2\le a(j+2D+3s)`$ whenever $`t\ge0`$.

For large $N$ choose a prime in the stated interval by Bertrand's postulate at $`\lfloor N/8\rfloor`$. Set $`y=\log N`$ and $`B=(1+H)^{1/3}`$. By minimality, $`(r-3)^3\le 3H/2`$. At the stated cap,

```math
 \begin{aligned}
 r&\le 3+(3H/2)^{1/3}\le 3+N/(32768y),\qquad r\le 5B,\\[0pt]
 L&\le 8ry+1\le 24y+1+N/4096\le N/128\le s/16,\qquad L\le41By.
 \end{aligned}
```

Here $`24y+1\le N/256`$ eventually. Since $`D=4sL+1`$ and $`s\ge5`$, we get $`t\ge s^2/2`$ and $`2D+3s\le84 NBy`$. Therefore

```math
 \frac{N^4}{4\cdot 8^4}\le t^2\le a(j+2D+3s)
     \le 84a(j+NBy).
```

All constants are independent of the polytope, number of ties, dimension of the affine hull and choice of preimages.

## Adverse cases and replay

[Exact controls](controls.py) use integer weights with the whole row scaled by total mass. They include all pure triples, a mixture across a change of winner, a same-winner mixture, and one of two disjoint four-triple laws on six labels with equal price. The latter laws take one label from each of three pairs and fix opposite parities. Every cross pair occurs equally often. The code checks equal readings on every coloring and assigns a single representative to the price.

For a point at zero use triple masses against monochromaticity indicators. For the segment from zero to $`e_{01}-e_{23}`$, append the two endpoint deficits to the row and an endpoint indicator pair to the column. At equal mass on triples $`\{0,1,4\}`$ and $`\{2,3,4\}`$, the support height is zero although the average of the heights is positive. Split one triple coordinate according to whether the price is the special same-winner mixture. Separately split the zero-endpoint indicator according to whether the coloring is all positive. Duplicate the opposite entry for each split. Every factorization agrees exactly with the table.

| Labels | Body | Table rank | Unsplit excesses | Row split | Column split | Both |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | Point | 28 | $(28,0)$ | — | — | — |
| 8 | Segment | 29 | $(28,1)$ | $(29,1)$ | $(28,2)$ | $(29,2)$ |
| 9 | Point | 36 | $(48,0)$ | — | — | — |
| 9 | Segment | 37 | $(48,1)$ | $(49,1)$ | $(48,2)$ | $(49,2)$ |

These finite rank witnesses persist on extending to all prices by fixing any representative for each remaining price. Indeed the price and one height suffice for the segment table, so its rank cannot exceed $`\binom N2+1`$. In the row factor, the difference of deficits is determined linearly by the triple masses. Thus the unsplit row span has dimension at most $`\binom N3+1`$. The point omits both deficits and the height. Each split adds at most one dimension on the split side. The columns were already exhaustive. This tests the danger of substituting one excess for the other.

Additional controls include the following.

* For the segment use $`[0,1]\times[0,\infty)\times\mathbb R^2`$ with three inequalities. Lineality has dimension two and $`j=1`$. The test checks 120 slack identities, 16 distinct displays with the whole segment winning and differing positive masses, and biased tight laws where an initial tie is unstable. These examples test the mechanism without assuming the small-contact hypothesis.
* Four-word differences give 41,028 entries for $`s=2,3,4,5`$ at zero and $`4s-1`$ spare labels. The ranks are $`s(s-\gcd(s,c-d))`$. At $`s=4`$ the shift by two gives rank eight, below twelve. This checks the need for the cycle argument.
* For $`N=2^k`$, $`20\le k\le30`$, rational integral bounds on $`\log 2`$ round the cap and length upward. Even the lower endpoint $`N/8`$ suffices for the two tested dimension estimates.

**Formal coverage.** Lean 4.19.0 with trust zero and warnings as errors checked the following components.

* [Rank](Rank.lean) checks loss on restriction with arbitrary evaluation target, the translation kernel for every prime, exact rank and the codimension loss.
* [Coordinates](Coordinates.lean) checks extraction from available restrictions, dimension outside the intersection and the bound for shared functionals.
* [Signed](Signed.lean) checks the common-kernel bound from opposite maps, the sum of ranks, conditional mean arithmetic, iteration of the recurrence, exponential decay and room for the missing signs.
* [Products](Products.lean) checks disjointness on zero rectangles, mixed edge differences, the separate offsets given the incidence estimate and the conversion to the uniform constant.

The 20 local axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. I also replayed the five reports of [Overlap.lean](https://github.com/amcnamara/research-complexity/blob/04006cf0ccfc4be27d4274dbfc609f1b84f8d6ac/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover/Overlap.lean) for the matched dimension argument, second moment, incidence estimate and prime choice, with the same axiom bound. The [pinned finite tests](https://github.com/amcnamara/research-complexity/blob/04006cf0ccfc4be27d4274dbfc609f1b84f8d6ac/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover/overlap.py) checked cycle counts through eight positions, 11,920 tight and crossed pairings and 2,661 reuse cases. The geometric construction, identification of maps and probabilities, duality, passage from the contact cap to the length hypotheses and assembly remain hand arguments. Finite controls are regression tests.

Run from the repository root with the checkout's Lean dependencies available.

```sh
set -eo pipefail
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-excess
p=04006cf0ccfc4be27d4274dbfc609f1b84f8d6ac:programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover/
python3 -B "$d/controls.py"
git show "${p}overlap.py" | python3 -B -
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Rank Coordinates Signed Products; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
  for f in Overlap; do
    git show "${p}$f.lean" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  done
)
node graph/github_math.cjs "$d/review.md"
```

## Comparison and remaining scope

The signed identification comes from [DENSE, simultaneous choice](https://github.com/amcnamara/research-complexity/blob/04006cf0ccfc4be27d4274dbfc609f1b84f8d6ac/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/spaces.md#a-simultaneous-choice) and the [opposite-copy equations](https://github.com/amcnamara/research-complexity/blob/04006cf0ccfc4be27d4274dbfc609f1b84f8d6ac/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/walls.md#2-opposite-copies-and-a-necessary-matrix-equality). [SWITCH, section 3](https://github.com/amcnamara/research-complexity/blob/04006cf0ccfc4be27d4274dbfc609f1b84f8d6ac/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch/intersections.md#3-intersecting-the-actual-row-sets) counts reused indices. The reviewed lift implication uses the contact bound alone in the face step. The joint calculation charges both actual factor spans separately. These comparisons give context and carry no separate verdict on the other claims.

[Gillis and Glineur, Definition 1, preprint v1](https://arxiv.org/pdf/1009.0880v1#page=3) defines restricted nonnegative rank with the left factor having the rank of the finite matrix. In this orientation that is $`u=0`$. Transposition gives the corresponding $`v=0`$ case. This comparison concerns the definition. Here both excesses can be positive and prices range over the full simplex image.

Shared program and semantic searches covered rank, factor dimensions, overlap and extension complexity. The history search carried a stale-index warning. The academic snapshot included arXiv metadata through 2026-12-29, S2AG CS v2 of 2026-11-10 with citing years from 2020, and Crossref to arXiv of 2026-07. Both the preprint identifier and the [journal DOI](https://doi.org/10.1016/j.laa.2012.06.038) returned one mined citing link and one reference link each, with no S2AG corpus ID resolved. Journal comparison, wider coverage and priority remain open.

No extra premise is needed for the three verdicts. A lift can still have a large projection kernel, and the joint inequalities allow both excesses to be large. They supply no separate upper bound on any of those dimensions. Reassess if the price domain, shared witness or resource changes.

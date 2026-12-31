# One tight inequality per input and a trace on the same physical space

**EXTRACT · [Slack obligation](../../../../../../OBLIGATIONS.md) · Author proof.** The [cubic decision](../../../../SPRINT.md) is open. On every panel, a pair of lifts of total cost $`O(D^{3/2})`$ has the following obstruction for a $`1-o(1)`$ fraction of the indicated columns. Take one actual input per tested positive inequality. At that input the inequality starts tight. Even to keep just the designated inequality valid at each input, **no affine response on this finite list** can implement the translation. The response can see both original lift points.

Allow completely separate feasible responses at those same inputs. Their slacks then force an exact trace identity on the space of physical slack changes at fixed output. The aggregate trace exceeds one on that **one space**. A lower proof would need to bound this aggregate using the full physical budget. Section 5 shows why even the corresponding projection of the actual space can already carry the whole trace on $`O(D)`$ coordinates in a supplied expensive pair.

## 1. Data and order of choices

Use the [density argument](density.md) at `6891fcc44604931ef43fd57941594af83d857e72`. Write $C$ for the hull of the binary singles and distinct pair products, $`D=n(n+1)/2`$, and $`R=C+Q`$ for any nonempty real polytope $Q$. Let $`E,Y`$ be lifts of $`Q,R`$ with affine outputs $`q,r`$ and respectively $`a,b`$ physical inequalities. Denote their nonnegative slack vectors by $`d,s`$. Allow free equations, arbitrary coefficients, unbounded fibers and independent systems. Form the input domain

```math
 F=\{(v,y)\in E\times Y:q(v)=r(y)\},\qquad x(v,y)=q(v).
```

Its image is $Q$ since $`0\in C`$. Both presentations are fixed before the prices.

Take any panel of $`m=4k`$ data labels and one selector $z$, where $`k=\lceil24\log_2D\rceil`$. Each nonempty data subset $A$ has price $`w_A`$ reading $`-(z-\sum_{j\in A}x_j)^2`$ on words. The $`N=2^m-1`$ prices satisfy $`h_R=h_Q`$ since the origin wins on $C$. Let $`c_B`$ be the selector-one point with data support $B$ and remaining bits zero, and $`c_\star=0`$. Use the columns $`|B|=\ell=\lfloor8k/15\rfloor`$ and the origin. Assign zero split vectors to the other labels of the sprint. Write $`H_B(A)=-w_A\cdot c_B`$.

Choose any optimal nonnegative support multipliers $`u_i(A)`$ for the physical inequalities of $Y$. We take $`u(A)`$ to be the corresponding column vector. They give

```math
 \sum_i u_i(A)s_i(y)=h_R(w_A)-w_A\cdot r(y)                             \qquad (1)
```

on the affine hull of $Y$ by support duality. Choose any contact $`q_A`$ maximizing $`w_A`$ on $Q$, and preimages $`z_A=(v_A,y_A)\in F`$ over it. Thus $`u_i(A)s_i(y_A)=0`$ for each $i$. Choose a law $`\pi`$ with $`\max_A\pi_A\le D/N`$, including the uniform law on any proposed low set of at least $`N/D`$ rows.

Let $`v(A)`$ denote the concatenated vector $`(d(v_A),s(y_A))`$ and $M$ a finite bound on its coordinate sum over the panel. The array $G$ of the density argument uses these nonnegative functions.

```math
             u_i,\qquad u_i v_j,\qquad
             u_i\left(M-\sum_j v_j\right).                             \qquad (2)
```

Take the union for any fixed list of systems, contacts and multipliers on this panel. It suffices that the total number of tests is $`O(D^3)`$. For one pair this uses at most $`b(a+b+2)`$ products including the single factors. Include also the $a$ negative support multipliers as unmultiplied tests when using the separate blocks of the joint matrix. This ensures dual feasibility on both blocks, including with extra prices by zero extension. The resulting count is at most $`(a+b)(a+b+2)`$. Under the subcubic hypothesis this is $`o(D^3)`$. The [padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9` costs at most $`a+2b`$, so $`(a+2b)(a+2b+2)`$ still fits. Each replacement is paid for at its actual size. These are counts of tests, with no replication of physical inequalities in the lower bound.

We may use any smaller list of nonnegative functions whose nonnegative span contains (2). The split depends on the list. All response choices below may be made **after** the split, separately for each column, including a new selection among the tested systems. Every fresh list has the conclusion afresh.

## 2. A simultaneous bound for individual columns

Set $`\epsilon=D^{-1/8}`$. On rows of size between $`\ell`$ and $`m-3\ell`$ let $`\nu_{j,A}`$ be uniform on the $`\ell`$-sets meeting $A$ in $j$ positions, for $`j=0,1`$. Use zero measures elsewhere. By [density, (1)–(3)](density.md), for sufficiently large $n$ there exist $`\rho\le\pi`$ of mass at least $`1-\epsilon`$ on the allowed sizes and disjoint conditional probabilities $`p_A\le(1+\epsilon)\nu_{0,A}`$ on its support. With zero terms where $`\rho_A=0`$, define

```math
 f_B(A)=\rho_A(19\nu_{1,A}(B)-10p_A(B))/9,\quad
 f_\star=\pi-\rho,\quad
 m_B=\sum_A\rho_A p_A(B),\quad d_B^0=\sum_A\pi_A\nu_{0,A}(B).
```

Use $`m_\star=0`$. We have $`G^\top f_B\ge0`$ and $`f_B^\top H_B=-10m_B/9`$ on every column. The positive part of the missing disjoint mass satisfies

```math
 \sum_{|B|=\ell}(d_B^0-m_B)_+
 \le \sum_{|B|=\ell}\big((1+\epsilon)d_B^0-m_B\big)\le2\epsilon .         \qquad (3)
```

Thus outside a set of $`d^0`$-mass at most $`2\sqrt{\epsilon}`$, each $`m_B\ge(1-\sqrt\epsilon)d_B^0`$. In particular $`\sum_B m_B\ge1-\epsilon`$. For uniform $`\pi`$ each $`d_B^0`$ is the allowed row mass divided by $`\binom m\ell`$, by permutation invariance. That row mass is at least $`1-\epsilon`$. So a $`1-o(1)`$ fraction of the physical columns of size $`\ell`$ have $`m_B\ge(1-o(1))/\binom m\ell`$.

For any $`Z_B`$ in the nonnegative span of $G$, even chosen separately after seeing $B$ and the split,

```math
 (1+\epsilon)\sum_A\pi_A\nu_{0,A}(B)(1-Z_B(A))_+
 +\frac{19}{10}\sum_A\pi_A\nu_{1,A}(B)Z_B(A)\ \ge\ m_B .               \qquad (4)
```

Indeed $`f_B^\top Z_B\ge0`$ pays for the $`Z_B`$ part of $`\sum_A\rho_Ap_A(B)`$ by the hit term. The density cap bounds the remaining shortfall. For uniform $`\pi`$, the hit marginal equals $`d_B^0`$ by the same symmetry. Dividing by that common marginal gives a lower bound $`1-\sqrt\epsilon`$ on the weighted sum of the two conditional errors for all the good columns at once. The two conditional laws first sample an allowed row and then a column on its specified layer, conditioning finally on that column. There is no bound on the height of a hit error.

A globally feasible affine response from $F$ to $Y$ would have every resulting slack in the cone of the input slacks and the constant one, by affine Farkas on $F$. Multiplying by $`u_i`$ and summing would give $`Z_B=H_B`$, impossible in (4) when $`m_B\gt0`$. We next remove even the requirement that the response inequalities hold on the whole domain.

## 3. At most one point per inequality

Fix a column $B$. Write $`t_i=\sum_A f_B(A)u_i(A)`$ and $`V_i=\sum_A f_B(A)u_i(A)v(A)`$. The products in (2) give

```math
 t_i\ge0,\qquad V_i\ge0,\qquad \sum_j(V_i)_j\le M t_i .
```

Consequently $`V_i=0`$ at $`t_i=0`$. If $`t_i\gt0`$, $`V_i/t_i`$ is an affine combination of input slack vectors and is nonnegative. It is the slack of a point in $F$. Its positive-side coordinate $i$ vanishes by the contact equality.

Here are details ensuring that the selected points respect **all** affine dependencies, even with free variables. Let $S$ denote the combined slack map on $F$. Choose an affine right inverse of $S$ from $`S(\mathrm{aff}\,F)`$ to $`\mathrm{aff}\,F`$ by extending an affine basis. Any nonnegative slack vector there has a feasible image under this inverse. The output $x$ is constant on each fiber of $S$ on $`\mathrm{aff}\,F`$. A direction in the kernel of its linear part would otherwise give a whole line of outputs by adding the direction at a feasible point, contradicting boundedness. Use this inverse on $`v(A)`$ to obtain canonical input points $`\bar z_A`$ still over $`q_A`$, and on $`V_i/t_i`$ to obtain $`z_i=(v_i,y_i)`$ when $`t_i\gt0`$. With hats denoting homogeneous vectors $`(1,z)`$, we have

```math
 t_i\widehat z_i=\sum_A f_B(A)u_i(A)\widehat{\bar z}_A,
 \qquad s_i(y_i)=0\ \text{ if }t_i\gt0.                              \qquad (5)
```

The first identity uses the zero vector on the left at mass zero, with no point required. It holds there by the complementary test in (2) and linearity of the homogenized inverse.

**Diagonal identity.** Give an affine response $L$ on just the list of positive-mass points. This means that the responses preserve their affine dependencies. Impose the free equations of $Y$ and $`r(L(z_i))=x(z_i)+c_B`$ there. Use support certificates in (1) that hold on the equation space, as supplied by optimal LP multipliers including the free equation multipliers. Equivalently one may include all equations of $`\mathrm{aff}\,Y`$ for free. Then

```math
                 \sum_{i:t_i\gt0}t_i s_i(L(z_i))=-\frac{10}9m_B .      \qquad (6)
```

Indeed extend the response to $`\mathrm{aff}\,F`$ preserving equations and translated output. To extend from the affine span of the list, complete a basis by points of $F$ and take arbitrary feasible responses there, which exist by containment. This also covers an empty list. No slack sign is required in the extension. Applying each affine slack in (5) and summing gives

```math
 \sum_A f_B(A)\sum_i u_i(A)s_i(L(\bar z_A))
    =\sum_A f_B(A)(h_R(w_A)-w_A\cdot(q_A+c_B))=f_B^\top H_B .
```

This proves (6). With $`m_B\gt0`$ even imposing only $`s_i(L(z_i))\ge0`$ at each designated point is impossible. All these points themselves have feasible translated preimages. They can coincide. The list consists of **points of the primal lifts**. The input law on prices is still diffuse.

## 4. Arbitrary responses on one common physical space

Write $K$ for the subspace of $`\mathbb R^b`$ of changes in the physical slack vector $s$ along directions of $`\mathrm{aff}\,Y`$ with zero linear output. It is fixed before any panel. Equation (1) makes every $`u(A)^\top`$ annihilate $K$.

For each column and each index of positive mass take an arbitrary actual feasible point $`y_i'`$ over $`x(z_i)+c_B`$. Form the following $`b\times b`$ matrices with zero columns at zero mass.

```math
      (P_B)_{\cdot i}=t_i s(y_i'),\qquad
      (P_B^0)_{\cdot i}=t_i s(y_i).
```

The matrix $`P_B`$ is nonnegative. The matrix $`P_B^0`$ has zero diagonal by (5), and kills $K$ since it equals $`\sum_A f_B(A)s(y_A)u(A)^\top`$. Also $`t^\top`$ kills $K$.

Take any signed slack displacement $`d'`$ in the positive lift along a direction of output $`c_B`$, for instance using two preimages over $q$ and $`q+c_B`$ for the same $`q\in Q`$. By (1), $`u(A)^\top d'=H_B(A)`$. Hence

```math
 C_B=P_B^0+d't^\top,\qquad C_B K=0,\qquad
 \mathrm{tr}\, C_B=-10m_B/9,\qquad (P_B-C_B)\mathbb R^b\subseteq K .
```

The last assertion compares two slack movements for the same output change, column by column. Therefore $`P_B`$ preserves $K$ and

```math
           \mathrm{tr}(P_B|_K)=\mathrm{tr}\,P_B+\frac{10}9m_B .          \qquad (7)
```

In fact $`P_B-C_B`$ has the same restriction to $K$ and vanishes on the quotient, so its ordinary trace is exactly the left side. Equivalently insert a projection onto $K$ and use cyclicity. This identity holds for **every choice of the pointwise responses**, including full changes inside each fiber. A signed displacement, or a count of how often an index is used, could not give it alone.

Let $J$ contain every index used by any $`u(A)`$ in this test. The same identity holds on the projected subspace $`K_J=\mathrm{pr}_J K`$ with the principal submatrix $`P_B[J,J]`$. Indeed $`P_B`$ has zero columns off $J$. It kills $`K\cap\ker\mathrm{pr}_J`$ and induces precisely the stated matrix on $`K_J`$. The trace on the full space is also unchanged by this deletion.

Summing over the columns gives, with $`P=\sum_B P_B`$,

```math
             1\lt\frac{10}9(1-\epsilon)
             \le\mathrm{tr}(P|_K)
             \le (\dim K)\,\lVert P|_K\rVert_2 .                     \qquad (8)
```

Here the norm is the Euclidean operator norm. The final inequality follows by using an orthonormal basis of $K$. The same bound holds on $`K_J`$ with its induced operator. There is no need for the different columns to produce independent directions. For example, to force the cubic bound it would suffice to show that a hypothetical subcubic sequence allows one panel and contact choices such that every resulting split as above admits responses with $`\lVert P|_K\rVert_2\le D^{-3/2}`$. Indeed $`\dim K\le b`$. This is a sufficient condition only. No such upper bound on the action follows from pointwise feasibility here.

## 5. An adverse test on actual lifts at all prices

Use [RED, Sections 1–4 and 6](../sf-red/localization.md) at `e56f70aaa9361bd97f44c40083a4b5fa7a625ded` as a prior author argument. Take its point start and the presentation of Sections 2–4, with the **full exponential cost**. All words, facets and prices are present. I claim that (3)–(8) hold for that presentation with a single $J$ of at most $`400D`$ positive indices on all panels, for every choice of optimal support multipliers and the following fixed contacts. In particular the actual translated preimages in (7) still have to satisfy the other-facet equations and inequalities.

Use the following facts of the cited presentation. The selector equations and the other-facet equations have separate nonnegative variables and a common output in each lift. The selector groups together have size at most $`400D`$. No other variable can have a positive optimal multiplier for a selector price, by the strictly slack winner in Section 4. Use the positive selector group for $J$. The remaining issue is that the **input** contacts in (2) could still involve exponentially many slack functions.

For every selector price choose maximizing points of the common summands in RED. Their sum gives a contact on both sides using the origin word. For each polygon fix one maximizer per local price pattern, including the zero pattern. Each of its two price entries belongs to $`\{0,2,-2\}`$, so there are at most nine possibilities. Choose the corresponding preimages in the prior systems as follows.

* Include the actual selector-group slacks on both sides as functions of the row. This costs at most $`400D`$ readings.
* In the preliminary other-facet factors in RED, Section 4, take the constant preimage of the origin word and fixed preimages for each polygon choice. All preliminary polygon slack functions are nonnegative combinations of at most nine indicators per polygon, even if the polygon presentation itself has many inequalities. There are fewer than $D$ polygons.
* The two segment families have $`O(D)`$ members in total. Include their preliminary nonnegative coefficients directly, a bounded number per segment. For the last family use the three coefficients in that section. Use RED's original feasible column coefficients on the other-facet equations, including the sums with the nonnegative incidence matrix. The alternative strictly positive coefficients were needed there to locate the multipliers. We do not need to select those coefficients as our preimages.

Thus all contact slacks in both complete lifts are in the nonnegative span of $`O(D)`$ functions, including a constant. Add the complementary function of (2) directly. Testing their products with all $`u_i`$ indexed by $J$ costs $`O(D^2)`$. The additional negative support multipliers also use only the selector group. This proves the claim by the preceding argument without reducing the domain $F$ or deleting any physical constraints. Contact choices in this adverse test are specified. They need not exhaust all possible choices on the common faces.

In particular an aggregate action of trace greater than one on the projected space is compatible with $`|J|\le400D`$. One can take the same $J$ for every panel even though the active columns and conditional input points can change. The example rules out pricing that necessary action from the dimension of the projection and the selector data alone. [SHARE, Section 1](../sf-share/adverse.md) at `eeaca51956f3f4aa3351e23c8d60778d016235a4` uses the same adverse presentation for net packing. RED, Section 6 gives a different presentation at the comparable exponential budget with zero panel loss. Neither tests the missing estimate under small **total** cost.

## 6. What survives projection to the bodies

There is a separate temptation to infer a trace sign from a positive map of the output cones. Here is the precise geometric test and its failure even with arbitrary contacts. For a polytope $X$ let $`K_X`$ be the cone of $`(1,x)`$ for $`x\in X`$. Define

```math
 \lambda_A(t,y)=h_R(w_A)t-w_A\cdot y,\qquad
 T_c(t,y)=(t,y+tc),\qquad X_B=\sum_A f_B(A)\widehat q_A\lambda_A .
```

Then $`X_B(K_R)\subseteq K_Q`$. Indeed for any $`y\in R`$ choose its lift slacks $`\sigma\ge0`$. Using (1) and (5),

```math
 X_B\widehat y=\sum_{i:t_i\gt0}\sigma_i t_i\,\widehat{x(z_i)} .
```

The same formula with $`\widehat z_i`$ gives lifted inputs. The matrix from the physical $`\sigma`$ to the homogeneous mass and input slacks has columns $`(t_i,V_i)`$, all nonnegative. There are also the exact identities

```math
 \sum_B X_B=\sum_A\pi_A\widehat q_A\lambda_A,\qquad
 \mathrm{tr}\,X_B=0,\qquad
 \mathrm{tr}(X_BT_{c_B})=-10m_B/9 .                                  \qquad (9)
```

The sum includes the origin. The trace of $`x\lambda`$ is $`\lambda(x)`$ and $`\lambda_A(T_{c_B}\widehat q_A)=H_B(A)`$. Since $`T_{c_B}K_Q\subseteq K_R`$, a sum of positive rank-one maps from $`K_R`$ to $`K_Q`$ could only give a nonnegative translated trace. Thus (9) excludes such a decomposition for every $`m_B\gt0`$. Equivalently the resulting maps are dominated in positive-map order by a prescribed sum of positive rank-one maps, but this domination does not pass the rank-one decomposition to each summand.

The map $`X_BT_{c_B}`$ preserves $`K_Q`$ and can have negative trace. Even the elementary example $`\mathrm{diag}(1,-1,-1)`$ on $`t\ge\max(|x|,|y|)`$ preserves the cone with trace $`-1`$. By contrast, (6) tested genuine slacks of affine responses on actual inputs.

For the output assertion alone omit the $Y$ preimages from $F$, keeping the full $E$ input. It suffices that the slack vector $`(\lambda_A(\widehat y))_A`$ for every $`y\in R`$ belongs to the cone of $r$ nonnegative readings $`u_i`$ on the rows. Indeed (5) for the $E$ inputs only and the positive-map display then use the nonnegative coefficients of that vector. The test count is $`r(a+2)`$, with no requirement on an actual positive lift.

Apply the [signed price comparison, (12)–(15)](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md) at `4508d253cdbcad025c179c64da823afbc0fe6a4b`. That prior argument supplies one $Q$ of cost $`O(D)`$ and such readings of width $`O(D)`$ for all panels together. The literal sum $`1-z+\sum_{j\in A}x_j`$ with no pins gives the price up to a constant as checked also by [TRANSPORT, Section 4](../sf-transport/refinement.md) at `c473c4dac3500d3fd5d0a7b1c1b066c455eb4465`. Consequently (9) with positivity on **every** input of $`K_R`$ holds there for every choice of maximizing $`q_A`$, panel and allowed law. The intrinsic assertion is independent of any subsequent presentations. No small full positive lift is known from this input. It refutes excluding the output maps by geometry of contacts and small negative cost alone.

## 7. Replacements, overlap and the first missing step

For a fixed menu $T$ of words [SYNTH, Section 3](../sf-synth/prices.md) at `72334fc7699e5816daaaae853f14c071a04ad56e` allows an affine response for each of those words on the negative lift at total cost at most $`2a+b+|T|+3`$. Indeed at weight one use the given negative input and the fixed label in its indicated copy. The response can ignore the other input of $F$. Hence (6) **forces** $`m_B=0`$ on those protected labels whenever that presentation is in the tested list. This is compatible with (3) for small menus. The labels with positive mass cannot be fixed across all subsequent redesigns. The [small-set comparison](../sf-synth/small-sets.md) at `fbc6f18fc2a3dd9f57fb6b88c322f3b53d7e3224` also applies to a different quantifier. A law here requires at least $`N/D`$ input rows. No transfer to a sparse price set occurs.

[TRANSPORT](../sf-transport/refinement.md) uses products for subdivisions of prices and a reverse-allocation implication. Its [continuation](../sf-transport/decision.md) at `fa12816836e5b78858fbfdd3d97063059ebd7134` treats arbitrary subdivisions and averages of replies. The density and clipping argument is given only in [the density note](density.md), which also compares [BALANCE](../sf-balance/orders.md) at `22c7ba44392c98c4e143d6642b008a3209c584f4`. Here products condition **primal input points** against physical inequality multipliers. [DUAL](../sf-dual/defect.md) at `acf620323f55b72e0a7ed621503951e82cf54574` forces nonlinear variation on the active support of a disjoint probe. The [earlier common-domain argument](../../../../../../SECOND-LOOK.md#2-ask-a-control-theorists-question-about-the-two-lifts) requires affine responses across entire domains. The finite diagonal demand in (6) and the common physical trace in (7) concern different tests. [KERNEL](../sf-kernel/deficit.md) at `fd2a8c31f284c40e7c842815fd541ad105558565` explains why changing representatives alone in a supplied system can fail.

**First missing implication.** To get the cubic lower bound here one must use cheap simultaneous validity at all prices to force an affine response on at least one positive-mass diagonal list, or to control the aggregate action on the same physical space as in (8). Pointwise feasibility, affine motion of outputs and low dimensionality of the active projection do not supply that step. The density argument separately rules out a common offset with values at most one on $`N/D`$ rows under the width premise. It does not force such an offset to exist. No unrestricted improvement or counterexample to the cubic bound follows.

## 8. External comparisons and verification

[Sadraddini and Tedrake, v1, Theorem 1](https://arxiv.org/pdf/1903.05214v1#page=4) give a sufficient affine containment criterion for affine images of polyhedra under their stated domain hypotheses. No necessity in this model is used. [Aubrun et al., v3, Corollary 1](https://arxiv.org/pdf/1911.09663v3#page=4) characterize when every positive map between proper cones is a sum of positive rank-one maps. Use the spans for lower-dimensional cones in making that comparison. Equation (9) specifies a contact sum, a translation and an individual trace, beyond existence of some positive map. Both comparisons are for context. The proofs here use the project inputs indicated above and elementary finite-dimensional arguments.

I searched the program records and semantic index for slack and disjointness arguments, positive maps and cone entanglement. I checked the offline literature graph for virtual extension complexity and citations and references under `arxiv:2411.03006`, `10.1137/25M180130X`, `10.1007/s00453-016-0132-0`, `arxiv:1204.0957`, `10.1287/moor.2014.0694`, `arxiv:1911.09663`, `10.1007/s00039-021-00565-5`, `arxiv:1903.05214` and `10.1109/CDC40024.2019.9029363`. Coverage included S2AG CS v2 dated 2026-11-10, arXiv 316 through 2026-12-29 and Crossref to arXiv dated 2026-07 with selected updates. The legacy local index indicated staleness. Journal coverage and outgoing links were incomplete. I checked primary statements for the comparisons. Priority is open.

[Contact.lean](Contact.lean) checks the complementary bound, tightness, the diagonal calculation for linear forms on homogeneous inputs, conic testing, the single-column shortfall, the total missing mass, the outer-product trace and the trace identity given a projection with the specified relations. The eight printed axiom sets contain only `propext`, `Classical.choice` and `Quot.sound`. The choice of affine sections, interpretation of the physical subspace, asymptotics and applications to prior examples are hand arguments. See [density](density.md) for the inherited clipping input and its separate formal coverage. No independent verdict on these two notes.

Replay with Lean 4.19.0 from the repository root.

```sh
p=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-extract
(
  set -eu
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Density Contact
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$p/$f.lean"
  done
)
node graph/github_math.cjs "$p/density.md" "$p/contact.md"
node --test graph/test_markdown_math.cjs
```

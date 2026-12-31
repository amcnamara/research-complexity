# One lost kernel dimension can force every panel to fail

**KERNEL · [Slack](../../../../../../OBLIGATIONS.md) · Structural lower-bound test.** The [first obstruction](deficit.md) leaves open how many independent changes to the kernel could account for the failure of all common corrections. **One suffices**, even counting the kernel after retaining only the distinct extreme rays. Both physical systems, every column preimage, the full slack matrix, all factor supports, all panel multipliers and all required facet multipliers stay fixed. Only the optimal multipliers at **one additional price in the finite list** vary, by an arbitrarily small relative amount.

The jump in loss can exceed any prescribed amount after **any** starting pair, with its cost charged in full. The comparison starting from zero loss uses an exponential starting cost. The [cubic decision](../../../../SPRINT.md) stays **open**.

## Claim

Use the sprint's $`C_n`$, with $`D=n(n+1)/2`$ singles and unordered pair products, and write $`H(y)(w)=h_{C_n}(w)-w\cdot y`$. Start with any real lifts of $`Q_0\ne\varnothing`$ and $`R_0=C_n+Q_0`$ of costs $`a_0,b_0`$. Take $`n\ge3`$ and any $`L\gt1`$. Use the same [moving cube](https://github.com/amcnamara/research-complexity/blob/992bb80a75c7a56a9dd0028b4c80212d6e4aaed1/programs/geometric-complexity/CONTROL.md#why-this-cannot-settle-the-problem) on singles as in the first obstruction, with scale chosen below.

```math
g_i=(n+1)e_i-\sum_j e_j,\qquad Z=\sum_i[0,Mg_i],\qquad Q=Q_0+Z,\qquad R=R_0+Z .
```

Fix the [split interval presentation](https://github.com/amcnamara/research-complexity/blob/594fd602220e6fbd72ac01eaf55c79ed240f4120/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/mixtures.md#1-split-copies-of-any-common-body) below on both sides. Count every physical inequality, including a redundant bound in each block. The total and the width of the disjoint factor list are

```math
r=a_0+b_0+8n+2.                                                     \qquad (1)
```

After fixing the lifts, take any finite list of required prices including all relative facet normals and all panels under test. Affine hulls are enforced separately. We can enlarge this list to a finite $W$ and take left factors $`U_\delta`$, $`0\le\delta\lt1`$, of the full translated slack matrix $`[S\mid T]`$. Use every word and any generating list for $Q$. Any choice of actual preimages of these columns in the respective blocks works, held fixed over prices and over $`\delta`$.

* Only one row on $W$ varies. Entrywise $`(1-\delta)U_0\le U_\delta\le(1+\delta)U_0`$. For every $`\delta\gt0`$ the kernel is a fixed codimension-one subspace of $`\ker U_0`$. This remains true when we retain one column per extreme ray, using the same indices at every parameter.
* Use one signed $d$ and arbitrary nonnegative representatives in the sprint's (2). For all positive parameters the feasible tuples are identical. The objective on any panel is also identical at a fixed tuple.
* For any offset $q$, let $`X_\delta(q)=\{y:H(y)+q\in U_\delta\mathbb R_+^r\}`$. Use any selector $z$ and nonempty data subsets $A$ with prices $`w_A`$ of score $`-(z-\sum_{i\in A}x_i)^2`$. Suppose the set contains the origin and each $`c_i=p(1_{\{i,z\}})`$ for the panel. For $`\delta\gt0`$ and **every two distinct rows**,

```math
q(w_A)+q(w_{A'})\ \ge\ h_{X_\delta(q)}(w_A)+h_{X_\delta(q)}(w_{A'})\ \ge\ L-1 .        \qquad (2)
```

Thus every mean on at least two equally weighted rows is at least $`(L-1)/2`$. At $`\delta=0`$, any fixed $`q_0\in Q_0`$ gives a single shift for all words. Its panel loss is bounded by

```math
\Lambda=\max_{z,A}\big(h_{Q_0}(w_A)-w_A\cdot q_0\big),
```

where the maximum can include every selector and nonempty data subset. This is independent of $L$. For a prescribed jump $`G\gt0`$ take $`L\gt1+2(\Lambda+G)`$ before fixing the lifts. Then the optimized mean increases by more than $G$ on every panel at **every** positive parameter. There is no continuity at zero. For $`Q_0=\{0\}`$ the initial mean is zero.

## One common measurement

Choose a price $v$ on pairs only, with every pair coefficient at most $-1$, in the interior relative to pair space of a full-dimensional cone where both base supports are linear. Such a cone exists by restricting the two finite lists of vertex forms to pair space and avoiding ties between distinct forms in the open negative orthant. Scale up within that cone. The correlation support is zero throughout its negative part. Fix

```math
B\gt h_{R_0}(v)+h_{R_0}(-v),\qquad M=LB .
```

For the base output $y$ of either $`P=Q_0`$ or $`P=R_0`$, let $`\theta(y)=(h_P(v)-v\cdot y)/B`$. It lies in $`[0,1]`$ since $`Q_0\subseteq R_0`$. The four slacks of split interval $i$, in order, are

```math
\theta(y)-s_i,\quad s_i,\quad 1-\theta(y)-t_i,\quad t_i .
```

Its contribution on singles is $`M(s_i+t_i)g_i`$. The two lengths sum to one for each base point, and each fraction of the interval is available by taking that fraction of both lengths. The extra bound has slack $`h_P(v)-v\cdot y`$. These are the fixed constraints counted in (1). They change no base support or fiber requirement. The projection is the corresponding sum with $Z$.

Use row vectors on the concatenated coordinates of both blocks. Write $F$ for the row with unit weight on the extra bound in each block, and $`D_i`$ for weight $B$ on the first two slacks of interval $i$ in each block. Other entries are zero. Each row reads **the same slack at** $v$ on physical points of either block, since $v$ vanishes on singles. These identities hold on the full lifts. On arbitrary signed differences of representatives they need not hold.

At an ordinary price $w$ let $`A_w`$ consist of optimal base support multipliers together with the repeated interval pair

```math
M\big([w\cdot g_i]_+,[-w\cdot g_i]_+\big)
```

on both parts of interval $i$ in both blocks, and zero on the extra bounds. This is the usual slack identity in each block. It permits affine outputs, equations and unbounded fibers. The two blocks only meet when taking the common cone.

## The exceptional equation

In the same open negative region of linearity as $v$, take pair prices $`u_1,\ldots,u_n,u_*`$. Include them and $v$ as ordinary rows. Also include the prices $`w_i=v+u_i`$ and $`w_*=v+u_*`$. Choose the rays of the $u$ and $w$ prices in these pairs distinct from one another, from the ray of $v$ and from every prescribed ray. In pair dimension at least three this only requires avoiding finitely many lines and their translates at each choice. Use ordinary rows everywhere else, consistently scaled on proportional prices, and zero multipliers at zero. The special rows are

```math
U_\delta(w_i)= A_{u_i}+\tfrac12(D_i+F),\qquad U_\delta(w_*)= A_{u_*}+\tfrac12\big((1-\delta)D_1+(1+\delta)F\big).                 \qquad (3)
```

Here and below $`U_\delta(w)`$ denotes a row. The support values add on the chosen cone. Thus (3) gives nonnegative optimal multipliers on both lifts for all parameters. The relative bound follows termwise. All prescribed rows remain ordinary. In particular the row that changes is a genuine price, distinct even up to positive rescaling from the other prices. Its slack row in the full matrix is already the sum of two ordinary slack rows.

These finite choices also permit continuous positively homogeneous multipliers on all real prices. Refine the common cones of linearity of the supports and the interval signs by coordinate hyperplanes and hyperplanes cutting out each prescribed and added line. The cones are pointed. Triangulate compatibly by coning the triangulated boundaries from an interior ray in each nonsimplicial face, in order of dimension. Assign ordinary rows to extra rays and interpolate linearly on each simplicial cone. Linearity of the supports there gives optimality, including on ties. The relative inequality extends by nonnegative interpolation. Only on the finite $W$ do we assert a change at a single row.

For any signed vector $x$ solving $`U_\delta x=H(y)`$, subtract the ordinary $`u_i`$ and $`u_*`$ equations from (3). Write $`h=H(y)(v)`$. Since $`h_{C_n}`$ is linear here, the residual equations are exactly

```math
D_i x+Fx=2h\quad(1\le i\le n),\qquad D_1 x+Fx+\delta(Fx-D_1 x)=2h .            \qquad (4)
```

For every $`\delta\gt0`$ these say precisely $`Fx=D_i x=h`$ for every $i$. This proves the assertion on all feasible tuples by setting $`x=z_B-d`$ separately for each word, including the origin. It gives identical sets $`X_\delta(U_\delta d)`$ over all positive parameters at any fixed $d$. The panel objectives are unchanged there because the panel multipliers are fixed.

For zero right hand side take $h=0$ in (4). Then

```math
\ker U_\delta=\ker U_0\cap\ker F\qquad(0\lt\delta\lt1).
```

To see strict loss of one dimension, in the positive block take $`1/B`$ on the first slack of each interval, $`-1/B`$ on its third slack, and $-1$ on the extra bound, with zeros elsewhere. Every ordinary row vanishes by the repeated coefficients. Each $`D_i`$ reads one and $F$ reads $-1$. Hence this vector belongs to $`\ker U_0`$ and escapes every other kernel.

## The rank change survives deletion of redundant generators

For a column $b$ use residuals $`\rho_i(b)=b(w_i)-b(u_i)`$ for $`1\le i\le n`$. They are nonnegative on the cone. Each column except the two extra-bound columns has a zero residual somewhere, since it meets at most one $`D_i`$. The extra-bound columns have every residual positive. Consequently a conic decomposition of any other column cannot use an extra-bound column. Conversely the extra-bound columns vanish on every ordinary row. Any other column vanishing on all ordinary rows is zero. Indeed ordinary rows include the $`u_i,u_*`$, and both signs of every interval have a positive reading somewhere since the required correlation facet normals positively span the price space and $`g_i\ne0`$.

In a decomposition with no extra-bound column the exceptional row is determined by the unchanged rows, as $`b(u_*)+(1-\delta)\rho_1(b)`$. Among the two extra-bound columns equality of a conic combination to either one is just equality of the total weight to one. This proves that **all nonnegative decompositions of individual columns persist**, including zero columns and proportionalities. The same indices can therefore represent the distinct extreme rays at every parameter. Substituting fixed decompositions of the deleted columns gives a common right factor on those indices as well. Deletions preserve rank at each parameter and the number deleted is the same. The kernel inclusion persists by restriction to the retained coordinates, so the one-dimensional difference persists too. The exchange argument below concerns membership in the cone and thus survives these deletions.

## The support loss holds for arbitrary representatives

Take arbitrary nonnegative representatives $`z_i,z_\circ`$ for $`H(c_i)+q,H(0)+q`$. Their difference $`x=z_i-z_\circ`$ has right hand side $`-w\cdot c_i`$ at every price. Equation (4) still holds with $`h=-v\cdot c_i\ge1`$ since $`c_i`$ has just the pair $`\{i,z\}`$. Write $`m_0,m_1`$ for the total masses in $`z_i`$ on the first and second slack of interval $i$, summed over both blocks. For $`\delta\gt0`$,

```math
B(m_0+m_1)=D_i z_i=D_i z_\circ-v\cdot c_i\ge1.                            \qquad (5)
```

The first two multiplier coefficients differ by $`M w\cdot g_i`$ on every ordinary row. At every special row the difference is zero, also $`M w\cdot g_i`$. Move the mass on these two slacks to the first or to the second within each block. Nonnegativity is preserved, and the two resulting readings place both

```math
c_i-Mm_1g_i,\qquad c_i+Mm_0g_i
```

in $`X_\delta(q)`$. For $`i\in A\setminus A'`$ the scores at $`c_i`$ are zero and $-1$ respectively, and $`w_A\cdot g_i\le-1`$, $`w_{A'}\cdot g_i\ge1`$. The supports thus sum to at least $`M(m_0+m_1)-1\ge L-1`$. Interchange rows if necessary. The target support is zero at both prices, so the offsets bound these supports. The required facet normals guarantee boundedness, as in the [matrix argument](https://github.com/amcnamara/research-complexity/blob/2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md). This proves (2) for every common shift, even without requiring $`q\in\mathrm{im}\,U_\delta`$.

## The initial loss can be bounded before the scale is chosen

At $`\delta=0`$ let $`P=Q_0`$ or $`P=R_0`$, and take any $`y\in P`$. Use its **base** slacks on that block's base coordinates. Put $`2(h_P(v)-v\cdot y)`$ on the extra bound. Set every other coordinate to zero, including all the split intervals. This nonnegative vector reads $`h_P(w)-w\cdot y`$ at each ordinary price. At a special price (3) adds precisely the base slack at $v$ to the ordinary reading at the corresponding $u$. Thus the base slack is reproduced on all of $W$. These are cone representatives. The actual physical preimages used for the matrix stay fixed.

Take this vector for $`q_0\in Q_0`$ as $d$ and the vectors for $`q_0+p(x)\in R_0`$ as the representatives of the words. The differences read $`H(p(x))`$. Hence $`U_0d`$ is a common offset bounded by $`\Lambda`$ on every panel. When $`Q_0=\{0\}`$, the offset vanishes identically. Taking the vertex simplex of $`C_n`$ as the base lift in that case makes the exponential starting cost explicit.

## What the test rules out

An argument charging one new independent kernel restriction to each failed panel, or even to each failed pair on one panel, cannot use just the change from simultaneous success to simultaneous failure. The one relation in (4) accounts for all of them at once. This holds at fixed factor supports, including after pruning. It also shows why an approximate equality of the two multiplier lists provides no continuity guarantee for the exact deficit.

The positive-parameter lower bound applies after any replacement of the initial lifts, with their actual cost in (1). For the prior padding $`(Q_0+R_0,2R_0)`$ the count is at most $`a_0+2b_0+8n+2`$. In particular the large-loss side would be available starting from a hypothetical subcubic pair, still within that order. **No subcubic pair is exhibited**, and zero loss at the unperturbed parameter was proved only for the point start. A cubic charge on the large-loss side would have to account for the starting cost. The step still needed is to force such a charge using restrictions on the original factors that are independent of these multiplier choices, or to force success after an affordable choice of cone.

[SYNTH's small-set test](https://github.com/amcnamara/research-complexity/blob/fbc6f18fc2a3dd9f57fb6b88c322f3b53d7e3224/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-synth/small-sets.md) reports that on these bodies a paid redesign allows zero loss on any set of at most $`\lfloor D^{1/8}\rfloor`$ selector prices, with a shift that can depend on the set. [BALANCE](https://github.com/amcnamara/research-complexity/blob/ccf5e18e596eac2fefbde2fa64b8cb19e725af40/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-balance/result.md) tests the support comparison on the moving cube. Both are interim author arguments. Neither is needed here. This proof makes no claim that sparse obstructions persist across lifts.

## Verification and attribution

[Sensitivity.lean](Sensitivity.lean) checks the relative bound for the mixture, the equivalence in (4) for arbitrary index sets and the one-dimensional drop given the unchanged mean, additional equation and escaping vector. Its three `#print axioms` reports give only `propext`, `Classical.choice` and `Quot.sound`. The scalar support implication and averaging are checked in [Deficit.lean](Deficit.lean). The geometric setting, simultaneous factor identities, interpolation, application to the kernel, pruning and scope of the comparison are hand proofs. There is no independent verdict here.

The [first test and source search](deficit.md#sources-and-verification) concern full translated slack cones and coupled intervals. [SYNTH's multiplier test](https://github.com/amcnamara/research-complexity/blob/72334fc7699e5816daaaae853f14c071a04ad56e/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-synth/prices.md) addresses a designated ray. Here the quantity changing is the simultaneous minimum over **all** representatives and the actual support bound. The split intervals are prior work. The additional comparison is the effect of one biased average of equivalent physical readings. The program search also covered linear dependence, generator support and perturbations. Priority remains unresolved.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-kernel
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Sensitivity.lean"
)
node graph/github_math.cjs "$d/sensitivity.md"
```

# Comparing arbitrary minimum lifts by the constraints lost at one point

**PAYMENT · [Slack](../../../../../../OBLIGATIONS.md) · Author argument.** Use the [fixed guarded body and payment convention](../mf-payment/cells.md#1-experiment-and-conclusions) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. Write $`m=rk`$, $`d=m^2`$. There are $p$ labels and $r$ blocks per bank. On the face $`H=0`$ the body is $`M_k`$. At label $j$ each opposite pair of blocks has a nonnegative joint table of mass $`s_j`$. All copies of a block at that label have identical full pattern marginals. The display keeps label masses and label bit means, but only **sums over labels** of cross moments. The guard gives

```math
 0\le \mathrm{xc}(K_k)-\mathrm{xc}(M_k)\le O((p+m)^2).
```

For the upper bound, take the convex hull with the guard by scaling the two formulations. A weight-zero recession direction projects to zero since the projected bodies are bounded. This also works with unbounded fibers.

A payment lift has $b$ inequalities with slacks $`F_i`$, free equations and affine output. It projects exactly to $`K_k`$. One section picks a lift of each one-selector word $`(j,x,y)`$ before testing. At **every** test from the [brief](../../../../SPRINT.md#the-common-experiment) require nonnegative multipliers on one common open box about zero and the identity on **all** feasible lifted points

```math
 L+\langle\theta,A\rangle=\sum_i(w_i+\langle\theta,v_i\rangle)F_i,\qquad
 \sum_i\|v_i\|_2\|F_i(j,\cdot,\cdot)\|_2\le\gamma d\quad\text{for each }j.
 \qquad (1)
```

The last norm uses independent uniform bank words. Coefficients may change with the test. The minimum such $b$ is $`c_\gamma`$. The following bounds do not set the size of the box.

## 1. The same ordinary subproblem for both minima

At a **common** pair of words $`z=(x,y)`$ mix the $p$ atoms $`(j,z)`$ equally. Call the point $`a_z`$. Use the radial cone in direction coordinates

```math
 T_z=\{\lambda(u-a_z):\lambda\ge0,\ u\in M_k\}.
```

These cones are linearly isomorphic. Flip the corresponding bits in every label. A flipped mean subtracts from label mass, and a flipped mixed coordinate is obtained by inclusion and exclusion using the two bank singles and total mass. Permuting block patterns proves exactness on fractional points. Only the active face needs these symmetries. Put $`t=\mathrm{xc}(T_0)`$, counting inequalities of any real extension as before. Define the ordinary deficit $`\Delta=\mathrm{xc}(K_k)-t`$.

For **every** ordinary lift $Q$ of size $b$ choose **any** atom section. Let $`N_Q(z)`$ count distinct slacks positive at some selected $`(j,z)`$. For any other lift $R$ write $`\bar N_R=\mathbb E_z N_R(z)`$. Then

```math
 \begin{aligned}
 N_Q(z)&\le b-t \quad\text{for every }z,\\[0pt]
 b-\mathrm{xc}(K_k)&=(\bar N_Q-\bar N_R)
      +\big((b-\bar N_Q-t)-(\Delta-\bar N_R)\big)
      \quad\text{if }R\text{ is minimum}.
 \end{aligned} \qquad (2)
```

The two parenthesized counts after the plus sign are nonnegative excesses over the **same** cone optimum. Indeed restrict $Q$ by $`H=0`$, and average the chosen preimages. The cone at that average has the homogeneous equations and exactly the inequalities with zero slack there, allowing redundant rows. A direction satisfying them works for some positive step since the other finitely many slacks are strictly positive. Its image is exactly $`T_z`$ since every $u$ has a preimage, and a difference of two lifts projects to the difference of their outputs. The lost inequalities are exactly the union counted by $`N_Q(z)`$. This proves the first bound and interprets the second, which follows by subtraction. One may simultaneously maximize the lost set on each atom fiber by averaging witnesses, since the slacks are nonnegative. The section in (1) suffices for the lower bound.

For an integer $`l\ge2`$ put

```math
 B_l=\big((2l-1)!!\big)^{1/l},\qquad
 \tau=(8\gamma B_l)^{-l/(l-1)},\qquad
 C=\mathrm e\,\tau/2 .
```

**Stability forces** $`\bar N_Q\ge C\tau^2 pd`$, counting even just inequalities responsive somewhere. Consequently

```math
 \max\{0,C\tau^2pd-\Delta\}\le c_\gamma(K_k)-\mathrm{xc}(K_k)
 \le 4pd+O((p+m)^2).                                                 \qquad (3)
```

The upper bound is [the common-output construction](../mf-payment/cells.md#3-a-simultaneous-stable-replacement). It uses actual nonnegative affine multipliers on the entire new lift. At $`p=m`$, fixed $`\gamma\ge1`$, a subcubic excess requires **both** $`\Delta=\Omega(pd)`$ and the following for every ordinary minimum. If that minimum loses $`o(pd)`$ rows on average, the stable replacement must save $`\Omega(pd)`$ rows among the surviving cone inequalities relative to it. More precisely it must save at least $`C\tau^2pd-\bar N_R-o(pd)`$. Thus an example of a small loss in one supplied lift alone gives no additive theorem.

## 2. Why the lost set is large

At a label write $`Z=\mathrm{vec}((2x-1)(2y-1)^\top)`$ and $`f_i=F_i(j,\cdot,\cdot)`$. Comparing coefficients in (1) on the section gives $`\sum_i v_i\mathbb E[f_i Z^\top]=I_d/4`$. Mixed monomials pair only with their own sign product. All constant and single-bit corrections vanish. In addition every responsive inequality ($`v_i\ne0`$) has $`w_i\gt0`$ by the open box. It vanishes on every lifted winner.

A unit Frobenius reading $W$ of the sign matrix satisfies $`\| \langle W,Z\rangle\|_{2l}\le B_l`$. For a linear form of independent signs the even moment of order $`2l`$ is at most $`(2l-1)!!`$ times variance to the power $l$ by expansion and pairing. Condition on the second bank, apply this bound on the first and use the triangle inequality in $`L^l`$ for the sum of squared row readings of the second. Applying the same bound to each row gives the claim. Hence if $f$ has support probability $u$, Hölder gives

```math
 \|\mathbb E[fZ]\|_2 \le B_l u^{(l-1)/(2l)}\|f\|_2 .
```

At each test and label project off the span of all responsive $`v_i`$ whose $`f_i`$ have $`u\gt\tau^2`$. If its dimension is $s$, taking traces after projection gives $`(d-s)/4\le\gamma d/(8\gamma)=d/8`$. Thus there are at least $`d/2`$ such indices at that label.

For a fixed inequality let $`h_j`$ be the chance that a uniform test at label $j$ hits its support on the section. This is the average measure of its two word projections, at least the square root of its support probability. Write $`\mu=\sum_j h_j`$. There are at most $`\mu/\tau`$ qualifying labels, and the probability of response is at most $`\exp(-\mu)`$ by independence of the test choices across labels. Thus the expected number of counted labels per index is at most $`1/(\mathrm e\tau)`$. There are at least $`Cpd`$ distinct qualifying responsive inequalities across tests. Each has at least one label with support greater than $`\tau^2`$. A single common $z$ hits each with probability at least $`\tau^2`$ even if the supports overlap completely across labels. This proves (3).

This calculation uses the projection and hit method in [Replacing the block lift, Section 2](../mf-payment/result.md#2-how-much-must-change) at `493207a877e8832fec031aecaccc0f85d7c8e2e9`. The full support moment bound gives $`\tau=\Omega(1/(\gamma\ln(2\gamma)))`$ by choosing $`l=\lceil\ln(8\gamma)\rceil+1`$ and $`B_l\le2l`$. It is the loss at a common point that permits comparing two unrelated lifts.

## 3. How much of the block problem survives

For $`k\ge2`$,

```math
 t\ge\max\left\{2pd,\ \frac{pr^2}{2}(3/2)^{k-2}\right\}.                \qquad (4)
```

At zero words use the parity-one rows of [Cells, Section 2](../mf-payment/cells.md#2-exact-rectangle-count-after-projection). These sum selected masses of $10$ or $01$ over labels. They vanish at the anchor, so their homogeneous readings are valid on the cone. Take the earlier columns minus the anchor. The same rectangle proof, with half the total marks, gives $`2pd`$. For the second bound use [Blocks, Sections 1–3](../mf-payment/blocks.md#1-a-section-using-only-displayed-equations) at `b208774fd70b0256e169c37a3b123368d24e4d56`. Choose one common word pair with all left flags zero, right flags one, their designated copies exact, and all data bits zero. This anchor is in the displayed section. Both row modes vanish by the $01$ flag line. The radial cone of that section equals the section of the radial cone by the homogeneous equations, directly by scaling differences from the anchor. Again the earlier columns minus this anchor and the homogeneous rows give exactly the same matrix. LP duality for the tight rows works on the cone even though it is unbounded. The earlier lower count therefore applies without a bit loss.

### Several anchors and an embedded body

Here is another comparison, including a stronger constant in the payment loss for growing $k$. Fix $`1\le h\lt k`$. In each block independently designate $h$ uniformly random distinct ordered positions. Generate $h$ common word pairs. In each block the designated bits in pair $l$ are the $l$th unit vector translated by a uniform binary word using bitwise exclusive or, with the same translation for all pairs at that block. Fill all other bits independently and uniformly in each pair. Let $`T_*`$ be the radial cone at the mean of the corresponding $`a_z`$. Set $`t_h=\mathbb E\,\mathrm{xc}(T_*)`$ and let $`M_{k-h}'`$ use the same $p,r$ with $`k-h`$ bits per block. Then

```math
 \begin{aligned}
 t_h &\ge \mathrm{xc}(M_{k-h}'),\qquad t_1=t,\\[0pt]
 c_\gamma(K_k)&\ge t_h+Cpd\,
 \frac{h\tau^2}{1+(h-1)(\tau^2+(h/k)(1-\tau^2))}.
 \end{aligned}                                                        \qquad (5)
```

For fixed $\gamma$ and $l$, choosing $`h\to\infty`$, $`h=o(k)`$ makes the fraction tend to one. The same comparison (2) holds after taking expectations with this anchor law and counting the union over all pairs. The cone optimum in (2) must then be replaced by $`t_h`$.

**Proof of the embedding.** Undo the designated flips in all labels. Call the designated positions tags. Form a section of the original active body as follows, then take directions at the mean.

1. In every opposite table impose equality of corresponding tags using their binary mismatch expectation. Forbid two different tags on by setting the product of differently indexed opposite tags to zero. These equations use the sum over all labels. Nonnegativity forces every positive table entry to have equal tags on the two sides, either both zero or the same unit vector.
2. Whenever tag $l$ is on, fix every data bit to its value at anchor $l$. Set the expectation of the bit mismatch times the opposite tag bit to zero. This again uses only displayed coordinates. All anchors satisfy the section. At any one label the masses of the separate tags agree in all tables by the shared marginals and connectedness of the complete bipartite graph.
3. Call zero tags active. The active masses are label masses minus the sums of their tag means. Read each active data bit by subtracting the tag means weighted by the prescribed data values from the bit mean at that label. Read each active cross product by subtracting the summed tag masses weighted by the prescribed products. All these readings vanish at the mean anchor. On directions impose total active mass one. The resulting readings belong to $`M_{k-h}'`$ since the active parts of the tables still have identical incident pattern marginals, and a direction scales all their masses by the same nonnegative factor.

Conversely any desired active tables, placed at zero tags throughout, satisfy the section and yield the desired readings after subtracting the mean anchor. Thus this is an exact projection of an affine section of the cone. No lifting map into the original tables is required.

**Proof of the loss.** For a support of measure $u$ at one label let $S$ count how many of the $h$ word pairs hit it. Each marginal pair is uniform. For two distinct pairs, condition on the tag positions. In the sign-character expansion of the support indicator, only terms on the designated coordinates survive averaging the independent remaining bits in both pairs. On the tags one uniform word differs from the other by a fixed mask, so by orthogonality the absolute covariance is at most the sum of squared nonconstant coefficients supported there. Each nonempty index set has probability at most $`h/k`$ of being contained, by considering any one of its coordinates. The total squared nonconstant mass is $`u(1-u)`$. Thus

```math
 \mathbb ES=hu,\qquad
 \mathbb ES^2\le hu+h(h-1)(u^2+(h/k)u(1-u)).
```

Apply $`(\mathbb ES)^2\le\Pr(S\gt0)\mathbb ES^2`$. The resulting lower bound increases with $u$. Use $`u\gt\tau^2`$ at one qualifying label for each of the $`Cpd`$ inequalities from Section 2. All hit inequalities disappear at the averaged lift of the anchors. This proves (5).

## 4. Two tests of a proposed reverse inequality

The supplied table lift of the active piece loses exactly $`pr^2`$ nonnegativities at one common pair. Each table is deterministic there. Its cone at zero drops just the zero-pattern pair in each table. Adding those rows back costs $`pr^2=o(pd)`$ for growing $k$ **if this very presentation of the cone is kept**.

At $`k=1`$, the unrestricted cone can already be cheaper. Its projected conditions on directions, in addition to the inherited equations and the free selector differences of sum zero, use label first moments $`X_{ja},Y_{jb}\ge0`$ and

```math
 0\le Z_{ab}\le\sum_j\min(X_{ja},Y_{jb}).
```

Indeed the three remaining cells at each label bound its contribution between zero and that minimum. Every sum in the interval can be split, independently per pair. It suffices to impose $`Z_{ab}\ge0`$ and sum auxiliary real numbers bounded above by both means, with no individual lower bounds. Thus $`2pd\le t\le 2pd+d+2pm`$ while $`\mathrm{xc}(M_1)=4pd`$. At balance the active deficit is $`2pd-O(d)`$, exceeding the supplied loss $pd$ for large $m$. A repair argument that universally charges just the missing table rows is false.

At $`k\ge2`$, intersecting the translated cone with all one-bit cell constraints is also insufficient. At one label take mass $`1/2`$ on each of

```math
 ((1,0),(1,0)),\qquad ((0,1),(0,0)),\qquad ((0,0),(0,1)),
```

padded with zeros, and mass $`-1/2`$ at the all-zero pair. This lies in the translated cone. The zero-word selector simplex gives lineality for adjusting the selector masses, and the three positive atoms contribute nonnegative multiples of differences from the zero word at their label. Every displayed bit has mean $`1/2`$ or zero. The first opposite pair is identical and all other pairs have zero joint ones. All one-bit cells are nonnegative. But in the relevant block table the first bits would be identical, and their common event and the other two events would be disjoint with total probability $`3/2`$.

## 5. Provenance

[Walter and Weltge, v1 of 25 May 2018, introduction and Theorem 1](https://arxiv.org/pdf/1805.10325v1#page=2) consider radial cones and contrast the known matching example with their odd-cut lower bound. Their [journal record](https://doi.org/10.1016/j.orl.2019.05.004) dates from 2019. Neither family is used as a premise. See also the [parent prior-art comparison](../../../../../cost-of-cancellation/PRIOR-ART.md) and the [minimum-lift example for another model](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/rigidity.md) at `b90843c0dd2f05b282d3208d0ab0c778b57ee408`. The latter uses literal capacity to detect excess above a known cube optimum. Equations (2)–(5) compare actual payments to an ordinary radial problem without knowing either optimum. Scope, search and verification are recorded in the handback.

**Checks.** [Excess.lean](Excess.lean) proves the finite common-step criterion, projected trace inequality, hit bound from the stated second moment and the savings subtraction. Lean 4.19 reported `propext`, `Classical.choice` and `Quot.sound`. [cones.py](cones.py) checks 51,552 pooled sums, all 256 supports in a three-bit correlation test, the empty joint support in the failed repair and 139,776 fractional tables with independently specified edge parities. The general projection, moment, Fourier, block and geometric arguments are hand proofs.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-excess
python3 -B "$d"/cones.py
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Excess.lean")
node graph/github_math.cjs "$d"/cones.md
```

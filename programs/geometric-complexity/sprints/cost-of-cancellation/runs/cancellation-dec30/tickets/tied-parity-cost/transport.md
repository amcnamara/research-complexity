# One copy of a supplied pair suffices for every projected parity tie

**Counterexample to charging a separate copy at each menu.** In the [fixed layout](occupied.md) let the reference fully occupied projected winner $F$ have an exact pair with $c$ negative and $b$ positive inequalities. Then there are nonempty polytopes $`Q,R`$ in the original ambient coordinates such that

```math
 \begin{aligned}
 \mathrm{xc}(Q)&\le c+O_\Delta(d),&
 \mathrm{xc}(R)&\le b+O_\Delta(D),&
 C_n+Q&\subseteq R,\\[0pt]
 h_R(v)&=h_{C_n}(v)+h_Q(v),&
 \pi F_R(v)&=\pi F_{C_n}(v)+\pi F_Q(v) .
 \end{aligned}                                                     \qquad (3)
```

The last line holds on **one common family**, simultaneously over all menus $w$, all $`L\ge n^2+1`$, and all perturbations

```math
 v=L u+\pi^\top(w+z),\qquad \lVert z\rVert_1\lt1 .
```

Positive multiples also work. One preimage of each sum suffices across the entire family. On the projected primary dictionary $P$ alone, use prices $w+z$ and identity observation. In that case both overheads are $`O_\Delta(d)`$ and both winning faces are kept in full.

The premise is a supplied **exact** pair on one face. This is a size comparison. No small pair is assumed to exist for a hard graph, no support algorithm is used, and the conclusion in (3) is local in price. The distinction between (3) and a global ambient identity is necessary.

## Put the reference pair in the right hyperplane

By [clipping unmarked coordinates](occupied.md#paying-for-the-optional-losing-label) we have a pair $T+B=C$ for the reference projected winner with at most $2d$ additional inequalities on each side. Here $`T=F_P(w_0)`$, $`w_0`$ is the reference mask, and $`h=h_P(w_0)=k-1`$. Choose $`p_*\in T`$. Apply the linear map $`x\mapsto x-(w_0\cdot x)p_*/h`$ to both sides and add $`p_*`$ on the positive side. This fixes the target after translation, so we retain the same notation with

```math
 w_0\cdot B=\{0\},\qquad w_0\cdot C=\{h\},\qquad p_*+B\subseteq C .   \qquad (4)
```

This uses no lift of $B$ inside the positive lift. In particular, even a polynomial negative budget much larger than $`D\log D`$ does not enter the positive overhead.

## A switch with a uniform price gap

Let $s$ belong to the product of the convex hulls of the possible local truth tables, one hull per slot and vertex. These hulls need only simplex weights on at most $`2^{1+2\Delta}`$ choices each. Different endpoints can disagree and global charge parity need not hold in this relaxation. Every actual mask belongs to it.

Write $`E_w=\lVert s-w\rVert_1`$. Each truth table has half ones, by flipping one first bit. Two different local truth tables are complementary or differ on half the entries, since the difference of two distinct binary affine functions is constant one or nonconstant. Hence they differ on at least four entries. Distance to a binary vector is affine on the cube. Averaging within the local hulls gives

```math
 w\cdot(w-s)=E_w/2,\qquad
 \lVert s-w\rVert_\infty\le E_w/4,\qquad
 (w+z)\cdot(w-s)\ge E_w/4 .                             \qquad (5)
```

The last bound is uniform even for $`\lVert z\rVert_1\le1`$. We will add the same large multiple $Ms$ to the retained outputs of each term. It will select the correct switch without deciding the winner of either supplied polytope at the perturbation.

## Transport of a variable vector

For each binary string $`\sigma`$ on these $d$ entries, even an invalid mask, define a permutation $`\Phi_\sigma`$ as follows.

* Read the charge at every nonroot vertex as one minus its all-zero assignment entry. Replace the root charge by the unique one that makes the total odd.
* For each edge choose one endpoint. Read each coefficient bit as the XOR of the all-zero entry there and the entry with only that corresponding edge bit set.
* Use these choices in the [tree involution](occupied.md#all-menus-are-images-of-the-same-reference).

At genuine masks this recovers the stated permutation. Even for an inconsistent binary pattern it gives an automorphism of $P$. The same edge map acts at both ends. This fact will be used in the inclusion proof.

Fix $`H\ge1`$ bounding the absolute values of the coordinates of $B$ and of $`C+[-1,1]^d`$. Put $`A=6\Delta H`$. For a vector $y$ in this range use the following linear relation $`\mathcal L(s,y,Y)`$ to transport it.

Compute the edge coefficients and tree parities with relaxed binary XORs. For each XOR take the convex hull of its four input-output triples by simplex weights. For any fixed binary inputs $`a_*,b_*`$, the error of the output from $`a_*\oplus b_*`$ is at most the sum of the two input errors. This follows at each corner and then throughout the hull by affinity of distance to a bit. Tree parities are computed from the children and the nonroot charge once per subtree. Each such parity uses each of its input entries once. The error in any one control bit relative to its value at $`\sigma`$ is therefore at most $`\lVert s-\sigma\rVert_1`$. The root charge is unnecessary in these calculations.

At a given vertex let $a$ denote its at most $`3\Delta`$ incident control bits, one tree flip and two coefficient bits per edge. For every possible binary local control pattern $l$ let $`\phi_l`$ denote its permutation of label indices. For each output coordinate $j$ of this clique require

```math
 |Y_j-y_{\phi_l^{-1}(j)}|\le 2H\sum_i |a_i-l_i|
 \quad\text{for every }l .                                             \qquad (6)
```

The right hand side is affine in $a$ at fixed $l$. This relation has witnesses for **every** allowed $`s,y`$. First use independent input bits of the specified means to give each XOR a feasible output mean in succession. For the last step average the permutations of $y$ over local binary patterns with the specified means, using any joint law. Relative to a fixed pattern, the probability of a difference is at most the sum in (6). There is no requirement of a global probability law. These averages establish feasibility of linear constraints, with no randomness in the lift.

In particular every feasible output obeys, for **every** binary $`\sigma`$,

```math
 \lVert Y-\Phi_\sigma y\rVert_\infty\le A\lVert s-\sigma\rVert_1 .       \qquad (7)
```

This follows by choosing in (6) the controls computed at $`\sigma`$. When $s$ is binary the output is exact.

## The two lifts

Take $`M=16A(d+1)`$. All three coordinate groups below are disjoint. Call the coordinates priced at minus one by $u$ the penalty coordinates. The unused coordinates are those outside both the penalty and retained groups.

* **Negative.** Use the local hulls for $s$, one $`y\in B`$, and $`\mathcal L(s,y,Y)`$. The retained output is $Ms+Y$. All other outputs are zero.
* **Positive.** Use the same local hull constraints, one $`x\in C`$, penalty outputs $`\xi`$ in their unit box and arbitrary unused outputs in their unit box. Use the additional relations

```math
 \begin{aligned}
 &0\le\lambda\le1,\qquad 0\le a\le\lambda\mathbf1,\qquad
 w_0\cdot a\le (h-1)\lambda+d\sum_j\xi_j,\\[0pt]
 &y=x+a-\lambda p_*,\qquad \mathcal L(s,y,Y),\\[0pt]
 &0\le e_i\le s_i,\qquad e_i\le 1-s_i,\qquad
 |r_j|\le 2A\sum_i e_i .
 \end{aligned}                                                        \qquad (8)
```

The retained positive output is $Ms+Y+r$. Here $a$ is a vector in the retained coordinates, separate from the controls of (6). The $`e_i`$ permit a bounded correction when the switch is fractional. They all vanish at binary switches. For the projected primary version omit penalty and unused coordinates, interpreting the penalty sum as zero.

All displayed outputs are bounded, including $Y$ by (6). Each system uses only one copy of its original lift. The local hulls, XORs, inequalities (6), slack corrections and vectors in (8) use $`O_\Delta(d)`$ inequalities and new variables, plus $`O(D)`$ for the ambient boxes. All sums reused across coordinates can be named by equations. This also gives $`O_\Delta(D)`$ new nonzeros apart from the supplied systems, using intermediate variables for their outputs. Arbitrary real magnitudes are allowed. For rational data the projection in (4) can use a binary $`p_*`$ and polynomial-bit coefficients. A polynomial-bit $H$ in the description size suffices by basic feasible solutions after conversion to standard form and clearing denominators. No bound on the given lift sizes, uniform generation, scalar network size or depth is inferred.

## Every sum has a fixed lift

Fix a word point $p$ and a feasible representation of any $`q\in Q`$ with switch $s$, pre-transport vector $`y_B`$ and transported output $`Y_B`$. Set $`\xi`$ and the unused positive coordinates from $p$. Round $s$ to a binary $`\sigma`$ by nearest endpoint, ties fixed once. Write $`m=\sum_i\min(s_i,1-s_i)=\lVert s-\sigma\rVert_1`$ and $`X=\Phi_\sigma^{-1}\pi p`$.

* If $`\xi=0`$ then $`X\in P`$ by the automorphism property. If also $`w_0\cdot X=h`$, put $`x=y_B+X`$ and $`\lambda=0`$, $a=0$. This is feasible by (4) and $`X\in T`$.
* Otherwise put $`x=y_B+p_*`$, $`\lambda=1`$, $a=X$. If $`\xi=0`$, the missed integer score is at most $h-1$. If some penalty is present, $X$ is binary and $`d\sum_j\xi_j\ge d`$. Thus (8) holds in both cases.

Now $`y=y_B+X`$. Pick any feasible positive transport $Y$. By (7),

```math
 \lVert Y_B+\pi p-Y\rVert_\infty\le 2Am .
```

Use exactly that difference as $r$, with $`e_i=\min(s_i,1-s_i)`$. This gives a lift of $p+q$ with no knowledge of the tested price. For a general sum average over a fixed convex decomposition of the target part. On a duplicate sum choose one representation and one lift once. This proves global containment in (3), even for negative points corresponding to inconsistent or fractional switches. In the projected primary version take any generator of $P$ as $`\pi p`$. The proof uses all columns at once.

## Every maximizing switch is exact

Compare a feasible point at $s$ to the point in its own system at $s=w$ with the same $y$ and the same other coordinates. Keep $`x,a,\lambda,\xi`$ fixed when present. At the new switch set $r=0$. This point exists by feasibility of transport. The change in the non-switch part of the retained output is at most $`3AE_w`$ in maximum norm by (7) and $`\sum_i e_i\le E_w`$. By (5), changing to $w$ gains at least

```math
 (M/4-3A(d+1))E_w=A(d+1)E_w .
```

This is strict for any wrong switch, even when $L$ is arbitrarily large. At the correct switch compare the positive correction $`a-\lambda p_*`$ and penalties to zero. Their total change in score is at most

```math
 -\lambda(1-\lVert z\rVert_1)-(L-d)\sum_j\xi_j .                    \qquad (9)
```

Indeed the base score comes from (8) and $`w_0\cdot p_*=h`$. Permutation preserves the maximum norm bound $`\lambda`$ on the correction. Therefore each winner has zero penalty and $`\lambda=0`$. All unused outputs may tie.

For the actual target, every word with a penalty loses. Every unpenalized word losing at $w$ has gap at least one, and comparison with any winning word changes by less than one under the perturbation. Thus with $`z'=\Phi_w^\top z`$ the three winning images are exactly

```math
 \begin{aligned}
 \pi F_{C_n}(v)&=\Phi_w F_T(z'),\\[0pt]
 \pi F_Q(v)&=Mw+\Phi_w F_B(z'),\\[0pt]
 \pi F_R(v)&=Mw+\Phi_w F_C(z') .
 \end{aligned}                                                       \qquad (10)
```

Use (4) and $C=T+B$ to get both claims of (3). These are set identities including every tie. There is no assertion that two arbitrarily chosen sum and negative winners subtract to a feasible target word. Small multiples of **every** $`z'`$ are allowed. Thus the construction transports the same all-price pair inside each projected winner. Further exposed refinements can be taken in both terms without a new inequality or a new lift for any column. At the closed radius one, support equality follows by continuity. The strict argument for whole ties in (9) ends at the open radius.

## Which costs are equivalent

Let $`a(c)`$ be the least positive lift size in (3) at negative budget $c$, with containment and every indicated projection. By [the restriction bound](occupied.md#what-any-one-projected-tie-costs) and this transport, for a constant $K$ depending only on the degree bound,

```math
 b_F(c)+d-\dim F\le a(c),\qquad
 a(c+Kd)\le b_F(c)+KD .                                               \qquad (11)
```

For the projected primary version the last $D$ can be $d$. The left side needs just one original menu and its whole projected winner. For a family with freely chosen polynomial negative budgets, a gain $`\omega(D\log D)`$ from these simultaneous requirements is therefore equivalent to the same gain on one fully occupied projected winner. The exponential number of menus supplies no such gain by itself. A common addition to both terms preserves the tested face identities. The lower comparison works on any redesign, and the upper comparison can start anew from the cheapest supplied pair.

This addresses the obstruction in [the local contact argument](../expanded-probes/contacts.md) at `578aa0872bdc7be8192688ebf1387a80a2811c2f`, which sums costs over a list and pays for negative lifts inside the positive budget. The [prefix switches](../expanded-probes/switches.md) there choose different positive branches with a common negative term. Here the two variable polytopes both have to move. The essential inclusion step is rounding the **given negative lift** and realizing the same word addition even when the rounded switch is invalid. Comparing the maxima alone would miss that step.

These formulas do not give $`C_n+Q=R`$ globally. For example, a retained binary winner can occur with every unused single independently set to zero in the positive system. Every true winning word uses one selector and the negative term has zero singles. A small penalty on every selector single therefore witnesses a strict ambient error arbitrarily close to a menu. Within the projected primary version the negative term can also have fractional switch points that matter away from the tested prices. No exact primary identity at all prices follows from the construction.

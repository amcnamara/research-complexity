# How much can counting the supports used to remove minima prove?

**MINIMA · Structural lower bounds · [Slack obligation](../../../../../../OBLIGATIONS.md).** The [cubic decision](../../../../SPRINT.md) remains open. The following obstruction applies even at the exact minimum over pairs.

The row minimum can be subtracted exactly after splitting the positive multipliers into extreme rays. The size of a ray's support is a charge against actual inequalities lost on exposure. This suggests using the high nonnegative rank of the recovered table to force a large charge, then repeating on the surviving face.

**Limit.** Even using one common numerical factorization of the entire target slack table, the support sizes, their antichain inequalities and the local rank bounds below, this argument can certify at most $`O(D\log D)`$ on a binary hull in $D$ coordinates. This holds for all price choices, including overlapping families and adaptive face and image restrictions. The proof tests the numerical lower-bound implications directly. It gives no pair of lifts. An argument that retains **which inequalities** occur together, or uses the motion of the negative body, has more information.

## 1. The physical charge and the exact minimum

Let $P$ be any nonempty polytope with generating points $`p_x`$, including all vertices. Use all binary words for the correlation target $`P=C_n`$, whose coordinates are singles and distinct unordered products. Put $`R=P+Q`$ with $`Q=\mathrm{conv}\{q_j\}`$ nonempty. Use real lifts fixed before all prices with $a,b$ inequalities for $Q,R$ respectively, free equations, arbitrary coefficients, affine outputs and unrestricted fibers. Write $`B=a+b`$, use $h$ for support, and set

```math
H_w(x)=h_P(w)-w\cdot p_x,\qquad S_w(j)=h_Q(w)-w\cdot q_j,\qquad
T_w(x,j)=H_w(x)+S_w(j).
```

Fix one preimage of each $`p_x+q_j`$ in the positive lift, with inequality slacks $`t_{xj}\ge0`$. A dual optimum $`u_w\ge0`$ gives $`T_w(x,j)=u_w^\top t_{xj}`$ by [support duality](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a`. This uses only the positive block. In general

```math
u_w^\top \min_x t_{xj}\ \le\ \min_x u_w^\top t_{xj}=S_w(j).
```

For example let $`P=Q=[0,1]`$ and take $`y\ge0,\ s\ge0,\ 2-y-s\ge0`$ with output $y$ for the sum. At translation zero take preimages $`(y,s)=(0,0),(1,1)`$ of the two words. At price $+1$ the last two slacks add to $2-y$. Their sum has minimum one on these columns, while their coordinate minima add to zero. At price $-1$ the first slack applies and the winning word changes. The other translation also lifts. No lower bound follows from this presentation.

For a replacement-independent test let $K$ consist of all $`v\ge0`$ for which the combination of physical slacks with weights $v$ is affine in the output on the affine hull of the positive lift. Equivalently the linear combination of the slack differentials vanishes on the kernel of the output differential there. Thus $`K=\{v\ge0:Mv=0\}`$ for some fixed matrix $M$ and contains every $`u_w`$. Choose one vector $`v_g`$ per extreme ray. These generate this pointed polyhedral cone. Write $`I_g=\mathrm{supp}(v_g)`$ and $`c_g=|I_g|`$.

Decompose each $`u_w`$ nonnegatively in these rays. The affine slack for a used ray vanishes at every lifted maximizer of $w$, since the original row does and all terms are nonnegative. Consequently its affine function on $R$ is a support slack at some price $`z_g`$, fixed independently of where the ray is used. A linear functional on the direction space extends to the ambient space. Any ambiguity annihilates both summands' direction spaces. Hence

```math
v_g^\top t_{xj}=H_{z_g}(x)+S_{z_g}(j).
```

The same coefficients $`\lambda_{wg}`$ in the decomposition give

```math
H_w=\sum_g\lambda_{wg} H_{z_g},\qquad
S_w=\sum_g\lambda_{wg} S_{z_g}.                                      \qquad (1)
```

Indeed pick one maximizing word and one maximizing translation at this row. Both types of summands vanish separately there. Holding each choice in turn fixed proves the two equalities. The choices can change between rows. This removes the entire minimum, at the cost of **distinct rays**, which can greatly exceed the number of physical inequalities.

## 2. What the sizes alone imply

For the numerical test retain the first equality of (1) on **all** columns with one common list of nonzero target support slacks $`h_g=H_{z_g}`$. Omit any zero target functions. Retain positive integer costs $`c_g`$. Keep all prices together, allowing an arbitrary finite list or the entire family. For a collection of rows let $A$ be the union of indices used with positive coefficients, counting each once. For nonempty $A$ write $`c_*=\max_{g\in A}c_g`$.

The following tests apply globally with $`s=B`$. They apply with the **smaller** allowance $`s=B-L(F)`$ whenever the rows have a common maximizer on each body and $F$ is the intersection of the target maximizing faces. Here $`L(F)`$ is a certified lower bound on the minimum combined cost for target $F$, also allowing lower bounds from affine images of $F$.

```math
 \begin{aligned}
 c_* &\le s,\qquad \sum_{g\in A}\binom{s}{c_g}^{-1}\le1,\\[0pt]
 \dim\mathop{\mathrm{span}}\nolimits\{h_g:g\in A\}+c_*
     &\le s+1\qquad\text{if the target rows have a common maximizer}.
 \end{aligned}                                                        \qquad (2)
```

For a single row one can require $`|A|+c_*\le s+1`$ as well. Empty lists are free. For example all rows individually losing at most $t$ inequalities together have nonnegative rank at most $`\sum_{i=1}^t\binom Bi`$, regardless of changes of optimizer on $Q$. This last implication uses the global count and each individual cap.

**Proof of the tests.** Restrict $M$ to the union of the supports in $A$. This union is contained in the union of the supports of the original row multipliers. With common maximizers, impose the exposing equations on the two lifts. Every positive multiplier slot becomes tight throughout the lifted positive face and can be converted into a free equation. This is the [shared face argument](../../reports/2026-12-31-063034-startup.md) at `0d59c9391e62a2940e636c7e09af15873fcf95e4`. Finitely many rows suffice to expose either intersection by summing their prices, since a polytope has finitely many faces. Thus the union size is at most $s$. Without common maximizers on the addition there is no such deduction for that union.

On $`I_g`$ the kernel has dimension one. Otherwise perturb a ray in both directions in the larger kernel, retaining nonnegativity. In particular no two ray supports coincide or contain one another. In a random permutation of $s$ slots the events that each such support is an initial segment are disjoint, proving the antichain inequality. The restricted matrix has rank at least $`c_*-1`$ using just one largest support, so its kernel has dimension at most $`s+1-c_*`$. If the target rows share a maximizer $`p_{x_0}`$, the target functions are the images of the corresponding rays under the single linear map

```math
v\ \longmapsto\ \big(v^\top(t_{xj}-t_{x_0j})\big)_x
```

for any fixed $j$. This proves the rank bound. Choose each row decomposition linearly independent by eliminating dependencies. This proves the singleton bound even after omitting zero functions, using just the supports of the retained rays.

## 3. A ceiling for all these numerical deductions

Let $`\phi(P)`$ count complete flags of nonempty faces, one face of each dimension. A point has one flag. Put

```math
d=\dim P,\qquad k(P)=\lfloor\log_2\phi(P)\rfloor,\qquad
B_0(P)=2(d+k(P)).
```

**Claim.** At $`B=B_0(P)`$ the numerical target requirements of (1)–(2) all hold simultaneously, even using the smaller allowances $`s=B_0(P)-B_0(F)`$ for **every** family with common target face $F$, regardless of the addition. This is a bound on the strength of the inference. The requirements omit the actual support sets, their linear realization, and the second equality of (1).

For a point there is nothing to show. Otherwise the complete flags partition by their penultimate facet $G$, so $`\sum_G\phi(G)=\phi(P)`$. Use the relative facet slacks as the common target functions, with the following numbers in the tests.

```math
 c_G=k(P)+1-k(G),\qquad
 2^{-c_G}\le\frac{\phi(G)}{\phi(P)},\qquad
 \sum_G 2^{-c_G}\le1.                                               \qquad (3)
```

The inequality follows from $`\phi(P)\lt2^{k(P)+1}`$ and $`\phi(G)\ge2^{k(G)}`$. For every price, the target slack lies in the cone of the facet slacks vanishing on its maximizing face, by the relative normal cone description. Choose an independent sublist per price. This is one numerical equality on the entire target, so it remains true on all mixtures of columns and all overlapping restrictions.

If the rows share the target face $F$ of dimension $f$, every used facet $G$ contains $F$. Each flag of $F$ extends to one of $G$, giving $`k(F)\le k(G)`$. For any nonempty list $`f\lt d`$. Therefore

```math
 s=B_0(P)-B_0(F)\ \ge\ 2c_G+2(d-f-1).                              \qquad (4)
```

The rank of the used functions is at most $`d-f`$ because they are affine and vanish on $F$. For an individual price the same bound applies to the chosen list size. This gives the rank and singleton tests. Globally $`B_0(P)\ge2c_G`$ for every facet. For either allowance, $`\binom{s}{c_G}\ge\binom{2c_G}{c_G}\ge 2^{c_G}`$, where the last inequality follows by choosing one member of each of $`c_G`$ pairs. Now (3) gives the antichain test, even for the union of arbitrarily many overlapping lists each meeting $`2c_G\le s`$. This proves the claim.

**Recursion.** Consider lower bounds obtained by ruling out integer budgets with the stated numerical requirements, starting with any bounds at most $`B_0`$. Allow further exposed faces, affine images, and independent maximization of the lower bounds used for each continuation. An image flag pulls back to a chain of faces of the original polytope. Two distinct image flags contain incomparable faces at some common image rank. Their inverse images are still incomparable, so extensions to full flags are distinct. Thus $`B_0`$ cannot increase under images. The claim and induction on the deductions show that no such lower bound exceeds $`B_0`$. Smaller continuation bounds only enlarge the allowances. This also permits the dimension charge for a face, which fits in (4), and adding lower bounds over actual Cartesian factors since their flags can be interleaved in a fixed order.

For a binary hull in $D$ coordinates, $`\phi(P)\le d!(d+1)!`$. Project to $d$ independent coordinates and triangulate on original vertices, for instance by pulling in one fixed order. Each top simplex has volume at least $`1/d!`$ by integrality and the hull lies in the unit cube. Each flag extends to a flag of simplices by successively extending in the triangulation of the next face. The minimal containing faces recover the original flag. There are $`(d+1)!`$ flags per top simplex. Hence $`B_0=O(D\log D)`$.

**Record sizes.** Even the record step by itself is consistent with these tests. Take record lows of $`B_0(C_n)/n^3`$ tending to zero. Whenever a face $F$ projects onto a translate of $`C_{n-\ell}`$, with $`1\le\ell\lt n`$, its numerical allowance is at most

```math
 B_0(C_n)-B_0(C_{n-\ell})\ \le\ 3\ell B_0(C_n)/n=o(\ell n^2).
```

The tests pass at this smaller scale for all such faces at once. These are records of the bound on the proof method. No equality with actual minimum costs is claimed.

## 4. What would change the decision

For $`D=n(n+1)/2`$, a lower bound forcing a loss of $`\eta\ell n^2`$ for one of these restrictions of an actual minimum pair at each sufficiently large record size would imply $`V(n)\ge\eta n^3/3`$ there, contradicting a subcubic sequence. The numerical inference above cannot force this for any fixed $`\eta\gt0`$. It allows exponentially many different support slacks, even though an exact nonnegative factorization on the full correlation target requires at least $`(3/2)^n`$ terms by [Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3).

One missing implication is concrete. If a ray's **actual** support lies in a row multiplier's support, it can be subtracted with a small positive coefficient from that multiplier inside $K$. Thus its affine slack must vanish on every lifted maximizer of the row, even if a chosen decomposition never used it. The numerical tests cannot enforce these containments across rows. They also do not place the recovered target factors back in the original left cone. A true common negative winner gives an additional direct factorization by using just that translation. The ceiling does not cover that inference.

The argument applies anew to every replacement and to separate factors. Padding by $`(Q+R,2R)`$ costs at most $`a+2b`$, and any excess over the minimum has to be paid in a net charge. [RED](../sf-red/faces.md) at `12fcbeb6a0e28400ddc758bef0b836baf10aabf8` obstructs a net charge on all comparable pairs. [KERNEL](../sf-kernel/deficit.md) at `fd2a8c31f284c40e7c842815fd541ad105558565` obstructs rechoosing representatives in one supplied cone. Neither obstruction is assumed for a minimum pair. The [two minimizations](../sf-normalize/normalization.md) at `b1c9622dd37546b3a21435f5d6c463856e921cd1` need not give the same pair. No joint-factor minimum is substituted for the physical minimum here.

## 5. Comparison and checks

[Conforti, Cornuéjols and Zambelli, Theorem 2.1 and Section 4](https://personal.lse.ac.uk/Zambelli/papers/surveyextended%20formulations-Feb2010.pdf#page=3) give the classical projection-cone step. [Hertrich and Loho, Lemma 4.4](https://arxiv.org/pdf/2411.03006v4#page=14) record the exposed-face identity. The permutation argument is the [Lubell–Yamamoto–Meshalkin inequality](https://page.math.tu-berlin.de/~felsner/Lehre/DSI25/Skript-v2025.pdf#page=83). The local [mixed-difference argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/joint-feature/span.md) at `968897eca8ecea8cd54cfdc4bac08eecbab91c51` gives a global ray count. The [flag argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/projection.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c` already bounds forward face-count deductions. Here (3)–(4) handle **one list of exact numerical target slacks and support sizes** satisfying all the local tests, including when many different numerical rows expose the same face.

[Minimum.lean](Minimum.lean) checks the subtraction in (1) given the nonnegative additive pieces, the integer bounds in (3)–(4) and the local reciprocal-binomial sum. The projection cone, passage from real lifts, flags, recursion and asymptotics are hand proofs. No independent verdict or priority claim. The five axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. Replay with Lean 4.19.0 from the repository root.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-minima
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Minimum.lean")
node graph/github_math.cjs "$d/supports.md"
```

I checked the program index, semantic results, academic graph and primary texts. The historical semantic shard warned of staleness. The academic snapshot reported arXiv changes through 29 December 2026, S2AG CS of 10 November 2026 with citing years from 2020, and July Crossref links. Citation and reference checks for both preprint and journal identifiers of Kaibel–Weltge and Hertrich–Loho had gaps, including no S2AG match on the latter journal DOI and no outgoing S2AG references for Kaibel–Weltge. Recent editions and priority remain unresolved.

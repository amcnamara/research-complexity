# What full preimages add to the mask tree

**MINIMA · Hand argument for [faces](../../../../../../OBLIGATIONS.md).** On the fixed lists of [RED](../sf-mask-test/tree.md) at `0aa5075280812efd4fd3b15cb97a4f675c9c885f`, a test of the **whole affine fiber over every point of each recorded hull** still cannot force a long path of distinct first losses. This covers all mask orders and descendants, all omitted paths, both lists, all fixed parent comparisons, and both nonnegative price readings in the specified neighborhoods. The implication uses the old arrays unchanged. It does **not** refute the corresponding statement for genuine lifts. Section 4 identifies an extra boundary requirement equivalent to full containment.

## 1. Test on one list

Take finitely many columns $`z_\ell\in\mathbb R_+^b`$ with outputs $`p_\ell=\pi(z_\ell)`$ under an affine map. Write $`E=\mathrm{aff}\{z_\ell\}`$ and $`P=\mathrm{conv}\{p_\ell\}`$. At each output in $P$ allow **every** tuple in $E$ with nonnegative entries and that output. Denote the union of these tuples over a face $F$ by $`S_F`$. Output membership in $P$ is a premise of this diagnostic test. It is not an equation of a lift. No cost claim is made for imposing it.

The test is necessary for genuine lifts. On a polytope image choose preimages of its vertices, plus finitely many feasible points spanning the affine hull of the slack image. Include any desired further probes. Slack differences determine output differences because a zero direction of all slacks on the equations gives a line, constant in a bounded image. Every affine combination of these columns with nonnegative resulting slacks comes from the same affine combination of feasible points, which satisfies all equations and inequalities. Thus the test in that case uses exactly the genuine slack tuples, even with unbounded fibers. Price identities hold on all of them. This observation only explains the necessity of the test.

Let $`r_i=(z_{\ell,i})_\ell`$ be row $i$ on the list and $`K=\mathrm{cone}\{r_i\}`$. Identify an affine loss with its vector of values on the outputs. For a tested nonempty face $F$ suppose $g$ is zero exactly there and positive elsewhere in $P$. Require $`g\in K`$, and for every affine $f$ vanishing on $F$ require

```math
             g+\epsilon f,\ g-\epsilon f\in K
             \quad\text{for some }\epsilon\gt0.                        \qquad (1)
```

All true supporting losses satisfy this on a genuine list by finiteness of the output vertices and duality, after normalization to minimum zero. For the root take $`g=0`$. No uniform radius is assumed.

## 2. Full tight sets and directions

Let $`K_g`$ be the minimal face of $K$ containing $g$ and put $`I_F=\{i:r_i\in K_g\}`$. This is the union of supports over **all** nonnegative readings of $g$. Indeed every positive summand belongs to $`K_g`$. Conversely $g$ lies in its relative interior, so a small positive multiple of each such row can be subtracted in the face, including when the row is zero. Averaging the readings gives one positive on the entire union.

Then

```math
 \begin{aligned}
 I_F&=\{i:z_i=0\ \text{for all }z\in S_F\},\\[0pt]
 \mathrm{aff}(S_F)&=E_F:=E\cap\{z_i=0\ (i\in I_F)\},\\[0pt]
 S_F&=\{z\in S_P:z_i=0\ (i\in I_F)\}.
 \end{aligned}                                                        \qquad (2)
```

To prove this, the simultaneous reading shows necessity of the zeros on $`S_F`$ and sufficiency inside $`S_P`$. Every reading extends from recorded columns to the entire affine hull. Since $g$ is a midpoint in (1), both endpoints are in $`K_g`$. Subtraction shows that every $f$ in (1) reads zero on $`E_F`$. In particular $`\pi(E_F)\subseteq\mathrm{aff}(F)`$.

A face of a finitely generated cone is exposed. Choose a linear functional $`\lambda`$ on the column index space nonnegative on $K$ and zero there exactly on $`K_g`$. For the whole cone use zero. Then $`v=\sum_\ell\lambda_\ell z_\ell`$ is nonnegative, with zeros exactly on $`I_F`$. Let $`z_0`$ average all recorded columns over $F$, so $`\pi(z_0)`$ lies in its relative interior. For sufficiently small $`t\gt0`$,

```math
            z_*=\left(1-t\sum_\ell\lambda_\ell\right)z_0+t v
```

is in $`E_F`$ and positive on every remaining coordinate. Its display is close to $`\pi(z_0)`$ in $`\mathrm{aff}(F)`$, hence in the relative interior of $F$. All short steps in $`E_F`$ from this point remain over $F$ and nonnegative. This proves (2), including strictness simultaneously and the asserted affine hull. In particular this argument handles rows zero on all the recorded columns of $F$ but positive at some other tuple over $F$.

For any two tested faces $`G,F`$ we consequently have

```math
                   G\subseteq F\quad\Longleftrightarrow\quad
                   I_F\subseteq I_G.                                  \qquad (3)
```

For the reverse implication use (2) and the fact that convex combinations of recorded columns cover each face. At a step from $F$ to $`G\subseteq F`$ the union of all supporting rows for the loss of $G$ restricted to the parent, after deleting the parent zeros, is exactly $`I_G\setminus I_F`$. Necessity follows by (2) on $G$. Restricting the simultaneous reading on the whole list proves sufficiency. The same argument holds for another parent price with the same zeros and property (1) relative to the parent, by applying (2) within it. For this application include enough tuples over $F$ to span $`E_F`$ and project onto the vertices of $F$. The relative price identities have to hold on those tuples.

This gives the full comparison on parent directions. Any signed affine reading constant on $G$ vanishes after centering on $`E_G`$. On $`E_F`$ its differential therefore factors through the coordinates $`I_G\setminus I_F`$ by the kernel inclusion from (2). The coefficients work on the **whole** parent. Requiring all branch choices to use that kernel, including off-path columns and changes of preimage, adds no row charge to (1).

## 3. Applying the test to every strict mismatch history

The original request is about the [prefix test](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678`. The [earlier continuations obstruction, Section 5](../../reports/2026-12-31-094534-continuations.md) at `d453c4d1793ae0287f08516e3f8a0cf7b86f85cc` allowed advance specification of a subexponential family of paths. Here all compatible partial assignments of masks to controls are tested at once. We retain [the whole-parent equation (4)](../sf-residual/proof.md#the-common-faces-and-the-parent-equations) at `f06d6b72acf956fde53a312a6ce743da235c142e`. The [earlier order criterion](../sf-minima/intervals.md) at `ad604045ed858a4fc22bdc505061d4be23e77292` alone did not supply the numerical readings.

Use RED's notation, $`p=t=m=N=\lfloor n/3\rfloor`$, and one-selector words $`(e_j,x,y,0)`$. Their displayed singles and pair products are $`v(e_j,x,y,0)`$. The negative list sums two copies of one independent word per label. The positive list adds one arbitrary word at an arbitrary label. RED includes the displayed coordinates themselves. The two lists meet all the following requirements before any continuation is specified.

For a partial history on controls $H$ take any positive weights on its individual label mismatches and sum them to form $g$. Each list has zero columns exactly at simultaneous matching of **all** constituents. Its face projects from these columns. On each list we check (1) for this entire history, including forms coupling two already assigned controls.

* At selector $j$, replace assigned bits $`x_h`$ successively by $`\alpha_{jh}`$. A quadratic word expression changes by a linear combination of $`(x_h-\alpha_{jh})d`$ for a remaining single bit $d$ or a selector bit. Indeed squares have been reduced, and a coefficient depending on the label is a linear combination of selector bits. Substituting into a product of assigned bits first leaves the other bit and then a label-dependent coefficient. These are exactly the comparison components on the root.
* If an affine expression vanishes on the matching face of the negative list, independent variation at every label makes the substituted word expression constant separately at each label. Those constants have fixed sum with multiplicities on the **entire** negative list, canceled by the affine constant. On the positive list independent variation of the added word forces all label constants equal. The same argument applies to RED's padded lists, with an independently variable added word on each side. Thus after normalization no residual reading remains on the relevant list. This reasoning is separate on the two lists. For forms from a common target substitution, RED's common coefficients still apply.
* For each control distribute part of each strictly positive mismatch weight to its group event, leaving the rest nonnegative. Equations (2)–(5) of [RED, Sections 3–4](../sf-mask-test/tree.md#4-nonnegative-margins-and-the-exact-price-scope-proved-here) allow sufficiently small signed combinations of all those comparison components on the whole lists. Sum over controls. All uses can be taken simultaneously on both lists since the sets are finite. This proves (1). In particular the normalized prices and signed expressions agree also on every nonwinning column. They extend by affinity to every tested tuple there.

All matching faces are thus covered by (2) and (3), and the readings persist on every permitted preimage of every translated pair of outputs in these hulls. The compatibility is numerical. Given a negative output and the translate by a word, the two corresponding loss readings differ by the target loss regardless of the tuple choices. Order reversal uses the same two lists. Every history, even when the next mask is chosen after inspecting all these sets, uses disjoint first losses inside each list. By [RED, Section 5](../sf-mask-test/tree.md#5-total-cost-padding-and-scope-of-redesign) the total is at most $`2c_N=o(ptm)`$ on the original lists and $`3c_N=o(ptm)`$ after ordinary padding, where $`c_N`$ counts every position on one original list. Optimizing over all records satisfying just these tests cannot increase the minimum. There is no restriction to a given policy for selecting the active positions.

This does not assume neighborhood coverage for an arbitrary price exposing the same face. For a complementary test, [MATRIX, Sections 2–3](../sf-annihilator/closed.md) at `1b131cb3af034328fae1ab671f927cacddbc981d` considers whole closed child cones in one prescribed order and a tilted price from a deeper commitment. It uses different columns. The order quantifiers and price sets of the two statements cannot be combined.

## 4. The missing boundary test

Let $`T=\{z\in E:z\ge0\}`$. Having every tuple in $T$ project into $P$ is equivalent to the following apparently local condition.

> Every tuple over $P$ positive on all coordinates outside $`I_P`$ projects into the relative interior of $P$.

If containment holds, short steps at a strict tuple in every direction of $E$ are feasible. The image of $E$ is the affine hull of $P$, proving the condition. Conversely take a strict tuple over the relative interior from Section 2 and any tuple of $T$ projecting outside $P$. On their segment the first point on the relative boundary of $P$ occurs strictly before the outside endpoint. It remains positive on every coordinate outside $`I_P`$, contradicting the stated condition. This shows why merely finding **one** strict tuple on every tested face cannot replace checking the whole boundary.

For the original lists a concrete failure is forced. The common negative column with all control bits zero and payload bits one wins all the boundary prices of [the persistence test](persistence.md#1-which-prices-and-which-choices). If all positive boundary readings were present, the zero-gap rectangle argument there with all labels and all pairs would require $`2ptm`$ positive positions. The same common winner remains available after padding. Consequently at least one such nonnegative loss on the positive output hull is absent from its row cone. If containment held, that loss would be nonnegative on all of $T$ and tight somewhere. Conic duality on the affine equations of $E$ and the nonnegative coordinates would give exactly such a reading. Thus containment fails. Even requiring the strict exposures tending to each of those boundary costs would fail by closedness of the finite cone.

For genuine arbitrary replacement of both lifts this test gap is real. They satisfy containment and the negative winner can change. A universal bound $`ptm\le C(a+2b)`$ at the padded cost would imply $`a+b\ge ptm/(2C)`$ on the original pair. Neither the strict branch obstruction nor the [outside-set motion test](coded.md) at `49c8bd84d93bc68d298a6601066cb36385393b58` proves or refutes that bound.

## Evidence

The geometric ingredients are finite-dimensional face duality and affine spans. Compare [Gouveia, Parrilo and Thomas, Theorem 4.11](https://arxiv.org/pdf/1111.3164#page=15) for the Boolean face embedding criterion and [Braun, Fiorini, Pokutta and Steurer, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) for the slack of a nested pair. The distinction here is the scope of tested price neighborhoods and tuple quantifiers on the pinned records. I checked the program and semantic index and the local citations and references under arXiv 1111.3164 and [its DOI](https://doi.org/10.1287/moor.1120.0575) alongside [the earlier search](persistence.md#5-evidence-and-replay). The same snapshots and outgoing coverage gaps apply. No priority or independent review claim.

[Closure.lean](Closure.lean) checks forced zeros, the two-sign implication, strictness in the simultaneous witness and the segment argument, and order reflection from the tuple descriptions. Its five axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. Face exposure, the affine argument, the application to the recorded arrays and the failure of full containment are by hand. Replay with Lean 4.19.0.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-branching
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Closure.lean")
node graph/github_math.cjs "$d/closure.md"
```

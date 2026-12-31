# Which mixture directions survive the entire tree?

**Open · [Faces and recourse](../../../../../../OBLIGATIONS.md).** On any hypothetical subcubic sequence, a reference lift common to every compatible continuation loses almost all payload directions, even after optimizing which directions to keep. This holds after restarting at **any** prefix with linearly many controls left. Changes of the lift have a separate rank obstruction below. These are structural lower bounds. They do not establish the physical cubic bound.

## Common directions, including arbitrary cancellations within mixtures

Use the [full prefix tree](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678` and [whole-parent equations](../sf-residual/proof.md#the-common-faces-and-the-parent-equations) at `f06d6b72acf956fde53a312a6ce743da235c142e`. In the [sprint model](../../../../SPRINT.md), $`R=C_n+Q`$ with $`C_n`$ the hull of binary singles and distinct pair products and $Q$ any nonempty real polytope. Fix both entire lifts, of costs $a$ for $Q$ and $b$ for $R$, before all prices. Equations are free, outputs affine, fibers possibly unbounded. Write $P$ for the positive lift, $`\pi`$ for its linear output part on differences and $S$ for its physical slack differentials. Count physical rows once.

At the root require one selector out of $p$ and zero spare bits. At each step $h$ a fresh vector of $p$ bits specifies the control at each selector. All choices are present. Write $`\sigma`$ for the complete array of bits, $x$ for a control word of length $t$, and $m$ for the number of payload bits. For a prefix $v$ let $`L_v`$ be the direction space of the full preimage of its positive face. Write $`J_h`$ for the newly tight physical rows along a path and $`L_h`$ for the successive spaces there. The cited face argument gives
```math
 L_h=L_{h-1}\cap\ker S_{J_h},\qquad
 A_h S_{J_h}u=V_h(\pi u)-\sum_l\sigma_{lh}Y_l(\pi u)
 \quad(u\in L_{h-1}).                                                    \qquad (1)
```
Here $`Y_l`$ reads all $m$ products of selector $l$ with payload, and $`V_h`$ reads those of control $h$ with payload. The matrix $`A_h`$ is fixed on the whole parent at this child. In particular changing the negative translation anywhere in that parent makes no difference to (1).

Fix any prefix $v$ of depth $s\lt t$. For every label $j$ and word $x$ extending its prefix define
```math
 U_v(j,x)=\bigcap_{\sigma\supseteq v,\ \sigma_j=x} L_\sigma,\qquad
 d_v(j,x)=\dim Y_j\pi U_v(j,x).
```
Here $`L_\sigma`$ is the terminal space. Intersect **before** projecting. At each terminal with $`\sigma_j=x`$, a common vector can use different base points in the lifted face. It may involve many labels or arbitrary other output coordinates. Even common slack changes suffice, since equal slack differentials in $`L_v`$ preserve the same subsequent zeros in (1). Every vector in the intersection has $`Y_l\pi u=0`$ for $`l\ne j`$. Indeed at a future step vary just the mask bit of $l$ in the terminal relation from (1). Hence $`V_h\pi u=x_hY_j\pi u`$ for every future step. This argument also works at $p=1$ when no other label occurs.

Let $`b_v`$ count rows still available, meaning rows not identically tight on the lifted face at $v$. For a uniform independent suffix of the mask array,
```math
 (t-s)\sum_j \mathbb E_{x\mid v,j} d_v(j,x)\space
 \ \le\ \mathbb E_{\sigma\mid v}\sum_{h=s+1}^t\sum_j\space
 \max_{\substack{x_{\lt h}=\sigma_{j,\lt h}\\ x_h\ne\sigma_{jh}}} d_v(j,x)\space
 \ \le\ 25 b_v .                                                         \qquad (2)
```
The first average is over uniform extensions of the label's prefix. For its inequality flip just bit $h$ of the sampled word. It remains uniform and is one competitor in the maximum.

For the other inequality, choose in each intersection vectors whose $`Y_j`$ images form a basis of its image. Do this for **all** words before sampling the suffix. Every row now has just one fixed scalar function, its slack differential on these vectors indexed by label, word and basis index. Pad the indices to $m$ by zero. For each sampled history, label and step take any maximizing opposite word. Its vectors are in the lifted parent because the prefix through the preceding step has a compatible continuation. By (1) the readout is their $`Y_j`$ image up to sign, so at least the indicated dimension of distinct rows in $`J_h`$ have nonzero evaluations there. Every row of $`J_h`$ vanishes on every matching word's vectors, by extending the current prefix compatibly with that word. Thus the [one-space estimate, sections 2–3](../../reports/2026-12-31-100034-prefix-rank.md#2-a-rank-estimate-for-a-random-history) applies at dimension one to each remaining physical row. Its maximum number of labels at its one activation has expectation at most 25. This proves (2), including the maximum taken after the entire path is known.

For $`p=t=m=\lfloor n/3\rfloor`$, $`a+b=o(ptm)`$ and $`t-s\ge\delta t`$ with fixed $`\delta\gt0`$, the left sum of mean dimensions before multiplication by $`t-s`$ is $`o(pm)`$, uniformly in the prefix. This applies at a stopping time chosen from the revealed bits. At a terminal the matching label's payload image has dimension $m$, by lifting all unit changes at any one winning negative translation. An argument using only that terminal fact would interchange projection and intersection.

For an actual convex mixture the first changed bit is already an obstacle. A positive weight on a target word violating that bit gives strict loss at the exposing price. With any negative summand it cannot lie on the corresponding sum face, since the two losses are nonnegative. Different decompositions of the same output cannot repair this. Equation (2) additionally covers signed differences that need only lie in the direction spaces. In particular, insisting on one actual preimage difference per word before branching is covered even with arbitrary changes of mixture realizing those same differences. The [earlier hard section](../sf-mix/sections.md) at `32031b539b642659cafae8f62733140832c07f40` supplies a translate in a fiber. It gives no simultaneous membership in these lifted faces.

## A charge for nonzero entries on later matching columns

On a single completed path let $`E_h`$ be the coordinate subspace on all columns $`(j,x,k)`$ matching through $h$, including all suffixes and payload indices. The following lower bounds work for **any** nested linear subspaces $`E_0\supseteq\cdots\supseteq E_t`$. Fix the original linear table $`T:E_0\to L_0`$ of lifted differences. The columns can be arbitrary preimage differences of mixtures. For a replacement $`T'`$ on these same tests require $`T'(E_h)\subseteq L_h`$ for all $h$. On actual fixed outputs one also has $`\pi T'=\pi T`$. Allowing this equality to be dropped only strengthens the lower bound.

Use $`S_{\le h}`$ for all rows newly tight in steps one through $h$, and $`S_{\lt h}`$ for the earlier steps. Define
```math
 \rho_h=\mathrm{rank}(S_{\le h}T|_{E_h})-\mathrm{rank}(S_{\lt h}T|_{E_h}).
```
Then the **one final change**, even after cancellation of intermediate revisions, obeys
```math
 \mathrm{rank}\big(S(T'-T)\big)\ \ge\space \sum_h\rho_h.                      \qquad (3)
```
Indeed $`\rho_h`$ is the dimension read by $`S_{J_h}T`$ on $`E_h\cap\ker S_{\lt h}T`$, by projecting a joint image onto its first component. Pick test combinations there giving independent readings. On these combinations the final change has zero earlier readings and negates the chosen new readings. In any dependence of these changed columns, restricting to the earliest represented step contradicts independence. This uses a single matrix, with no claim that the raw ranks of all restrictions add.

If instead revisions $`T_h:E_h\to L_h`$ are made as bits arrive, with $`T_0=T`$, put $`D_h=T_h-T_{h-1}|_{E_h}`$. For the cost of **all changes together**,
```math
 \mathrm{rank}[S D_1\ \cdots\ S D_t]\ \ge\space
 \sum_{h=1}^t\mathrm{rank}(S_{J_h}T_{h-1}|_{E_h}).                       \qquad (4)
```
Later revisions lie in earlier kernels. At each step the displayed violation is exactly the negative of the new reading of the revision, proving (4) by the same earliest-step argument. This bound even permits the choices to anticipate future bits. The stack contains the image of the total revision on every test kept until its last compatible step, by telescoping there. A bound for the stack alone would not lower-bound the final change. This is why (3) uses the original reference and earlier kernels.

The [residual bound](../sf-residual/proof.md), [confirmed independently](../sf-check-04/review.md) at `7e63df615b89560225d4c06254c3960198178753`, charges opposite columns when the comparison already vanishes on all matching columns. Equations (3) and (4) test the other possibility, a reference violating those zeros. A common rank budget $`o(tm)`$ forces a small sum in (3). It need not make each individual column a common direction as in (2). In particular a low-dimensional shared correction may have nonzero components on every label.

## Scope against the adversaries

All estimates are uniform over the two lifts. After ordinary padding replace $b$ by the actual new positive count, with new total at most $`a+2b\le 2(a+b)`$. After any other replacement use its two full counts and its own tree. Nothing fixes an old basis in a new lift. The proof needs full branching even after a prefix, beyond the [prescribed histories test](../../reports/2026-12-31-094534-continuations.md) at `d453c4d1793ae0287f08516e3f8a0cf7b86f85cc`.

In particular (2) also applies to the signed parent identities and nested spans of matching recorded differences in [RED's tree, sections 4–5](../sf-mask-test/tree.md) at `0aa5075280812efd4fd3b15cb97a4f675c9c885f`. Only the inclusion of child spaces in the new kernels and (1)'s readout are needed there. All choices of convex mixtures inside those spans obey the obstruction. Its small cost survives ordinary padding. The same reasoning applies to any replacement satisfying these identities at comparable cost. RED's records lack the full set of price identities of genuine lifts. This comparison cannot refute the bridge over genuine pairs.

These are hand deductions, with no independent verdict or priority claim. The [reviewed physical bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) remains unchanged. The missing step is to control the shared corrections **and** the row spaces of the comparison after matching zeros are enforced, at the same translation on every path.

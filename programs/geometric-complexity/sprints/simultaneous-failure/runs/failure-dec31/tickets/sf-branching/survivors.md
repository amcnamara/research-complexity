# Reordering the boundary tests leaves the main cancellation on surviving rows

**MINIMA · Structural result for [faces](../../../../../../OBLIGATIONS.md) · Author proof.** Most independent boundary mask bits can be altered without changing any of the actual nested faces or the normalized readings on each current parent. This holds even when the order and omissions are chosen after the draw. On the resulting family a constant amount of cancellation at target zeros must come from positive slots **never lost on this path**. It must be present on almost every word even allowing that word its own terminal translation. This explains why large changes off the path need not pay for first losses. The [unrestricted cubic question](../../../../SPRINT.md) remains open.

## 1. One path with many compatible masks

Use the [root and prices](persistence.md#1-which-prices-and-which-choices) at `49f00ab2410ec4ae835df61cadaee682dc661c1f`. The full real lifts of $Q$ and $`R=C_n+Q`$ have $a$ and $b$ physical inequalities and are fixed before the experiment. They allow arbitrary sharing, equations, affine outputs, unbounded fibers and full replacement. Assume $`a+b=o(n^3)`$, $`p=t=m=\lfloor n/3\rfloor`$, $`L=ptm`$ and $`D=n(n+1)/2`$. Minimize costs. The selector parent has target words $`c=(j,x,y)`$ with one selector, free binary controls and payloads and zero spares. The same letter denotes the displayed word. At position $`e=(h,k)`$ and mask $`\sigma\in\{0,1\}^p`$, the linear cost and target loss are

```math
 B_{e,\sigma}=x_h y_k+\sum_j\sigma_j(s_j-s_jx_h-s_jy_k),\qquad
 H_{e,\sigma}(c)={\bf1}\{x_h=y_k=1-\sigma_j\}.                         \qquad (1)
```

All costs vanish on a fixed anchor $`c_0`$ with zero controls and all payloads one. They are calibrated endpoints with additional zeros. This experiment concerns the corners themselves. It does not impose the same mask across the payloads of one control.

Draw one independent uniform mask at each position. Choose any ordered subset of positions after seeing the whole draw. At each step expose by its cost on the current faces of all three bodies, preserving the common target anchor. Start with a generic refinement preserving the selector parent and after each step allow a generic refinement preserving the entire new target face. We take such refinements to align directions, as in [the common projection argument](../../reports/2026-12-31-083034-mask-faces.md) used in [the prefix report](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678`. On a current target face with direction space $V$, a further price in $`V^\perp`$ avoiding finitely many vertex ties outside $V$ places the negative directions inside $V$. The positive directions are then also in $V$ by addition. Fix the refinements when comparing completions of this path.

**What the flag records.** At position $e$ call a label visible if a word of that label in the previous target face has $`x_h=y_k`$. On such a word membership in the new target face determines $`\sigma_j`$ since the minimum is zero. At every other label both orientations are zero throughout that label on the parent. Write $`J_e`$ for those other labels and take $`J_e=[p]`$ at omitted positions.

With probability at least $`1-2^{-\Omega(D\log D)}`$, simultaneously for all these orders and omissions,

```math
                     \sum_e (p-|J_e|)=O(D\log D).                      \qquad (2)
```

Indeed the number of choices of ordered subset, target chain and repeat locations is at most $`2^{O(D\log D)}`$. The sequence of positions alone costs at most $`tm\log_2(tm+1)`$ bits by padding. Repeat indicators cost $`tm`$ bits. Each strict chain extends to a complete flag, with a subset of its ranks specifying the chain. The binary target has at most $`D!(D+1)!`$ complete flags by [the flag estimate](../sf-minima/supports.md#3-a-ceiling-for-all-these-numerical-deductions) at `42f499f666832fd9eb63b866c5e222a9e53f772d`. A fixed description specifying $r$ visible bits has probability at most $`2^{-r}`$. A union bound proves (2).

**What the lifts record.** Freeze this ordered subset and change all the bits indexed by the $`J_e`$ arbitrarily. Inductively the target losses coincide on each previous target face. Therefore the price difference vanishes on its direction space. On **all** negative and positive columns of the corresponding parent it is separately constant, so subtracting the two respective minima restores exactly the same normalized losses. This includes all nonwinning points and all preimages in each parent. Thus the actual intermediate exposed faces, their full preimages, the extra refinements and every set of first tight positions stay unchanged. Even the sets of valid normalized multiplier readings on each restricted lift are identical. Applying the fixed refinements is legitimate since the faces they act on agree. This compares paths with the same realized order. A policy inspecting other bits might itself select a different order on a new input.

We consequently have a product of $`2^{L-O(D\log D)}`$ mask arrays with the same nested tests. Each coordinate mask ranges over its free cube at $`J_e`$. This says nothing about the readings on earlier parents outside the current one. We test those on the **whole selector root** next.

## 2. What must change on the root

Fix any path satisfying (2). For **each** root word $c$ choose any point $`q_c`$ on the terminal negative face. Take arbitrary preimages of $`q_c`$, $`q_c+c`$ and $`q_c+c_0`$. The same columns serve every mask completion. Write $`z_i^+(c),z_i^0(c),z_\ell^-(c)`$ for the two positive slack lists and the negative one, with $`z^0`$ at the anchor. Let $S$ be the positive slots which are not identically tight on the terminal lifted face and define $`S^-`$ analogously. These sets exclude **all** first losses, including those at refinements.

For any root price $`r=(e,\sigma)`$ in the family fix any optimal nonnegative root multipliers $`u_{ri},v_{r\ell}`$ on the two lifts. Affine support duality and additivity give, with $`d_r(q_c)`$ the actual negative excess,

```math
 \sum_i u_{ri}z_i^+(c)=H_r(c)+d_r(q_c),\qquad
 \sum_{i\in S}u_{ri}z_i^0(c)=d_r(q_c)=
                 \sum_{\ell\in S^-}v_{r\ell}z_\ell^-(c).               \qquad (3)
```

Here the anchor translate is on the terminal positive face. All readings are on the same root lifts, even for prices used late or omitted. Put

```math
 A_{rc}=\sum_{i\in S}u_{ri}\big(z_i^0(c)-z_i^+(c)\big)_+,\qquad
                         0\le A_{rc}\le d_r(q_c).                     \qquad (4)
```

This is an actual downward change on positive rows. A common summand whose slack is unchanged between the word and the anchor contributes zero to (4), however large its contribution to (3).

**Claim.** With uniform pairs and independent fair bits on their respective free sets, and uniform root words, we have both statements below.

1. For all but $`o(tm)`$ pairs the fraction of free masks admitting
   $`\mathbb E_c[(1-H_r(c)) A_{rc}]\lt1/8192`$ is at most $`2^{-p/8}`$. This holds for every fixed choice of the columns. Even the multipliers can be chosen separately to try to pass this threshold at each mask.
2. For each fixed collection of multipliers, on all but an $`o(1)`$ fraction of words **every** choice of terminal translations and preimages at that word has $`\mathbb E_r[(1-H_r(c)) A_{rc}]\ge1/8192`$. The exceptional words can depend on the multipliers.

In particular if every position is visited, almost all these tests are at positions on the path. One can change their masks together while keeping the very same nested faces. The first statement permits choosing the columns **after** the original draw and order and then testing the whole family. It does not say that the initially drawn array already charges every possible later choice of columns.

The argument combines [SHARE's clipped product estimate](../sf-load/boundary.md#2-a-numerical-budget-for-one-physical-row) at `1552015e1255257964382ed334058d3121de0278` and [NORMALIZE's signed cancellation](../sf-exchange/exchange.md) at `1612773b9d6e29984e524f448c1526283942c0be`. The change needed here is that the free labels can be different at every pair, with arbitrary completions. We then put the whole negative part of a signed reading on terminal survivors by (3).

## 3. A clipped estimate with different free labels

Use any subset of pairs $U$. For each $`e\in U`$ let $`T_e`$ be a subset of labels and take **one arbitrary completion per pattern** on $`T_e`$. The law at this pair is uniform on these patterns. Use counting measure on pairs and column labels and uniform probability on each mask pattern and on the two independent binary words. Denote the resulting integral by $`\int`$. Put $`H'=H{\bf1}\{j\in T_e\}`$, $`Z=1-H`$. This distinction matters because zeros at **all** labels are charged.

For any real table $D'$ and any nonnegative matrix $u$ with $b$ columns and $`uD'=H`$, put $`A=u(D')^-`$, taking negative parts entrywise. For any subset $B$ of columns and an absolute constant $C$ we have

```math
              \int {\bf1}_B H'\ \le\ C b+64\int {\bf1}_B Z A .         \qquad (5)
```

The letter $B$ here denotes just the column restriction. To prove (5) consider one product of $`u(D')^+`$ after multiplying by the column indicator. At each row clip that product at one, writing $`F_r(c)=\min(1,\lambda_r f(c))`$ for its value. Use $`F_{r,j}=\mathbb E_{x,y} F_r(j,x,y)`$. Define the active mass and zero mass

```math
 M_r=\sum_{j\in T_e}F_{r,j},\qquad
 N_r=\sum_j\mathbb E_{x,y}Z_r(c) F_r(c).
```

The integral of $`H' F`$ on rows with $`M_r\le64N_r`$ is bounded by the zero charge. For the other rows let $`k_r`$ be the smallest number of heaviest active labels totaling at least $`M_r/2`$. Group these rows by powers of two $`T,K`$ with

```math
                  T\le M_r\lt2T,\qquad K\le k_r\lt2K.
```

In particular $`K\ge1`$ and $`T\le4K`$. Two different minima of the coefficient $`\lambda_r`$ will be used.

**Pairs in one group.** Choose a row of minimum coefficient in the entire group. Its clipped column $G$ is dominated by every clipped column in the group. Its own head of $`k_r`$ active labels carries mass at least $`T/2`$ and at most $`2T`$. At every represented row the zero mass of $G$ on this head is at most $`T/32`$, even if the active set of that other row avoids the head entirely. Consequently at least $`3T/8`$ head mass is on labels at which the tilted success probability of that row is at least $`3/4`$. The tilt at label $j$ weights the uniform bank words by $`G(j,x,y)/G_j`$, $`G_j=\mathbb E_{x,y}G(j,x,y)`$, omitting zero masses.

At such a label the two chosen bank bits both have biases toward their required values with probability at least $`3/4`$. As in SHARE, at most $`8\ln(1/G_j)`$ bits can have such a bias in either direction. In fact the sum of $d$ signs oriented toward their favored values has tilted mean at least $`d/2`$. The exponential moment at parameter $`1/2`$ is at least $`\exp(d/4)`$ by Jensen and at most $`\exp(d/8)/G_j`$ by independent fair signs before tilting. Thus the number $P$ of represented pairs satisfies

```math
 \frac{3T}{8}P
 \le 64\sum_{j\ \mathrm{in\ head}} G_j\ln^2(1/G_j)
 \le 256\sum_{j\ \mathrm{in\ head}}\sqrt{G_j}
 \le 512\sqrt{KT}.                                                      \qquad (6)
```

For the second bound use $`z^2\exp(-z/2)\le4`$ for $`z\ge0`$, and for the third use Cauchy–Schwarz.

**Masks within a pair.** For each represented pair choose a minimum coefficient among just its rows in this group. Use that row's active mass $M$ and its own sorted active labels, now all in the same $`T_e`$. Its clipped column is dominated by each other one in this pair and group. Starting **at** its last head label, the tail has mass at least $`M/2`$ and each label has mass at most $`M/K`$. The normalized weights $`w_j`$ on the tail, dividing by $M$, therefore satisfy $`\sum w_j^2\le1/K`$.

Under the full uniform pattern on $`T_e`$, the zero probability at each tail label under this fixed column tilt depends only on that label's independent mask bit. Its mean is at least $`1/2`$ since the two target success cells are disjoint. The weighted tail zero probability thus has mean at least $`1/4`$. For a row in the group it is at most $`T/(32M)\le1/32`$. The probability of this downward deviation is at most $`\exp(-2K(7/32)^2)\le\exp(-K/16)`$. Indeed the centered two-point summands have absolute values at most $`w_j/2`$, giving the exponential moment bound $`\exp(z^2/(8K))`$ at parameter $z$.

For the group, multiply the mass bound $`2T`$ by $P$ and this probability. By (6) the result is at most an absolute constant times $`\sqrt{KT}\exp(-K/16)`$. For each fixed dyadic $K$ the sum of $`\sqrt T`$ over powers of two up to $`4K`$ is $`O(\sqrt K)`$. Summing $`K\exp(-K/16)`$ gives a finite constant. This proves the bound for one product.

On a hit the sum of the individually clipped nonnegative terms of $`u(D')^+`$ is at least one because the unclipped sum is at least $H$. On a zero the clipped sum is bounded by $`u(D')^+=u(D')^-=A`$ there. Summing over the original $b$ rows proves (5). In particular no term is counted once per possible free set.

## 4. Applying the estimate

For (3) take $`D'_{ic}=z_i^+(c)-z_i^0(c)`$. This gives $`uD'=H`$ on the whole root by subtraction, and $`u(D')^-=A`$ by nonnegativity and the anchor zeros. These are identities on physical columns with all multiplicities unchanged.

For the first assertion, (2) leaves only $`o(tm)`$ pairs with $`|J_e|\lt p/2`$. At each remaining pair consider its family of free masks passing the low test in assertion 1, choosing witnessing multipliers for each. If this family shatters at least $`p/16`$ labels, keep this pair and take one mask per pattern on such a trace $`T_e`$. Write $U$ for the kept pairs. Then (5) on all columns gives

```math
 \frac{p|U|}{64}\le\frac14\sum_{e\in U}|T_e|
       \le C b+\frac{64p|U|}{8192}.
```

Thus $`p|U|\le128 C b=o(L)`$. On all other remaining pairs, by Sauer–Shelah there are at most $`\sum_{j\le p/16}\binom pj\le (16\mathrm e)^{p/16}\lt2^{3p/8}`$ passing masks. Dividing by at least $`2^{p/2}`$ gives the claimed exception fraction.

For the second assertion take $`T_e=J_e`$ and use every position. At every word the hit frequency on its active pairs is one half the fraction of all pairs that are both active at its label and have equal bits there. Under the uniform root words the unrestricted equal-bit fraction has mean $`1/2`$ and variance $`1/(4tm)`$ by pairwise orthogonality. The mean fraction of inactive pairs at a uniform label tends to zero by (2). Thus all but $`o(1)`$ of the words have active hit frequency at least $`1/8`$. Among these words take for $B$ those admitting a choice with average zero charge less than $`1/8192`$. Choose the witnesses independently at each word. They are compatible in (3) because the multipliers are fixed. For the uniform mass $`\beta`$ of this set, (5) now gives

```math
                 \beta L/8\le C b+64\beta L/8192.
```

It follows that $`\beta=o(1)`$, as claimed.

## 5. The original draw, comparisons and limits

There is also a version for the unaltered draw. Fix in advance a collection of at most $`2^{o(L)}`$ arbitrary signed column tables. Allow a table to pass a price only when some nonnegative multiplier reads its whole target row exactly. In the trace proof use the full label set at every pair. For each fixed table, except for $`O(b/p)`$ pairs, the chance of admitting an exact reading with mean zero charge below $`1/8192`$ is at most $`2^{-p/8}`$. For any fixed fraction $`\gamma\gt0`$, the chance that any table passes this low test at that fraction of the original positions is at most

```math
           2^{o(L)}\,2^{tm}\, 2^{-(p/8)(\gamma tm-O(b/p))}.
```

This uses independence across pairs and a union bound over subsets. It covers one preassigned column section per negative vertex, since there are at most $`2^a`$ vertices. Take a terminal negative vertex after choosing the path. With high probability almost all original positions have the asserted charge for its fixed section, even if the order, vertex and root multipliers are chosen after the draw. Here the family of sections must be fixed before sampling. The sections in Section 2 instead work against the entire remaining product family.

**Comparison.** [WALL, Section 4](../sf-alternative/corners.md#4-every-negative-point-fails-on-independently-masked-rays) at `7aaae282c2e478c20d998702d4d56379bcb2670d` and [the persistence test](persistence.md) have overlapping independent-mask conclusions about the raw negative excess. Count this as a shared observation. WALL permits the original bodies and gaps below $`1/8`$, with information about the chosen list included. The persistence proof on the selector parent uses only the positive cost, reaches fixed tolerances below $`1/2`$ and transfers to orthogonal sign tests. Neither common-point count measures the positive declines in (4). [SYNTH's payment test](../sf-common/orders.md) at `af75f881c5ebe3983782bccea817ebe97cb6e00b` charges **newly tight** rows in an order with one repeated control mask. Here the charges are instead on the terminal survivors in an independent-mask experiment. The two path distributions cannot be identified.

The rank argument about the span outside a common set in [the three-bank test](coded.md) overlaps [NORMALIZE, Section 1](../sf-exchange/projection.md) at `1612773b9d6e29984e524f448c1526283942c0be`. The latter preserves a smaller full binary target and uses a different exposure. The sparse-span argument is one shared observation. The orthogonal sign tests and endpoint traces in the three-bank argument do not require a further target face after the shared set is chosen.

**Gap.** The payment (4) is on the root, where the changed prices may require different off-parent multipliers. The current parent readings are identical across the hidden choices. The surviving positions can pay at many prices. Even a mandatory decline averaged over all target zeros does not itself count inequalities, and the sets of surviving positions may have high overlap across different paths. All arguments survive any replacement before the experiment and ordinary padding at cost at most $`a+2b`$. A cubic charge there would suffice up to a factor two. No such charge has been obtained. The [reviewed baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) is unchanged.

**Evidence.** This is a hand argument. [Survivors.lean](Survivors.lean) checks the normalized comparison, support and upper bound on the decline, balance at a zero and the numerical head, tail and trace steps. Its six declarations use only `propext`, `Classical.choice` and `Quot.sound`. The flag count, transfer between faces, clipping and concentration, and asymptotic deductions are by hand. The primary comparison for the product estimate remains [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10) on a different predicate. The [program and graph search](persistence.md#5-evidence-and-replay) and the published comparisons above leave priority open. There is no independent verdict. Replay with Lean 4.19.0.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-branching
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Survivors.lean")
node graph/github_math.cjs "$d/survivors.md"
```

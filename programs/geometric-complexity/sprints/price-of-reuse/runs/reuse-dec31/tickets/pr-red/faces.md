# Which re-encodings defeat one common addition?

**RED · [faces](../../../../../../OBLIGATIONS.md) · author result.** There is one addition costing $`O(D\log D)`$ on each side that limits **both optimized tests** to $`O(D\log D)`$ on all ordinary register switches, even after changing the reference label, complementing bits, fixing any other bits to constants by arbitrary exposures and replacing both lifts. A count register with $`O(\log n)`$ extra bits removes the entire addition. Conversely a common exposed face with an arbitrary affine image $`C_k`$ needs $`n-k=\Omega(\log n)`$ to remove it completely. Partial escape can be cheaper.

This tests the [sprint](../../../../SPRINT.md) with its original whole prices. It is independent of the unreviewed register count. That count would give actual demands on a hypothetical polynomial pair. The argument here works for **all** sibling comparisons with distinct masks, even without requiring a positive witness. Consequently it still holds when the selector must supply those witnesses. No cheap starting pair or unrestricted improvement follows.

## 1. Choose the body before the encoding

Use the singles and pair-products hull $`C_n`$, $`D=n(n+1)/2`$, an arbitrary nonempty real polytope $Q$ and $`R=Q+C_n`$. Take real lifts of sizes $a,b$, counting inequalities once and permitting free equations, affine outputs, unbounded fibers, arbitrary sharing and replacement.

It is convenient to display the target in signed edge coordinates on $`n+1`$ labels. A word has $`z_0=1`$, $`z_i=1-2x_i`$ and edge entries $`z_i z_j`$. This is an invertible affine change, since $`4x_i x_j=1-z_0z_i-z_0z_j+z_i z_j`$. Use the linear part on additions, assigning the constant to the target and positive body. Flipping signs and changing the reference are signed coordinate permutations. Write $`E_{ij}`$ for an edge unit. Use the following $`4D`$ atoms, including both signs.

```math
       v_l\in\{\pm4 E_{ij},\ \pm 8n E_{ij}:0\le i\lt j\le n\},
 \qquad Z=M\left\{\sum_l t_l v_l:t\in\mathrm{Perm}(1,\ldots,4D)\right\}.
```

Here $`\mathrm{Perm}`$ is the convex hull of all permutations of the consecutive ranks. The size $`L=O(D\log D)`$ follows from [Goemans, Theorem 3 and its consequence](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4). A sorting network with $g$ comparators supplies $`2g`$ inequalities, with the stated asymptotic via AKS. This is an established input to the cost. Affine images use the same lift. Take $`Q^*=Q+Z`$, $`R^*=R+Z`$ at total cost $`a+b+2L`$. Their support difference is correct at **every real objective** by Minkowski addition. No dependence of the bodies on a later objective is allowed.

After seeing both bodies the selector can do all of the following.

1. Choose any signed labeling and reference. Fix any subset of nonreference bits to constants by any common exposures with precisely that target face. Keep the other bits and their pair products. More generally the proof below needs only two specific edge directions to belong to the direction space of the initial target face and to project to the indicated signed axes.
2. On the retained bits choose disjoint banks, register order, payload order and the tree of the brief. In particular $`d=2\lfloor k/6\rfloor`$ data bits and $`r=\lceil\log_2(d+1)\rceil\ge2`$ bits per register work at retained length $k$. In each sibling comparison use a common register and common interpretation of the data. The usual unsigned register can even be replaced by any real affine reading of these $r$ bits attaining every integer from zero to $d$. This extension concerns the comparison, without asserting that other encodings preserve the whole register experiment.
3. Use the canonical linearizations of the brief with arbitrary valid cumulative multipliers. Choose any terminal optimizers, common lifted preimages, supporting multipliers, retained witnesses and splits, on any presentations of the fixed bodies. Optimize over arbitrary finite lists and weights. To pool different restrictions in one table, take the prices on the original bodies with sufficiently large earlier exposing prices included, and evaluate each column on **every** price. This also permits using any one restriction throughout.

There are only finitely many allowed affine register readings at each size. Indeed, choose one register word per integer. The chosen set occupies more than half the cube. For each bit it contains two words differing just there. Their values differ, so each coefficient is a nonzero integer of absolute value at most $d$. Evaluating at the chosen word for zero also bounds the constant. This argument includes the case of fewer than $`2^r`$ distinct required values.

Fix $`M\ge1`$ at least the maximum oscillation (maximum minus minimum) of any one allowed payload or closing reading on **each** of $Q$ and $R$, over all retained coordinate choices pulled back to the original space. These are finite lists on compact polytopes. Earlier exposures and their multipliers are unrestricted and do not enter $M$. The cost model permits this scale.

## 2. Two free pair coordinates suffice

Let $i$ be a data label where two sibling masks differ. Let $u,v$ denote two distinct bits of the current register, with respective coefficients $`b_u,b_v`$. The needed directions are $`E_{uv}`$ and $`E_{ui}`$. For arbitrary pins to constants these are in the initial target direction space. Alternate the four words toggling just the two free bits of either pair. This isolates that pair, even with other variables pinned to one. Thus **every** price producing the initial face ties all four signed and scaled versions of these two axes at zero. Previous register stages ignore $u$, so they preserve those ties as well.

Put $`S=1+\sum_{i\in A}x_i-U`$ with $U$ the current register reading. At any payload step the price is $`F=S(S-1)/2+(1-S)y`$. Its two pair coefficients in bit coordinates are $`b_u b_v`$ and $`-b_u{\bf1}_{i\in A}`$. In signed coordinates they are divided by four, up to the fixed sign changes. The closing price $`G=(S-1)^2`$ doubles both coefficients. Select one sign on each of the two atoms, using the smaller scale on the register pair, to get the following scores at every payload.

```math
 |b_u b_v|,\qquad 2n|b_u|{\bf1}_{i\in A}.
```

Their strict order reverses between the siblings, with separation at least one in both directions. At the start price let $c$ be the sum of the current stage's payload coefficients in the cumulative price. In particular $`c\ge1`$ with the brief's unit newest coefficient. The separation is at least $c$.

In a minimizing permutation a larger score receives a smaller rank, since otherwise swapping improves. The two slots tie at all earlier stages. Every permutation minimizing on the end branch at its first payload therefore has the **wrong** order at the start. End terminal minimizers remain on that first face by the successive-minimum requirement. Exchanging the two ranks at a terminal permutation saves at least $`Mc`$ at the start, while preserving the initial exposure and the shared prefix. Mixtures give the same lower bound for every terminal point, since every permutation in a representation of a minimizer with positive weight must minimize. This holds for a projected image too.

For an end column fix **one** decomposition into old and added components. Every component of a winning sum wins the corresponding price. The old end component and an old starting optimizer tie on the shared prefix, and the remaining oscillation on the old body is at most $`Mc`$. Thus on every selected diagonal the added loss covers at least half the total. On the whole table the added losses form a sum of $L$ nonnegative products by applying duality to a single permutahedron lift, using one lift of each component across all prices. This is an intrinsic certificate even after replacement. No physical row identification between old and new lifts is used.

The [domination and addition rules](addition.md) now give $`P\le 2L`$ for (3) and $`E\le 4L`$ for (2). This covers arbitrary mixed choices of paths, sizes, orders, legal weights and optimizers. A selected comparison can use any of its distinguishing labels and either order. The actual numerical products still apply to crosses between comparisons for which different labels did the work.

**Physical split.** In the direct product presentation, take supporting multipliers on each factor. At any genuine switch the retained positive payment is at most one by the disjoint probe identity. It is covered by the added negative payments alone, of sum at least $`Mc\ge1`$. Splitting proportionally to those payments on each diagonal is one simultaneous legal choice on at most $L$ positions, retaining every original positive witness. It does not preclude a different split using many old rows. An arbitrary replacement has the same numerical ceiling, but need not offer those particular physical recipients.

**Adverse pin from REGISTER.** In ordinary bit coordinates, minimize $`x_s(1+x_u+2x_v+3x_i)`$ for a spare $s$. This exposes precisely $`x_s=0`$. For the dense perturbation $`\pm E_{ui}+\delta\sum_{j\ne u}\eta_j E_{uj}`$ on bit pairs it has score $`\delta\eta_s`$, nonzero when both factors are nonzero. Thus that segment can be fixed before a single payload. Both free signed pair axes above have zero score, including after complements. The same distinction holds for a generic pin by the four-word argument. The [replay](faces.py) checks this particular exposing price.

## 3. Changes to the pair

[Ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) first gives $`(Q+R,2R)`$ before adding $Z$, at total cost at most $`a+2b+2L`$. Choose $M$ using these padded bodies in that order. Padding **after** the addition gives $`(Q+R+2Z,2R+2Z)`$. One can pay $`a+2b+3L`$ by the direct operation, or use scaling on the two copies of $Z$ to pay $`a+2b+2L`$.

More generally let the new negative body be $`\lambda Q^*+\mu R^*`$ with $`\lambda,\mu\ge0`$ and $`\lambda+\mu\gt0`$. Both comparison bounds in section 2 scale by $`\lambda+\mu`$ and the same $L$ works. This includes iterated ordinary padding. For example when $`\lambda\ge1`$, the positive body is $`(\lambda-1)Q+(\mu+1)R+(\lambda+\mu)Z`$, giving a total product budget at most $`2a+2b+2L`$. In other cases account separately for any required copy of $`C_n`$. A conic identity alone gives no cheap positive lift.

An arbitrary extra common body of lift size $h$ **afterwards** can raise each ceiling by at most $h$, regardless of scale, by (4) in [the addition lemma](addition.md). The product construction spends $`2h`$ in the two lifts. Before choosing $M$ one can instead include any fixed earlier additions in the old bodies. This includes the [separated histories construction](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-113034-separated.md) at `55c00c3a1a8808b606add2e417e9718e2b0c3c2f`. There the conclusion needs a particular choice of positive representatives producing actual large switches in the selector experiment. The present ceiling concerns every permitted choice in the register experiment, conditional only on using legal diagonals. It gives no uniform cap on total switch demand.

The [reviewed baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) makes the first stress a constant-factor change on any input. It can cross the strict $`n^3`$ cap. If the budget $`a+2b+2L`$ crosses, then $`a+b\gt(n^3-2L)/2`$. Every hypothetical $`O(D\log D)`$ sequence stays inside eventually. On such a sequence no optimized choice in section 1 can give a win through (2) or (3). Conversely this argument supplies no such sequence. An extra cost $h$ above benchmark order must remain in any substitution using the $`4L+h`$ ceiling.

## 4. How much can a new exposed face erase?

Consider **any** common initial exposure with target face $F$ and any affine map with linear part $T$ taking that face onto $`C_k`$. Use the linear part on the added face. This includes successive common exposures and projections, by pulling back all prices and taking a sufficiently separated positive combination on finitely many vertices of the relevant bodies. Let $`D_k=k(k+1)/2`$.

There exists a set $J$ of at most $`O(4^{n-k})`$ sign labels such that **every edge avoiding** $J$ belongs, as a coordinate direction, to the direction space of $F$. To see this, choose a price exposing exactly $F$ that is nonzero on every axis outside its direction space. In the annihilator of the face differences, prices exposing exactly $F$ are relatively open by the strict inequalities at the remaining vertices. Avoid finitely many proper hyperplanes there.

Evaluate this price on independent uniform signs on **all** $`n+1`$ labels, including the reference. Global reversal makes the resulting cut uniform on the $`2^n`$ words. The atom at the minimum has probability at least $`2^{k-n}`$, because each vertex of the image needs a distinct preimage vertex. A matching of size $m$ in the graph of nonzero edge coefficients gives robust dependence on at least $m$ signs. Fixing any $`m-1`$ signs leaves an untouched nonzero quadratic coefficient, which rules out a constant on that subcube by the four-word difference. Thus [Kwan and Sauermann, Theorem 1.1](https://doi.org/10.1112/S0010437X25102789) gives $`2^{k-n}\le C/\sqrt m`$ for $`m\ge1`$. Take the endpoints of a maximal matching as $J$, empty for an empty graph. All other edges have zero coefficient, as required. The published theorem for real degree-at-most-two polynomials of independent Rademacher variables is an external input here. Its hypothesis is resistance to **every** fixing of fewer than $m$ variables. It bounds the largest point mass by $`C/\sqrt m`$ for an absolute constant $C$ (Compositio Mathematica 161, December 2025 issue, online 30 March 2026).

For the **actual** exposure, each such surviving axis is tied at zero regardless of the generic auxiliary price used in the proof. Its opposite signed slots may be exchanged within the minimizing face, so the corresponding axis is also in the direction space of the exposed face of $Z$. Since $T$ has rank at least $`D_k`$ and there are at most $`n|J|`$ incident edges, this proves

```math
 \dim T(F_Z)\ \ge\ D_k-O(n\,4^{n-k}).                            \qquad (5)
```

In particular, collapse to a point for $`k=\Theta(n)`$ needs $`n-k\ge\tfrac12\log_2 n-O(1)`$. Large dimension alone does not ensure the two required directions after an arbitrary affine map.

For a **signed principal projection** (read the edges on a chosen label subset with possible sign changes), the result is more specific. The ceiling applies to every switch changing any data label outside $J$ when the register has at least two bits outside $J$. Thus any super-benchmark certificate must already beat the benchmark on the exceptional sublist, by the index partition rule in [the addition lemma](addition.md). For disjoint registers on one layout, at most $`|J|/(r-1)`$ stages can lack two such bits. It is possible to concentrate comparisons on exceptions. No bound on their score follows just from their number of labels.

## 5. An explicit price that removes all of it

Here is a special case of [the digit method](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/digits.md) at `0c5da0c71362eec19e213e61e3cb8b878e68005f`. Set $`b_0=\lceil\log_2(n+1)\rceil`$, $`k=n-b_0`$, $`H=2^{b_0}-1`$. Use the last bits for the ordinary binary Hamming weight of the first $k$. In sign coordinates this is $`u\cdot z=0`$ with

```math
 u=(k-H,\underbrace{-1,\ldots,-1}_{k},1,2,\ldots,2^{b_0-1}),
 \quad B=64n(H+1)+1,\quad v_j=B^j,\quad m=B\sum_{j=0}^n v_j .
```

Minimize the following quadratic, dropping diagonal constants to make an edge price.

```math
                m(u\cdot z)^2+(u\cdot z)(v\cdot z).                 \qquad (6)
```

Integrality gives exactly the required zero words and a strict gap elsewhere. They project to the whole $`C_k`$ with their own unique completions. Every entry of $u$ is nonzero. On an atom $`s E_{ij}`$ the price is $`2m s u_i u_j+s(u_i v_j+u_j v_i)`$. The second part has absolute value less than $`m/2`$. Its value is distinct for every atom, because the two nonzero digits occupy exactly positions $i,j$ and even a difference has integer digits of magnitude less than $B$. Reduce successive digits modulo $B$. Thus the atom scores are all distinct and the minimizing permutation is unique. The entire addition becomes a point on this face. This applies also to the earlier ordered-pair segments of the [opening comparison](../../reports/2026-12-31-125734-startup.md) with a suitable generic refinement. In signed coordinates their directions are supported on stars. No nonzero symmetric displacement $X$ of zero diagonal on a forest satisfies $`Xu=0`$, by looking at a leaf. Every difference of target face vertices satisfies that equation.

For simultaneous removal of any other **polynomial list** of specified directions, including all pairwise atom differences from the earlier separated histories, one can instead use the digit method with weights on the first $k$ bits. For $N$ directions take weights independently in $`\{1,\ldots,N+1\}`$, allowing $`\lceil\log_2(n(N+1)+1)\rceil`$ last bits. In $u$ replace the first coefficient by the sum of the weights minus $H$ and the $k$ negative entries by the negated weights, updating $H$ for this bit count. If a direction $X$ has nonzero principal image on the retained labels including zero, then $`X(e_0-e_i)\ne0`$ for some retained nonreference $i$. Otherwise the principal columns agree on the retained coordinates and the zero diagonal forces the principal block to vanish. Conditioning on the other weights leaves at most one value making $`Xu=0`$. A union bound and generic refinement in the annihilator eliminate every listed direction of nonzero principal image. For a permutahedron image, permutations in the winning face differ by swaps within ties. All such swaps now project to zero.

This removes prescribed additions, without charging any new inequalities. It says nothing about the residual loss on an arbitrary old $Q$. In particular ordinary padding still contributes a complete $`C_k`$ summand. It also does not claim the stated loss of bits for removing only **some** comparisons.

## 6. Checks and scope

[Exact replay](faces.py) evaluates 1,280 signed comparisons by summing over the four-bit cube, checks minimizing rank swaps including ties, tests (6) on 32,752 words and checks that all atom scores differ at additional sizes through 95. Run `python3 -B faces.py` here. Geometry, the generic selection and the resource comparison are hand proofs. [Addition.lean](Addition.lean) covers the two addition inequalities only. No independent verdict or priority finding.

The ordinary bank sign idea was reported independently by REGISTER and ENERGY on fixed layouts and by CYCLE and RED on ordered pairs, as recorded in the [opening decision](../../reports/2026-12-31-125734-startup.md) at `4cf6c05e99da0178d6dfac0bd390e278762c5b1b`. The closest earlier swap tests are [SYNTH](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-common/calibrated.md) at `74a5b3913114bea09d8010bd6587f53b22536986` and [REPLACE](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-erasures/erasures.md) at `702acb6e8d440820c25cbbf248e3b0bd88aec5ad` for selector prices. Here the two signed pair coordinates, the exception set and the cost of removing all the directions address different choices of register encoding.

# How many walls can a moving space of slopes supply?

**Supervisor candidate for [signed reuse](../../../../../OBLIGATIONS.md).** The obstruction for [one final layer](shared-layer.md) persists through arbitrarily many later layers under a dimension restriction. The allowed linear space of directions can move with the earlier comparisons. Inside it the coefficients may change arbitrarily with the price. The number of formal branches and the number of different coefficient vectors play no role.

Write $`D_j=1+j(j+1)/2`$. For all sufficiently large $n$ there is an initial graph of $`O(n^4)`$ physical gates on $`3n`$ bits with a specified open missed patch for each of $`2^n`$ labels. Any $n$ of these patches can share one new comparison. Yet if on all these patches the new witnesses use a list of moving spaces of dimension at most $`D_\ell`$, where $`12\log_2 n\le\ell\le n`$, the list needs

```math
                            (1-o(1))2^{n-\ell}                         \qquad (1)
```

entries. The constant is sharp for the **number of spaces**. When there is one space per later maximum this bounds physical cost as well. The precise definition below permits the dimension bound to be tested at the patch where the space is used.

There are two distinct limitations. The short initial graph can have other missed patches. A larger one makes the local agreement hold on **all** its missed patches. Also, a single unrestricted comparison may have a space of dimension $`D_n`$ after accounting for earlier choices. At that endpoint (1) costs just one space. This does not exclude polynomial exact coverage.

## Price coordinates and what moves

Use the [exact model](../../../SPRINT.md). A word has singleton and distinct pair indicators $`p(x)`$, normal $`H_x=(1,-p(x))`$ and gap $`h_x(w)=H_x\cdot w`$. At all real prices $`w=(a,y)`$ with one zero gap and all others positive, except the proper within-wire vertex cuts, some maximum must expose a nonpoint face. Inputs are the raw coordinates and zero. Charge every physical binary addition and maximum once, including discarded wires and allowing repeated inputs, arbitrary sharing and depth. There is no output.

Take $n$ core bits and $2n$ spare bits. Use the labels $`X=(x,0^{2n})`$ and project slopes onto height and the core singles and pairs. Thus $`H_X`$ projects to $`H_x`$. Attach a binary vector $`z_x`$ of length $`m=\binom{2n}2`$ to each core label. On its marked patch every wire in the initial graph has a point face. Each projected slope there is an affine function of $`z_x`$ with fixed coefficients.

A moving space has the form

```math
                  E(z)=\mathrm{im}\left(A_0+\sum_{j=1}^m z_j A_j\right)
                        \subseteq\mathbb R^{D_n}.                      \qquad (2)
```

The matrices are arbitrary real matrices of the same shape. They are common across labels and may be chosen **after** all $`z_x`$ and the graph are known. A list entry is $`(E,q)`$ with $`0\le q\le D_n`$ and can be used where $`\dim E(z_x)\le q`$. At each marked label it suffices that one genuine crossing with point children have its projected input-gap slope in one usable entry. The earliest nonpoint comparison has point children. At a generic price its slope difference is a nonzero multiple of $`H_X`$, so the selected entry must contain $`H_x`$. Finite extra cuts of a proposed continuation cannot remove a relative open patch.

Here is one way the spaces arise. Write the inputs to the later graph in formal coordinates for raw prices and initial maximum values, expanding all additions. Resolving a later comparison selects an arm. If the formal input-gap rows at a given comparison on the desired branches lie in one fixed subspace, the initial slope map takes a basis to the columns in (2). Only the dimension of the image at the assigned labels matters. In particular one may always use a space of dimension at most **one plus the number of distinct earlier maximum ancestors in the later graph**. Write each maximum of $u,v$ as $`v+[u-v]_+`$ with $`[t]_+=\max(0,t)`$. Expand each later gap in the formal coordinates and the preceding positive parts. In a resolution each positive part contributes either zero or its own gap. Induction puts every resulting row in the span of the fixed formal parts of this comparison and its later-graph ancestors. Sharing or cancellation does not require duplicate columns.

The distinction from one fixed space in raw coordinates matters. Already one column in (2) may spread over many directions. For example, if the vectors contained all singleton and pair bits of the label, one affine column could read $`H_x`$ directly. We must choose the assignment to avoid such alignments simultaneously.

## Rank capacity at a fixed vector

Define $`F(0)=0`$. For $`1\le q\le D_n`$ write $`q=D_j+v`$ with $`0\le v\le j`$ and set

```math
             F(q)=2^j+\begin{cases}0&v=0,\\[0pt] 2^{v-1}&v\ge1.\end{cases}
```

A fixed $q$-dimensional space contains at most $F(q)$ normals. This is the prior [Boolean rank bound](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/identified-inputs/ties.md). The height coordinate accounts for the one-unit shift from affine dimension.

For clarity, greedily retain independent squarefree monomial columns on the labels in increasing degree and then lexicographic order. Rejection persists under adjoining a variable. Multiply the earlier expansion by the variable and reduce repeated powers, which either lowers degree or preserves the strict equal-degree ordering. The retained sets are downward closed and their number is the number of labels because the point indicators are in the span. Up through degree two there are at most $q$ retained sets. Thus all retained sets are cliques, including the empty one, in a graph with vertex count plus edge count at most $`q-1`$.

For the clique bound use induction on that budget. At most $j$ vertices suffice for the easy case. Otherwise a minimum degree $a$ is at most $`j-1`$, by counting edges. Removing such a vertex loses at most $`2^a`$ cliques and saves $`a+1`$ units. The difference $`F(q)-F(q-a-1)`$ is at least $`2^a`$. If $`v\ge a+1`$ this follows within the same block. Otherwise the new index is $`j-1`$ with remainder $`j+v-a-1`$. When $`a=j-1`$ the remainder is unchanged, and for $`a\le j-2`$ the difference is at least $`2^{j-2}`$. This proves the bound.

## One choice works for every moving space

Let $`T=n^{10}`$. Draw the vectors $`z_x`$ uniformly on the binary $m$-cube, jointly independent on every set of at most $T$ distinct labels. Fully independent choices suffice. For any fixed $E,q$ let $`r(z)=\dim E(z)`$ and define

```math
 \begin{aligned}
    U(E,q)&=2^{-m}\sum_{z:r(z)\le q} F(r(z)),\\[0pt]
    N(E,q)&=\#\{x:r(z_x)\le q,\ H_x\in E(z_x)\}.
 \end{aligned}
```

With probability tending to one, simultaneously over (2) and all $q$,

```math
                   N(E,q)\le (1+1/n) U(E,q)+T .                       \qquad (3)
```

**Tail for a fixed pattern.** The mean $`\mu`$ of $N$ is at most $U$ by averaging first over a common $z$ and using the fixed-space bound. For the $T$-th falling factorial of $N$, expand into ordered products of distinct hit indicators. Their expectations factor. Dropping the distinctness restriction on the resulting products of probabilities bounds the sum by $`\mu^T`$. For $`N\ge a+T`$ with $`a\ge0`$ the factorial is at least $`a^T`$. Taking $`a=(1+1/n)U`$ therefore bounds the failure probability by $`(1+1/n)^{-T}`$. Zero mean has no failures.

**Number of patterns.** Arbitrarily wide matrices can be reduced to $`D_n`$ columns by a common right multiplication. For each fixed $z$, retaining its rank is the nonvanishing of some minor as a polynomial of the multiplier, achievable by selecting enough independent columns. Avoid the finitely many zero sets over all binary vectors. This preserves the image at every $z$, including those never sampled.

For the reduced matrix take all minors, also after adjoining a column $`H_x`$, for every $x$ and **every possible** $z$. The zero pattern determines all ranks and membership tests before sampling. There are $`L=2^{O(n^2)}`$ minors of degree at most $`D_n`$ in $`P=(m+1)D_n^2=O(n^6)`$ parameters. The [polynomial zero-pattern argument](../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-170002-conditional-masks.md) gives at most $`(1+LD_n)^P=2^{O(n^8)}`$ patterns. Indeed take the product over each realized set of nonzero indices. Evaluation at one representative per set gives a triangular matrix with nonzero diagonal in increasing size order. These products are independent and have individual degree at most $`LD_n`$. The bound follows by counting monomials. Including all dimension thresholds, the union bound succeeds since $`(1+1/n)^{-T}=2^{-\Omega(n^9)}`$. This proves (3).

We also want every at most $n$ vectors $`(1,z_x)`$ for distinct labels to be independent. In a list of $i$ such labels with $`i\le n`$, the probability of the last vector being in the span of its predecessors is at most $`2^{i-1-m}`$. A space of dimension $d$ has an injective projection onto $d$ coordinates and so contains at most $`2^d`$ binary points. The sum over lengths of $`2^{ni+i-1-m}`$ tends to zero. Fix one assignment with both properties. The quantifier in (3) allows all adaptive choices of the list and of which witness to credit. The resulting graph has no probabilistic error.

## Putting the vectors on actual walls

Use the $m$ spare pair prices $`U_j`$. For each $j$ put in the positive parts of $`U_j`$ and of $`U_j+w_i`$ for each of the $`D_n`$ raw core prices $`w_i`$ including height. This uses $`m(1+2D_n)`$ physical gates. For label $X$ choose a patch on which all the forms in group $j$ have sign given by bit $`(z_x)_j`$, positive for one. These patches exist simultaneously for the same graph. At the price for $x$ take core singles $`2x_i-1`$, core pairs and mixed pairs zero, height $`|x|`$, and spare pairs $`\pm 2(n+1)`$ with the indicated signs. Set all spare singletons below $`-2(m+1)(n+1)`$. The core gaps are Hamming distances and adding any spare position gives strict loss. One spare singleton can instead be set to $`-\epsilon`$ with arbitrarily small $`\epsilon\gt0`$ while keeping the others sufficiently negative. This gives arbitrarily small positive normalized margins. Strict conditions persist relatively openly. All initial comparisons are strict there. Their projected slopes are affine in $`z_x`$.

The difference $`[U_j+w_i]_+-[U_j]_+`$ has slope $`(z_x)_j`$ times the corresponding raw coordinate vector. The independence property gives simultaneous rational affine interpolation of $`H_x`$ on any at most $n$ chosen labels. A single comparison of two shared sums realizes the full normals $`H_X`$ there after clearing denominators. The spare components of the differences vanish. Minors of the at most $n$ binary rows suffice to clear denominators at polynomial bit cost, so a polynomial number of additions suffices as well.

For the larger variant, apply the extra tests of [the one-layer construction](shared-layer.md#small-groups-can-all-pass-while-the-common-layer-is-exponential). Each label with a nonzero spare bit has a raw gap comparison. For each core label and each initial form $f$ in group $j$ use the signed positive part of $`-h_X-[\sigma f]_+`$ with $`\sigma=2(z_x)_j-1`$. Since $`[-f]_+=[f]_+-f`$, each test needs one more maximum and sums. On the simple $X$ wall a wrong strict sign turns its penalty off and supplies that wall, while a zero form already bends. The remaining patches of that label have precisely the desired signs. On all of them the extra signed positive parts are zero on an ambient neighborhood. Each physical maximum implementing one equals its subtracted input there, a fixed earlier sum, so its projected slope remains affine in $`z_x`$. The added cost is $`O(2^{3n}n^2+2^n n^4)`$. Only this larger variant asserts local agreement on all missed patches.

## Consequences for shared adaptive comparisons

For any credited list $`(E_i,q_i)`$, summing (3) gives the simultaneous constraint

```math
   2^n\le\sum_i\big((1+1/n)U(E_i,q_i)+T\big)
       \le\sum_i\big((1+1/n)F(q_i)+T\big).                          \qquad(4)
```

This also holds with weights multiplying the summands if the usable entries containing the normal have total weight at least one at every label.

* With $`q_i=D_\ell`$ the denominator for the list bound is $`(1+1/n)2^\ell+n^{10}`$, proving (1). For $`\ell=1`$ or even $`q_i=1`$ this still forces $`2^n/\mathrm{poly}(n)`$ entries. Integer rounding is understood.
* Fixing $`n-\ell`$ bits gives a constant space spanned by the normals of its $`2^\ell`$ extensions. Its dimension is exactly $`D_\ell`$ by restriction and the empty, singleton and pair evaluations. Over all fixings these $`2^{n-\ell}`$ constant spaces attain the leading list count. Raw comparisons for every full label realize a continuation using those spaces on the marked patches. This pays $`2^{3n}`$ maxima and $`O(2^{3n}n^2)`$ additions. List sharpness does not show that many maxima are necessary.
* For any list of at most $`n^c`$ spaces, set $`\ell=n-\lceil(c+2)\log_2 n\rceil`$. Only $`O(2^n/n^2)+n^{c+10}`$ labels have even one possible alignment at local dimension at most $`D_\ell`$. If the entries come one per later maximum from the ancestor construction, then on almost every label **every possible first crossing** needs at least $`D_\ell`$ distinct earlier maxima in the later graph. Indeed a smaller ancestor set puts its gap in a moving space of dimension at most $`D_\ell`$. This remains true with multiple candidate crossings. We cannot add those ancestor charges across labels.
* With $h$ additional maxima, suppose for each of them a choice among at most $`2^a`$ spaces of dimension at most $`D_\ell`$ suffices. For instance one can first condition on $a$ earlier binary comparison choices if the remaining branches admit that bound. Then $`h2^a\ge (1-o(1))2^{n-\ell}`$ in the range of (1). All other dependencies and all changes of coefficient inside a space are free in this test.

## Checks and boundaries

Compared the published record at `f044ec8afd9d722cf8995f0aa3e4a94c510ad43e`. The fixed-space Hilbert bound and polynomial pattern count are prior, as credited above. The [adjacent-edge bound](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/adjacent.md) uses high rank of a fixed ancestral span. [BUILD](../tickets/ac-build/repairs.md) controls a fixed number of stages with low-dimensional directions after earlier choices freeze. Here the initial choices can be different for every label, all $`2^n`$ labels are used, and the new incidence test charges moving spaces with unrestricted changes of coefficients. It permits arbitrary depth within the stated list condition. The proof of (3) needs only uniform joint independence through $T$ labels, separately from realization of the price patches.

This is an adverse geometric control. Approximation cannot replace the generic contacts. Exact subtraction does not bound the moving dimensions, and all changes elsewhere, including irrelevant breaks, count physically. Replacing the initial graph, or allowing even one space of unrestricted dimension, escapes the exponential list estimate. No superpolynomial bound for $L$ or class consequence follows. Independent review and priority are open.

[MovingSpaces.lean](MovingSpaces.lean) checks the finite moment argument from joint product identities, including the distinct-index expansion and the tail bound before the union over minors. Five Lean 4.19 axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. [Integer checks](moving_spaces.py) confirm the exact capacity for each rank over all 65,536 four-bit label subsets. A second test uses two moving columns $`H_{(z,0,0)}, H_{(z,1,0)}`$ with a one-bit vector $z$ independently assigned at each of eight labels. It uses the [two-comparison fold](../tickets/ac-escape-pruned-rank/pruned-rank.md#a-fixed-graph-with-small-supports-in-each-branch) on their two gap values $r,s$, namely $`4(r+s)-|r-3s|-|s-3r|`$, followed by a test against zero. Weighted Hamming gaps give 2,048 local visits with the required gradient at each hit. The hit histogram over all 256 assignments is $`(16,64,96,64,16)`$ for counts zero through four. The mean is two and all eight factorial moments and the indicated integer tail comparisons pass. The general geometry, incidence count and asymptotics are written proofs.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/moving_spaces.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/MovingSpaces.lean")
```

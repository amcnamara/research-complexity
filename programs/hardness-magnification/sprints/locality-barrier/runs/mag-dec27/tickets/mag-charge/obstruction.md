# A linear circuit can accept the whole supply of probes

Fix the [exact paid De Morgan slice and the two comparisons](charge.md#destination-and-two-benchmarks). Write $`N=2^n`$ and let $`Y_n`$ be the set of tables with inner size at most $`n^2`$. Here is an obstruction to improving an **outer** gate lower bound by retaining only certain required acceptances. It applies even with rejection of every table outside $`Y_n`$.

## Statement

Use binary address coordinates and arithmetic over $`\mathbb F_2`$. Fix $`0\lt\epsilon\lt1`$ and put $`p=\lfloor(1-\epsilon)n\log_2 n\rfloor`$. Let $K\ge2$ and $r\ge0$ be integers. Let $V$ be the sum of the space of all quadratics (including lower degrees) and the space of all tables from the field sampler of [Thistlethwaite v3, Theorem 3.3](https://zenodo.org/records/25138478/files/unrestricted_gap_mcsp_beyond_2N_v3.pdf#page=6) of order $K$. Include the entire population before sampling. Define $`P_{K,r}`$ by the following choices.

1. Choose one $g\in V$ and a linear map $L$ on address bits of rank at most $r$.
2. On each fiber of $L$ independently, either keep $g$ unchanged or replace it by an arbitrary polynomial of degree at most two on that fiber. Each of these quadratics may differ. This includes arbitrary constant overwrites.
3. Change up to $p$ arbitrary table entries. The locations and values need not be supplied to the outer circuit.

**Claim.** Put $`D=\max(2,K-1)+r`$. For all sufficiently large $n$, there is a single nonuniform deterministic De Morgan DAG with acceptance set $S$ such that

```math
P_{K,r}\subseteq S\subsetneq Y_n,\qquad
\mathrm{size}\le (4D+22)N+2^{o(n)}.
\qquad (1)
```

The bound holds uniformly for $`K\le\lfloor\log_2 n\rfloor`$ and $`r\le\lfloor(\log_2\log_2 n)/2\rfloor`$. For fixed parameters the second term can be replaced by a polynomial in $n$. One may use the largest allowed parameters for a single family of size $`O(N\log n)`$ covering **every fixed choice eventually**. The constant in the fixed-parameter linear bound can be large.

The outer circuit accepts an intermediate set. No claim of exact membership in $`P_{K,r}`$ or in MCSP is needed. A lower-bound argument valid for every circuit accepting those probes and rejecting all genuine NOs cannot prove a superlinear bound at fixed parameters. In particular, the stronger growth required by the [cost obligation](../../../../../../OBLIGATIONS.md) and the class premise cannot follow from those requirements alone.

## How the papers fit

* [Artsemyeu v2, Lemma 4 and Theorem 6](https://hexagonmath.org/pdf/2612.02342v2#page=4) require acceptance of rank-one quadratic tables. All are in $V$.
* Fix the parameters for any one slope in [Thistlethwaite v3, Proposition 3.4 and Theorem 7.5](https://zenodo.org/records/25138478/files/unrestricted_gap_mcsp_beyond_2N_v3.pdf#page=8). Its mask pins where $h$ affine forms are all one and supplies the bit of another affine form (Definition 3.1). For a sequence of at most $d$ masks, use all their linear parts as rows of $L$. This costs rank at most $`d(h+1)`$. Every fiber is either untouched or assigned a constant by the first applicable mask. Thus (1) covers **all** such masks, including choices outside the empirical list, in any order, with overlaps. The selector never gets their names. Larger $K$ include smaller populations by zero padding.
* The bounded-degree observation is prior work. See [the v3 archive](https://zenodo.org/records/25138478/files/unrestricted-gap-mcsp-beyond-2n-v3.zip), `paper/corollaries_and_implications.pdf`, December 8, 2026, sections 2–4, and `PnpResearch/ReedMuller.lean`, `menu_degree`. The companion note transfers a linear **lower** bound to several other predicates including distance to Reed–Muller. Its order and radius differ from (1). The additional step here is a small accepting circuit with its entire accepted set inside the square threshold. The probabilistic comparison in the main paper's §9 permits false positives outside the fixed list. Here all original NOs are rejected deterministically.

The field power with exponent $j$ in the sampler is a product of $j$ copies of the binary address embedded linearly in the field. Multiplication is bilinear and coefficient extraction linear. Thus its Boolean degree is at most $j\le K-1$. The sampler is the linear span of the columns in Theorem 3.3, using arbitrary subsets. In the archive see `KaratsubaSampler.lean`, `polyCols`, `sampler`, `assignmentIndex_testBit` and `sampler_hasCircuitSize`. For a map of rank $t$, the indicator of any fiber has degree at most $t$ by using $t$ independent rows. A quadratic in local fiber coordinates extends to a quadratic on the ambient space by extending the affine coordinates. Multiply the choice on each fiber by its indicator and add over fibers. Therefore every center before the edits in step 3 has degree at most $D$.

## Finding a split without knowing the masks

**Flat subspace lemma.** Let $f$ on $m$ bits be nonconstant of degree at most $D$. Suppose it is constant on one coset of a subspace $W$ of codimension $t$. Among fewer than $D$ successive differences in directions of weight at most $t+1$, there is a sequence (possibly empty) giving a nonconstant affine function whose linear part vanishes on $W$.

For $`\Delta_v f(x)=f(x)+f(x+v)`$, a difference of a nonconstant polynomial drops degree by at least one because the top terms cancel. A basis of $W$ can be chosen with vectors of weight at most $t+1$ by solving $t$ independent equations with one free coordinate at a time. While the current function changes under a basis translation, take that difference. It is nonzero somewhere and zero on the same coset, so it stays nonconstant. Eventually the current function is invariant under $W$. If a unit-coordinate difference is nonconstant, take it. This keeps invariance since translations commute. When every coordinate difference is constant the function is affine, as one sees by changing coordinates successively from zero. Nonconstancy prevents taking $D$ differences. The resulting nonzero linear part annihilates $W$, proving the lemma.

**Degree drop on a fiber suffices.** In fact, let $`q=\deg f\ge1`$. It suffices that on one coset of $W$ the degree drops below $q$. Exactly $q-1$ differences from the same direction list can then expose an annihilating form.

Let $E$ be the union of the sparse basis of $W$ with the coordinate basis. A sequence of $q$ directions in $E$ gives a nonzero difference, using the coordinates of a top monomial. Every difference of order $q$ is constant. One using only the sparse basis of $W$ vanishes on the specified coset by the degree drop, hence everywhere. Among nonzero sequences of length $q$ maximize the number of directions in $W$. At least one lies outside $W$. Move it last since differences commute. The first $q-1$ differences give an affine function, nonconstant by the final difference. Replacing the final direction by any basis vector of $W$ must give zero by maximality. This proves the assertion without finding the hidden basis. Enumerating all short sequences of sparse directions includes the successful one.

For related prior work see [Zhang, arXiv 2611.03452v1, November 2, 2026, Lemmas 2.7–2.8](https://arxiv.org/pdf/2611.03452v1#page=10), which gives the top differences and degree reduction criterion and attributes the latter to [Tsang, Wong, Xie and Zhang, FOCS 2013](https://arxiv.org/abs/1304.1245). Here the point is to generate a short *list of candidates* containing a form in the annihilator of any such hidden subspace, then charge testing every branch.

The direction bound matters. $`x_1x_2x_3=(1+x_1+x_2)x_1x_3`$ is constant on $`x_1+x_2=1`$. Unit differences alone yield only single variables as nonconstant affine outcomes, missing the required form. A difference along $`(1,1,0)`$ followed by one along $`(0,0,1)`$ yields $`1+x_1+x_2`$.

Dropping even the degree reduction hypothesis can fail. With $`f=x_1x_2x_3x_4+x_1x_2x_5`$, both choices of $`x_5`$ give nonconstant leaves in the span of quadratics and $`x_1x_2x_3x_4`$. No iterated difference exposes $`x_5`$ as its affine linear part. A first difference involving either of the first two directions leaves a cubic from the quartic term, and other first differences have no $`x_5`$ term. After two differences along $u,v$ the coefficient of $`x_5`$ equals that of $`x_3x_4`$, namely $`u_1v_2+u_2v_1`$. Further differences remove $`x_5`$. This rules out the direct extension of this lemma to arbitrary switches between nonconstant leaves.

## A test on the coefficients

On a proposed degree-$`D`$ center, work in its vector of square-free coefficients. At a node with affine embedding $`J:\mathbb F_2^m\to\mathbb F_2^n`$, use local coordinates for the restricted polynomial $f$. The root has $J$ equal to the identity.

* Accept at the node if $`f\in V|_J=\{g\circ J:g\in V\}`$. This is membership in a linear span. At depth $r$ use this test alone.
* Otherwise form **all** sequences from the lemma with the weight bound $r+1$. For each affine nonconstant outcome, branch on its linear part, using an affine parametrization for each of the two hyperplanes. Accept if some choice has both children accepting. Choices and both children are priced in the DAG.

For completeness take a center from steps 1–2. If the span test fails, $f$ has degree at least three because all quadratics on the current domain extend to members of $V$. Some fiber of $`L\circ J`$ must be replaced, since otherwise $`g\circ J`$ works. On that fiber the degree is at most two. Write $W$ for the kernel of the linear part of $`L\circ J`$. The degree drop gives a nonzero form in its annihilator, hence in the row span of that linear part. On either child the hidden rank drops by one, since the hyperplane direction contains $W$ and has one less dimension. The same keep-or-replace rule persists. At rank zero the span test must pass. This proves acceptance by induction.

For soundness on **arbitrary** coefficient vectors, every pass selects a tree of depth at most $r$. Every leaf agrees on its entire affine domain with some member of $V$. The tree and members may depend on the candidate center. The inner size estimate below charges the whole tree even if its leaves use different members. No consistency of their extensions outside the leaves is required.

**Cost of testing.** Let $`M=\sum_{j=0}^{D}\binom nj`$ (omit terms with $j\gt n$). A degree-$`D`$ function is determined by its values on inputs of weight at most $D$. The coefficient indexed by $T$ is the sum modulo two of the values at the indicator vectors of all subsets of $T$, by cancellation in the Boolean lattice. Thus affine restriction and differencing, even for a variable embedding, have circuits of size polynomial in $n,M$ by evaluation and interpolation. A nonzero linear form allows any nonzero pivot to parametrize its two slices. Trying all $n$ pivot positions and guarding them by their coefficients suffices. The leaf test uses the restricted coefficient columns of a hardwired basis for $V$ and the candidate column. Comparing rank with and without that column takes polynomially many gates by ordinary elimination with conditional row operations. All dimensions, including dependent columns, are bounded by $M$ at the root. XOR and selection cost a constant number of paid gates.

There are at most $`(n+1)^{(r+1)D}`$ sequences by padding directions (omit zero directions and use zero as terminator). Counting every choice, pivot and child at every level gives an upper bound

```math
\mathrm{poly}(n,M,D,r)\,
\left(1+2n(n+1)^{(r+1)D}\right)^{r+1}.
```

This is polynomial for fixed $K,r$ and $`2^{o(n)}`$ throughout (1). This estimate concerns a small coefficient vector. Recomputing an $N$-entry table separately for each branch would lose the result.

## One shared evaluation on the full input

For sufficiently large $n$ there are $2p+1$ pairwise disjoint radius-$`D`$ Hamming balls **of addresses**. Greedily choosing a center excludes at most $`\sum_{j\le2D}\binom nj`$ next centers, and $2p$ times this quantity is $`2^{o(n)}\lt N`$. Fix these centers in the wiring. Each ball gives a full coefficient estimate by interpolating after translation and translating back. The cost per ball is polynomial in $n,M$. Vote by strict majority separately on each coefficient. If the input is within $p$ entry changes of any degree-$`D`$ table, at most $p$ balls are touched, so **one and the same** coefficient vector is recovered in every position. The vote also costs polynomially many gates in $n,M,p$. No promise is assumed on other inputs.

Run the coefficient test on that vector. In addition, compare the **single** resulting table to the entire input, accepting only if the coefficient test passes and the disagreement count is at most $p$. Thus an arbitrary vote on a distant input cannot cause acceptance without a qualifying center. This proves the first inclusion in (1).

To evaluate a polynomial of degree at most $j$ on $m$ bits write it as $`P_0+x_m P_1`$, where the coefficient vector splits by presence of the last variable. Compute the two shorter tables once, keep the first as the first half and XOR them bitwise for the other half. Using four gates per XOR, with no gates needed to repeat a degree-zero coefficient, gives

```math
T(m,j)\le T(m-1,j)+T(m-1,j-1)+4\cdot2^{m-1}
\quad\Longrightarrow\quad
T(m,j)\le4j\,2^m.
```

The recurrence holds for positive indices, with zero cost when either index is zero. The induction uses $`4j+4(j-1)+4=8j`$. Comparing to the input costs $4N$ gates. A balanced count adds $`i`$-bit numbers at level $i$ using $`N/2^i`$ additions. A full adder uses at most nine gates. For inputs $a,b,c$, form $`u=a\oplus b`$, then $`u\oplus c`$, and OR the two already computed ANDs $`ab,uc`$ for the carry. The count costs at most $`9N\sum_{i=1}^n i/2^i\lt18N`$, plus a shared zero. The comparison to $p$ costs $O(n)$ more. Together these give the gate count in (1). Inputs, wire reuse and output selection are free. All NOTs and constants are charged.

## Why no accepted input exceeds the inner budget

Here the gates belong to a **different** DAG, witnessing one accepted table on $n$ address inputs. No witness is output by the outer circuit. For large $n$ split the address into $`b`$-bit blocks (last possibly shorter), where

```math
b=\lfloor\log_2 n-\log_2\log_2 n\rfloor,\qquad
a=\lceil n/b\rceil.
```

1. Each member of $V$ has size $`O(n^2/\log n+Kn^{\log_2 3})`$. For the quadratic part, write it as a constant plus the XOR of $`x_i\ell_i(x)`$ for linear or affine forms $`\ell_i`$. Precompute all subset parities per block, costing $`O(a2^b)`$ gates by adjoining one variable at a time. Each form now uses at most $a$ block parities and one constant, costing $O(a)$ more gates. Charge the products and final XORs as well. The field part uses the explicit $`53K\cdot3^{\mathrm{padLog}(n)}+2`$ bound of Thistlethwaite's Theorem 3.3(ii), with $`2^{\mathrm{padLog}(n)}\lt6n`$. One XOR combines the parts. This imported size bound is the external premise for covering that sampler.
2. The accepted tree has at most $`2^r`$ leaves. Use one full member of $V$ per leaf. Each internal query costs $O(n)$ gates for a linear form in the original coordinates and a selector. Indeed the parametrization at each split can drop one pivot coordinate, keeping the others as free variables. A four-gate selector uses one NOT, two ANDs and one OR. Even paying separately at every occurrence, total center cost is

```math
O\!\left(2^r(n+n^2/\log n+K n^{\log_2 3})\right)=o(n^2).
```

3. Make all literals and all block minterms once, using at most $`n+a2^{b+1}`$ gates by extending prefixes. To flag a specified set of up to $p$ addresses, AND the $a$ corresponding block minterms per address and OR the flags. This costs at most $pa+1$ gates including the empty set. Flip the center on that set by one XOR. Since $`b\sim\log_2 n`$, the edit cost is at most $`(1-\epsilon+o(1))n^2`$. Thus every accepted table has a paid witness of size at most $`n^2`$ for sufficiently large $n$.

To see strict inclusion, the monomial on the first $D+1$ variables costs $D$ ANDs. Its difference from every degree-$`D`$ center has weight at least $`2^{n-D-1}\gt p`$. Indeed fixing every variable outside this monomial preserves its nonzero coefficient. Each such fixing therefore has some disagreement. This is an explicit cheap YES missed by the circuit.

## Which restrictions survive

**A path of restrictions.** Suppose first-applicable masks have so far consumed $u\le r$ linear forms including their value forms, and arbitrary pins have fixed $v\le p$ further rows. On the free rows every projected center with rank budget $r-u$ and at most $p-v$ edits remains accepted by the restricted circuit. Extend it by prepending the masks and then making any required arbitrary overrides. Stacking the linear maps costs rank at most $r$. Each joint fiber still uses the same original base or a quadratic, since restricting a quadratic to an affine subspace cannot increase degree. Edits on surviving rows carry over, and each arbitrary override costs at most one more. For overlapping masks use the first applicable value, with later pins restricted to rows then free. This works along any such path, including adaptive choices. Reducing a budget here makes no assertion that the residual equals MCSP. Summing across paths still faces the [physical gate constraint](charge.md#an-inequality-for-concurrent-tests).

**Private raw inputs.** With at least one edit left, the required projected population contains a pair differing only on any given surviving row. In particular a mixed XOR of that row and a computed bit independent of it cannot be constant on the whole population. The private-input premise in Thistlethwaite's Proposition 7.2 gives just this independence, so its menu-constant move cannot use that gate on the enlarged population. The original descent may use its smaller list. No failure of its theorem follows.

**Limits of arbitrary pinning.** Pin any $p+1$ rows to one. The all-one completion belongs to $S$ while the all-zero free setting does not. The latter word has distance $p+1$ to zero and at least $`2^{n-D}-(p+1)\gt p`$ to every nonzero degree-$`D`$ center, by the same highest-monomial argument. Thus the worst-case pin guarantee for these projected probes is sharp for this particular circuit.

Even the actual $`Y_n`$ can lose a corner while retaining the other after $`O(n\log n)`$ such pins. Let $`v=\lceil5n\log_2 n\rceil`$. There are $`\binom Nv\ge(N/v)^v`$ supports, with log count at least $`(5-o(1))n^2\log_2 n`$. This exceeds the [description bound](charge.md#destination-and-two-benchmarks) $`B=(4+o(1))n^2\log_2 n`$. Pick a support whose indicator is outside $`Y_n`$ and pin it to one. The constant one table is still a YES. Together with the positive bound this determines the order of the worst-case guaranteed radius for projected probes. It does not determine the optimal constant for MCSP.

**Decision.** Park attempts to reach the class premise using only acceptance of these bounded-rank overlays, their sparse edits, and soundness against every original NO. The families cover the published probes for fixed parameters and still admit the cheap shared verification above. The missing step is to force substantially more acceptances or use a property of exact decision that this circuit lacks. The missing monomial illustrates the gap. One more table alone can be included by a linear-size equality test.

## Verification and remaining tests

* [Split.lean](Split.lean) proves the difference argument for the constant case in `Charge.Split.expose`. Its assumptions encode the degree bound by repeated differences, directions preserving the flat, and existence of the flat or invariance. `Charge.Split.topSplit` proves the contraction step for a degree drop. Given a nonzero difference of order $q$ on an allowed direction set and vanishing of all such differences in a subset, it leaves one nonzero slot annihilating the subset. The proof uses commuting differences. The sparse basis, link to polynomial degree, circuit construction and cost of the coefficient test are handwritten.
* [Votes.lean](Votes.lean) checks the majority implication assuming disjoint blocks, locality and exact interpolation at the center. It also checks the expansion recurrence. These four declarations each report only `propext`, `Classical.choice` and `Quot.sound`. No external project was rebuilt. The source archive for the sampler had SHA-256 `4a461e07a6e058e52c3377d890aefe1ebf76554ef07859c0cee1ac5c22d3146d`.
* [tests.py](tests.py) checks the difference claim on all nonconstant three-variable functions and direction subspaces. Of the pairs, 3,222 have a degree drop on a coset and 2,326 have a constant coset. It checks both counterexamples, 256 lifts across two conflicting masks in both orders, and the finite gate recurrences. These controls do not compute the exact MCSP slice.
* The [SYNTH comparison](https://github.com/amcnamara/research-complexity/blob/9641bf467cd3f80874340ab28035acefa0aa901c/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth/endpoint.md) agrees with the [corrected basis and coefficient comparison](charge.md). The older linear lower bounds remain intact. The external field sampler gate estimate is taken from a public preprint. The split, gate accounting and restriction tests here are candidate deductions. Citation screening for arXiv 1304.1245 and DOI `10.1109/FOCS.2013.76` in the [partial snapshot](charge.md#checks-and-provenance) retrieved Zhang's preprint. The search cannot settle priority. There is no independent check of (1) here.

Run from the repository root with the pinned Lean 4.19.0 and matching Mathlib packages.

```sh
dir=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge
python3 -B "$dir/tests.py"
for file in Split Votes; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin) < "$dir/$file.lean"
done
```

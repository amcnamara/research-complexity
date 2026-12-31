# Half the words can win while almost every maximum ties

**Author theorem for [signed](../../../../../../OBLIGATIONS.md).** In the unrestricted physical model of [the sprint](../../../../SPRINT.md), for every sufficiently large $m$ there is one exact homogeneous graph with

```math
 M=G(m)+O(m^2),\qquad
 \sup_{q:\ |\mathrm{win}(q)|\ge 2^{m-1}} |I_q|=O(m).                \qquad (15)
```

Here $`\mathrm{win}(q)`$ consists of the **original binary words** maximizing price $q$, and $`I_q`$ counts actual strict gaps in the supplied graph. In particular (15) covers **every** face with an affine map onto the smaller polytope $`C_{m-1}`$, even for a map chosen after seeing the graph. Every vertex of that image needs a preimage vertex of the face, and distinct image vertices need distinct preimages. The graph uses an additive allowance, so this is a barrier for a strict-count argument on nearly minimum graphs. The minimum problem is open.

There is a shorter version with small local tables for **every coordinate projection** deleting one label. This includes arbitrary tied and nonlinear completions such as a product bit. The general version has very large absolute constants and is only an existence result. Both versions also have a single cone with $`\Omega(m^2)`$ different strict gates in the union. Neither asserts resistance to pruning.

## Which prices need to be covered?

Use the [spin edge coordinates](pairs.md#a-common-price-space) on $m+1$ vertices including the reference. Each binary word has exactly two spin representatives by global reversal, so the fraction winning is unchanged. The support of a price below means the vertices incident to nonzero edges. Its score is the sum of the edge weights times their spin products, after dropping the linear constant. We use [the graph for opposing stars](pairs.md) as the last stage.

**Full completion at one vertex.** Suppose every assignment of the other spins extends to a winner. Let the distinguished spin be $z$, its incident weights $`a_i`$, and the rest of the score $`F(s)`$. Then $`F(s)+|\sum_i a_i s_i|`$ is constant. If one weight weakly dominates the sum of the other magnitudes, fixing $z$ to agree with that neighbor up to the edge sign always maximizes. This gives exactly a price in (12), allowing additional ties. Zero input is included.

Otherwise, after sign changes and reordering take the two largest magnitudes $`a\ge b\gt 0`$. With residual signed sum $r$ from all other terms, four times the mixed coefficient on these two bits in the absolute value is

```math
 |r+a+b|+|r-a-b|-|r+a-b|-|r-a+b|
   =2\max(|r|,a+b)-2\max(|r|,a-b).
```

If there are at least two other nonzero terms, their largest possible sum $T$ exceeds $a-b$ by failure of dominance. Choose signs greedily opposite the running sum to get $`|r|\le b`$. One can ensure $`|r|\lt T`$ because the first two nonzero terms then have opposite signs. The display is strictly smaller at $T$ than at this $`|r|`$. A quadratic function must have a constant mixed coefficient, a contradiction. Thus at most three neighbors occur. Orthogonality of spin monomials in $F$ now leaves no edge outside the distinguished vertex and those neighbors. This is support on at most four vertices.

If the original face projects onto all smaller single and pair coordinates by deleting one label, every retained word has a completion. Reversal gives the hypothesis above. No uniqueness of the deleted bit is required.

**Half the words.** Suppose at least half the spin words win. We claim that either (12) holds or support has size at most

```math
 K=2(1+511^2).
```

First suppose some vertex has degree $`d\ge512`$ in the nonzero edge graph. Among the assignments of all other spins the fraction with $`\sum a_i s_i=0`$ is at most $`\binom{d}{\lfloor d/2\rfloor}/2^d\lt 1/16`$. Indeed after making the nonzero weights positive, subsets with one sum form an antichain. A uniform maximal chain visits at most one member and visits each subset of size $j$ with probability $`1/\binom dj`$. For $d=2n$ the fraction bound equals $`\prod_{j=1}^n(2j-1)/(2j)\le 1/\sqrt{n+1}`$ by squaring each factor and bounding it by $`j/(j+1)`$. At the next odd degree the bound does not increase. This is the classical [Littlewood–Offord argument of Erdős, 1945](https://www.renyi.hu/~p_erdos/1945-04.pdf).

A fiber over the other spins has zero, one or two winners. The number of empty fibers is at most the number with two, since at least half the words win. Two require the zero sum above. If $H$ is the global maximum, the nonnegative function

```math
 (H-F(s))^2-\left(\sum_i a_i s_i\right)^2
```

is nonzero precisely on empty fibers. After reducing spin squares it has degree at most four. A nonzero multilinear polynomial of degree at most four on spins is nonzero on at least a sixteenth of the cube. Fix coordinates outside a highest-degree monomial arbitrarily. Its coefficient remains nonzero, so at least one setting of its at most four spins works. Thus no fiber is empty. Apply the previous part at this vertex.

If instead the maximum degree is at most 511 and more than $K$ vertices are incident, greedily choose three incident vertices at mutual graph distances at least three. Each choice removes at most $`1+511^2`$ vertices within distance two. The events of being locally optimal under a flip at these three vertices use disjoint closed neighborhoods and are independent for uniform spins. At a nonisolated vertex the incident signed sum vanishes with probability at most one half by conditioning on all but one neighbor. Thus local optimality has probability at most $`3/4`$. Every winner satisfies all three tests, contradicting $`(3/4)^3\lt 1/2`$.

## Collapse all prices on bounded support

For any **fixed** $`K\ge4`$, we construct a homogeneous change of prices and a scalar correction. It preserves the full maximum on arbitrary inputs and preserves every old winner. Its remaining edge table vanishes on prices supported on at most $K$ vertices. It costs $`O_K(m^2)`$ maxima with only $`O_K(m)`$ strict on any price supported on at most $K$ vertices or satisfying (12). Use $`m+1\gt K`$ for this asymptotic claim.

The first part of the proof needs only $K=4$. The large value above is sufficient for all affine images to one fewer label. None of the constants below depends on the candidate graph.

### A calculation on a fixed list of $k$ vertices

Use $`2\le k\le K`$. For an internal table $p$, write $`v_s`$ for the internal score on spins modulo reversal. For any threshold $`L\ge0`$ there is a finite signed homogeneous circuit, depending only on $k$, returning another internal table $`p'`$ such that every pair of scores retains its weak order, with

```math
 \min(L,|v_s-v_t|)\ \le\ |v'_s-v'_t|\ \le\ |v_s-v_t|.              \qquad (16)
```

For $L=0$ choose $`p'=0`$. The correction is $`\max_s v_s-\max_s v'_s`$. After adding it, the deficits from the maximum have only decreased. If a deficit strictly decreased, it remains at least $L$.

Here are details of existence, including the dependence on the threshold. Use the central hyperplane arrangement of all score differences in internal edge space. These differences span the dual since a constant edge score has zero coefficients by spin orthogonality. Thus its chambers are pointed. Subdivide compatibly into simplicial cones, for instance by choosing one interior ray per nonzero face in order of dimension, coning over the already subdivided boundary. Normalize each chosen ray so its smallest nonzero absolute score difference is one. Expand $p$ in the rays of its cone with nonnegative coefficients, using zero off that cone. Each ray coefficient is well-defined and continuous piecewise linear since the subdivisions agree on common faces.

Cap each coefficient at $L$ and recombine to get $`p'`$. In any score difference all contributing rays have a common weak sign. Either no contributing coefficient was cut or one retained term has magnitude at least $L$. This proves (16), and also $`\|p'\|_1\le F_k L`$ for a finite constant $`F_k`$, the sum of the edge norms of the rays.

For completeness each coefficient is implemented with finitely many signed maxima. Refine by the central hyperplanes containing the subdivision walls. Add a sufficiently large multiple of the sum of absolute defining linear forms. Across each wall the added positive slope jump dominates any negative jump of the coefficient. There are finitely many, and lines missing codimension-two intersections suffice by continuity. The result is convex, hence the maximum of its finitely many linear pieces. Subtract the added quantity. This uses the standard hyperplane decomposition principle, compare [Brandenburg, Grillo and Hertrich, v2, Construction 6.1](https://arxiv.org/pdf/2410.04907v2#page=22). All costs in this paragraph may depend on $k$.

### Placing that calculation in the full graph

Process $`k=2,\ldots,K`$ in order. Write $S$ for total absolute edge mass and $`\rho_{(i)}`$ for the $i$-th largest incident mass in the current table. We maintain on bounded-support inputs at entry to step $k$ the estimate

```math
 S\le C_k\rho_{(k)} .                                             \qquad (17)
```

Take $`C_2=K`$ since the largest incident mass is at most $S$, the sum is $2S$ and there are at most $K$ incident vertices. Below choose successive constants sufficiently large.

Use the [ordered selectors](pairs.md#selecting-a-bounded-number-of-rows) of gap $`q=\rho_{(k)}-\rho_{(k+1)}`$ and capacity $`Q=4C_k q`$. For each pair of selected positions $`r\lt s`$ gather the edge by the formula for $`L_{rs}`$ in [the triangle calculation](pairs.md#remove-a-common-triangle-penalty), replacing 8 by $`4C_k`$. Thus a positive gap supplies the edges inside the top $k$ vertices clipped at $Q$, and a zero gap supplies zeros. Let $p$ be this gathered table and set

```math
 W=S-\|p\|_1,\qquad L=2W+2[2S-Q]_+ .
```

Apply (16). Add the correction to the scalar and scatter the changes $`p'-p`$ to the selected edges. Explicitly, for each sign and pair of positions, take the positive part $d$ of that signed change. Form vectors $`\min(d,12C_k Z_i^r)`$ and $`\min(d,12C_k Z_i^s)`$ once per label, then take pairwise minima at $`i\lt j`$ and add with that sign. Here $`Z^r`$ is the selector of height $q$.

If $`Q\le S`$ then $`L\ge2S`$ so no score difference changes. Internal scores have mean zero and determine the coefficients by orthogonality, so $`p'=p`$ with zero correction. Otherwise the gathering is exact and $W$ is the true mass outside the selected edges. All internal score differences are bounded by $2S$ even after the change, so every new coefficient is at most $2S$ in magnitude, and every change is at most $`3S\le3Q`$. The scatter therefore places the exact changes. No new incident vertex can occur since positive gap implies every selected vertex had positive degree.

**Correctness for all prices.** With the correction included no word loses score. A word that gains has new internal deficit at least $`L\ge2W`$. Keeping the outside spins fixed, change the internal ones to an old internal winner. The outside score can fall by at most $2W$. The new word has unchanged score under the transformation and does at least as well as the gaining word. Thus the global maximum is unchanged and every original winner remains a winner. This covers ties and all interactions crossing the chosen vertex set.

### Why the support disappears after the last step

For this argument use $`W_*`$ for the **true** mass outside any top $k$ vertices, breaking ties arbitrarily when the gap is zero. On a changed step $`W_*=W`$. Primes denote quantities after the step. For a selected vertex $i$, the largest absolute change from flipping it in the internal score, maximized over internal spin words, equals twice its internal incident mass. Choose all its neighbors to align the terms. By (16) the new incident mass, including unchanged outside edges, satisfies

```math
 \rho'_i\ge\min(\rho_i,W_*).
```

This also holds on unchanged steps. When $`W_*\gt 0`$, some outside vertex has unchanged incident mass at least $`W_*/K`$ since those masses sum to at least $`W_*`$. Thus for $`C_k\ge K`$, (17) yields $`\rho'_{(k+1)}\ge W_*/C_k`$.

If $`q\le S/(2C_k)`$ then $`W_*\ge\rho_{(k+1)}\ge S/(2C_k)`$, and $`S'\le (1+2\binom{k}{2})S`$ by the coefficient bound. Otherwise $`Q\gt 2S`$ and $`S'\le(1+2F_k)W_*`$ by the ray bound at $`L=2W_*`$. Together these give (17) at the next rank with

```math
 C_{k+1}= C_k\max\left(2C_k(1+2\binom{k}{2}),\ 1+2F_k\right).
```

Zero input stays zero. At $k=K$ the true outside mass is zero and (17) forces either zero input or a gap at least $`S/C_K`$. The step therefore leaves zero in every edge coordinate.

### Explicit version when $K=4$

There is no need to build a fan for the coordinate-completion theorem. For two or three active vertices, all score tables modulo reversal are represented by a constant and pair terms. Use deficits from the maximum, sort them, and cap each consecutive increment at $L$. More explicitly, for consecutive levels $`a\le b`$, the contribution to the new deficit at old deficit $d$ is $`\min([d-a]_+, b-a,L)`$. Sum over consecutive levels. This implements (16) even at ties. Absorb the mean as a constant correction. Each new internal coefficient has magnitude at most $S$ since corrected values stay in $`[-S,S]`$, and at most $3L$ since the deficit range is at most $3L$. Thus $`S'\le4S`$ always and $`S'\le19W_*`$ when $`Q\gt 2S`$. At most two outside vertices have nonzero degree. One may start with $`C_2=3`$ and use $`C_{k+1}=8C_k^2`$ through $k=3$.

For four vertices only the deficit guarantee against the maximum is needed, since this is the last step. On the eight spin patterns modulo reversal the missing character in the span of the constant and the six pairs is the product of all four spins. Hence the sum of deficits on the four positive-parity patterns equals that on the four negative-parity patterns. In fixed order on each side, partition a common interval into lengths given by the deficits. Take the sixteen intersection lengths, each a positive part of a minimum of upper endpoints minus a maximum of lower endpoints. Cap each length at $L$, then take new row and column sums as deficits. They still have equal totals and each lies between its old value and the smaller of that value and $L$. They vanish when $L=0$. Reconstruct the corrected scores by the constant and the six pair coefficients by averaging over the eight patterns. This is exactly the required last step, with no sorting of input-dependent labels.

## Counts, child and boundary

Each of a constant number of stages uses $`O_K(m)`$ comparisons in the selectors, norms apart from individual edge magnitudes, and bounded tables, and $`O_K(m^2)`$ comparisons to process all pairs. On a bounded-support input there are only constantly many nonzero edges throughout. On (12) every transformed price still satisfies (12), since every old winner remains. There are then $`O(m)`$ nonzero edges. In either case all but $`O_K(m)`$ comparisons per stage tie. Indeed each gathering or scattering vector has at most one nonzero position. A comparison of two such entries ties off the selected rows and columns. Clipping at a zero mask also ties on a zero edge. Individual absolute values have the same sparsity.

Now apply [the pair transformation](pairs.md) and the one original minimum graph. On the first kind of input the table is zero. On the second kind the pair transformation returns zero to the old graph with only $`O(m)`$ strict comparisons. The classification proves (15). For the large union use the witnesses of [the pair test](pairs.md#physical-and-strict-costs) with center weight two and one leaf of magnitude one. At the first stage $k=2$ the inside deficit range is four and the outside mass is two, so the price is unchanged. The $k=3$ gathering comparisons already realize the same quadratic union, before any further changes.

For an affine image $`P(F)=C_{m-1}`$ with linear part $`P_0`$ and translation $b$, take the right derivative at an exposing price $q$ on directions $`P_0^\top u`$ and add $`b\cdot u`$. This computes the full smaller support for all $u$ in a single graph. Passing the winning derivative at strict maxima and retaining the other maxima saves exactly $`|I_q|`$ before pruning and uses no repair maxima. By (15) this saving is $`o(M/m)`$ even for the best such price of the supplied graph. No inference to **all** redesigns of that child, to an exact minimum parent or to a two-lift pair follows. At two or more deleted labels the half-winner argument no longer applies.

## Evidence and comparison

[Boettcher and Davidheiser, 2008, section II, Rules V and VI](https://faculty.college.emory.edu/sites/boettcher/Publications/papers/prb77_214432.pdf#page=2) give the three-neighbor and dominant-bond reductions. These are prior sufficient mechanisms. The mixed-difference necessity check, large-face classification and simultaneous gate accounting here are deductions. Priority and independent verification remain open.

[Completion.lean](Completion.lean) checks the absolute-value formula and strict difference test, the finite fiber inequality from the quartic support premise, a central-binomial factor and the explicit next-rank arithmetic. Its six axiom reports use only `propext`, `Quot.sound` and, in five reports, `Classical.choice`. It does not formalize the polynomial support argument, the graph, the fan or the full counting proof. [completion.py](completion.py) checked 3,125 five-entry mixed differences and the explicit $K=4$ operations on 512 four-vertex tables and 512 perturbations in six spins. These exact checks use direct sorting and integer scaling. They exclude the general fan construction.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-eliminate
python3 -B "$d/completion.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Completion.lean"
)
```

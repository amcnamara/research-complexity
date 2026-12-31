# Disjoint density on every retained row

**EXTRACT · [Slack obligation](../../../../../../OBLIGATIONS.md) · Author argument.** The unrestricted cubic bound is open. On any dense set of rows selected after both lifts, a signed obstruction can put its positive mass **uniformly on the full single-hit layer of each retained row**. Each disjoint cell has a pointwise upper bound close to its uniform share of the negative mass. The same obstruction passes every pairwise product of the two lists of physical factors. This last property is needed to test the actual maximizing points of the addition against the support multipliers of the sum.

## The lower-tail statement

Use the [sprint model](../../../../SPRINT.md) and [joint matrix](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a`. The binary image records all singles and distinct unordered products. Its hull is $C$, $Q$ is a nonempty real polytope and $`R=C+Q`$. The support difference holds at all prices. Write $`D=n(n+1)/2`$, $`k=\lceil24\log_2 D\rceil`$, $`m=4k`$, $`N=2^m-1`$. Choose any $m$ data labels and a separate selector $z$. For the nonempty data subsets $A$, the price $`w_A`$ reads $`-(z-\sum_{i\in A}x_i)^2`$. The origin wins on $C$. Use the selector-one columns $`c_B`$ with data support $B$ of size at most $k$ and zeros elsewhere, and separately the origin $`c_\star`$. Their slacks are

```math
 H_B(A)=(1-|A\cap B|)^2,\qquad H_\star(A)=0 .
```

Fix any law $`\pi`$ on these rows with $`\max_A\pi_A\le D/N`$. In particular this includes the uniform law on **any** family of at least $`N/D`$ rows. Put

```math
 \ell=\lfloor8k/15\rfloor,\qquad s=4\ell,\qquad
 \epsilon=D^{-1/8},\qquad c=19/10 .
```

Use only rows with $`\ell\le |A|\le m-3\ell`$ for the nontrivial part of the split. On such a row let $`\nu_{j,A}`$ be uniform on **all** $`\ell`$-subsets $B$ of the $m$ data labels meeting $A$ in $j$ positions, $`j=0,1`$.

Let $G$ be any nonnegative array on the rows, of width $`r=O(D^3)`$. Its entries can depend on the law, the lifts, other prices and preimages. For a nonnegative array $Z$ of nonnegative rank at most $r$ on these rows and the $`\ell`$-columns, put

```math
 L_A(Z)=\min_{\substack{p\ \mathrm{probability}\\ p\le(1+\epsilon)\nu_{0,A}}}
            \mathbb E_p Z(A,B),\qquad
 J_A(Z)=\mathbb E_{\nu_{1,A}} Z(A,B).
```

For all sufficiently large $n$, the union of the excluded sizes and the rows satisfying $`L_A(Z)\gt cJ_A(Z)`$ has **fewer than** $`N D^{-9/8}`$ elements. In particular it has $`\pi`$-mass less than $`\epsilon`$. The assertion allows unbounded entries and takes the mean only on single hits. Even a large disjoint mean bought with a few spikes need not make $`L_A`$ large.

**Simultaneous dual consequence.** There is one nonnegative submeasure $`\rho\le\pi`$ on the allowed sizes with mass at least $`1-\epsilon`$. For every $A$ of positive $`\rho`$-mass there is a probability $`p_A\le(1+\epsilon)\nu_{0,A}`$ such that for all tests $i$ and labels $B$ at once,

```math
 \sum_A \rho_A p_A(B)G_{Ai}
 \ \le\ c\sum_A\rho_A\nu_{1,A}(B)G_{Ai}.                         \qquad (1)
```

Retention may be fractional. On each retained row $`p_A`$ differs from uniform by total variation at most $`\epsilon`$, since the total positive excess is at most $`\epsilon`$. This gives a per-cell upper bound, with no pointwise lower bound. The signed vectors

```math
 f_B(A)=\rho_A\,\frac{19\nu_{1,A}(B)-10p_A(B)}9,\qquad
 f_\star(A)=\pi_A-\rho_A                                             \qquad (2)
```

are zero on unmentioned columns and off the panel. Terms with $`\rho_A=0`$ use no conditional law. Then

```math
 \sum_B f_B=\pi,\qquad G^\top f_B\ge0,\qquad
 -\sum_B f_B^\top H_B=\frac{10}9\sum_A\rho_A\ge\frac{10}9(1-\epsilon)\gt1 .
                                                                    \qquad (3)
```

The sums include the origin. The value follows because the disjoint entries equal one and single hits vanish. The signs can be prescribed on the promise layers without knowing how errors behave at higher intersections.

## Proof of the row count

The excluded sizes are negligible. For a fair random subset of $m$ positions they require deviation at least $`2k/5`$ from $`2k`$. The two-tail bound $`2\exp(-2k/25)`$ follows by applying Markov to the centered exponential moment $`\cosh(t/2)^m\le\exp(mt^2/8)`$ and optimizing $t$ on each side. This is $`o(D^{-9/8})`$, even after conditioning on nonemptiness.

On a successful row $`L_A\gt cJ_A`$, let $`T_A`$ be the lower $`1/(1+\epsilon)`$ quantile of its disjoint values under $`\nu_{0,A}`$. To achieve $`L_A`$, saturate the density below $`T_A`$, assign zero above and divide the remaining mass among ties. Moving mass from a larger to an unsaturated smaller value proves optimality. Thus $`0\lt L_A\le T_A`$ and

```math
 L_A=(1+\epsilon)\mathbb E_{\nu_{0,A}}\min(Z,T_A)-\epsilon T_A .
```

Divide this entire row by $`T_A`$. Zero all unsuccessful rows. These operations preserve the rank upper bound. Denote the resulting array by $`Z'`$ and let $`h_A,d_A`$ be the uniform means of $`\min(1,Z')`$ on disjointness and $`\min(r,Z')`$ on single hits. Take $`r\ge1`$ without loss. On every successful row,

```math
 h_A=\frac{L_A/T_A+\epsilon}{1+\epsilon}
 \ \ge\ \max\left\{\frac{L_A}{T_A},\frac{\epsilon}{1+\epsilon}\right\},
 \qquad d_A\le J_A/T_A\lt h_A/c .                                  \qquad (4)
```

Fix an allowed size $u$ and let $`\alpha`$ be the fraction of its rows successful. Choose uniformly a set $I$ of $s$ labels, then uniformly a set $F$ of $`u-\ell`$ labels outside $I$. This fits by the upper size limit. Take all $`\ell`$-sets $`A',B`$ of $I$ and read $`Z'(F\cup A',B)`$. For either intersection size $`j=0,1`$, sampling a uniform pair in this slice and then forgetting $`I,F`$ gives the uniform pair of sizes $`u,\ell`$ with that intersection. Indeed the law is permutation invariant and the prescribed pairs form one orbit. The *same* experiment on $`I,F`$ is used for the two means.

Write $`h,d`$ for the two clipped means within one such restriction. The [fixed-size cap estimate (10)](https://github.com/amcnamara/research-complexity/blob/3e28deb14438430c7361ed2b2c5d4d914af62aa8/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/caps.md) gives

```math
 r\ \ge\ \frac{h}{2(s+1)^4(2\ell+1)}
          \exp\left(\frac{s}{8}(1-d/h)\right).
```

Use zero right side when $`h=0`$. This earlier author estimate requires nonnegative products on all entries, equal set sizes $`\ell`$ on $`4\ell`$ positions and the indicated clipping on the two layers. It does not require a bound at higher intersections. Average the inequality and use Jensen with weights proportional to $h$. Terms with $`h=0`$ may contribute to the averaged $d$ since that only weakens the result. By (4), $`\mathbb E h\ge\alpha\epsilon/(1+\epsilon)`$ and $`\mathbb E d\le \mathbb E h/c`$. For $`\alpha\gt0`$ this yields

```math
 r\ge \frac{\alpha\epsilon}{2(1+\epsilon)(s+1)^4(2\ell+1)}
       \exp\left(\frac{s}{8}\frac{9}{19}\right).                     \qquad (5)
```

If the asserted row count failed, some allowed size would have $`\alpha\ge D^{-9/8}/2`$ eventually. The exponential in (5) is at least a constant times $`D^{288/(95\ln2)}`$. Since $`288/(95\ln2)\gt 17/4`$ (already $`\ln2\lt7/10`$ suffices), subtracting $`9/8+1/8`$ from the exponent still leaves strictly more than three. This contradicts $`r=O(D^3)`$, including the polynomial divisor in $`s=O(\log D)`$. All size and row choices were arbitrary.

## Why one set of weights passes every test

Take variables $`\rho`$ as above and nonnegative masses $`P_{AB}`$ with row sums $`\rho_A`$ and $`P_{AB}\le(1+\epsilon)\rho_A\nu_{0,A}(B)`$. This is a nonempty compact convex set, by the bound on excluded sizes. Map it linearly to the left side minus the right side of (1), with $`P_{AB}`$ replacing $`\rho_Ap_A(B)`$. If its image missed the closed nonpositive orthant, strict separation would give nonnegative coefficients $`v_{iB}`$ with strictly positive pairing on the whole image. Form the **one** array

```math
 Z(A,B)=\sum_i G_{Ai}v_{iB} .
```

Apply the row count to this $Z$. Delete the exceptional rows from $`\pi`$, leaving mass at least $`1-\epsilon`$. Choose each remaining $`p_A`$ minimizing $`L_A`$. The pairing becomes $`\sum_A\rho_A(L_A-cJ_A)\le0`$, a contradiction. This proves (1) and hence (3). The deleted rows may depend on the separating array in this proof. Separation is what produces a single feasible choice for all tests.

## Application to the lower-bound decision

For the complete matrix with left factor $U$, include its $`r_0`$ columns in $G$ and all products with any $t$ additional nonnegative row functions. This costs $`r_0(1+t)`$ tests. In particular $`r_0,t=O(D^{3/2})`$ fit simultaneously. No assumption is made that the tests individually define valid slack factors. Only the original $U$ needs to do so. At a hypothetical cost $`a+b=o(D^{3/2})`$, independent blocks give $`r_0\le a+b`$. Even after the sprint's padding the count using $`a+2b`$ on both sides is at most $`(a+2b)(1+a+2b)=o(D^3)`$. Every full redesign is covered afresh. The product count is a proof cost, not a count of physical inequalities.

For every proposed shared signed $d$ in (2) of the sprint and every feasible list of nonnegative $`z_B`$, summing $`f_B^\top U z_B\ge0`$ gives $`\pi^\top Ud\gt1`$. This applies to the uniform law on the proposed low set itself. Thus there can be no such set of size at least $`N/D`$ under the width premise. The primal row count gives the same conclusion directly since $`Z=Uz`$ has $`L_A=1+(Ud)_A`$ and $`J_A=(Ud)_A`$ there. All columns must be the same across rows. An example with all disjoint values one and all single-hit values one already has rank one when completed constantly. Scarcity of errors over unrelated pairs cannot replace the hit condition.

The strengthened test concerns genuine overlaps between lifts. If $`u_i(A)`$ are support multipliers of $R$ and $`v_j(A)`$ are physical slacks at chosen lifts of maximizing points of $Q$, the **same** $`f_B`$ is nonnegative on $`u_i v_j`$ for every pair. These products will test a linear map on the actual contact points. A contradiction to such a split would force more than order $`D^3`$ products, enough for the requested lower bound by the preceding accounting. No incompatibility with the full geometry has yet been established.

## Comparison and coverage

[BALANCE](https://github.com/amcnamara/research-complexity/blob/22c7ba44392c98c4e143d6642b008a3209c584f4/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-balance/orders.md) independently obtained the promise signs and near-prescription for laws controlled by nonshattering mass. Its prefix tests allow monotone recalibration and its reference measures use shattered blocks. I learned of that result after deriving the density approach and before finalizing the argument. Here the law has a density cap. Conditional comparisons use the full physical layers on each retained row, including under all products of the two subcubic lists. [SYNTH, Section 1](https://github.com/amcnamara/research-complexity/blob/72334fc7699e5816daaaae853f14c071a04ad56e/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-synth/prices.md) covers simultaneous tests on a fixed list. The split is chosen after that list. No one split works for every possible subsequent replacement by this argument.

The [earlier cap proof](https://github.com/amcnamara/research-complexity/blob/3e28deb14438430c7361ed2b2c5d4d914af62aa8/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/caps.md) and its [scalar input](https://github.com/amcnamara/research-complexity/blob/f1c3455e0c1e290719bc13dc00256e1b258de3a1/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/bound.md) are project author arguments. I checked their hypotheses, the conditional clipping and the size substitution by hand. Compare [Braun et al., v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10) for a product estimate with a maximum-entry term, and [Braun and Pokutta, revision 5, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) for the exact shifted rank input to the sprint. Neither external result is used in place of the cap estimate. Priority and independent review remain open.

[Density.lean](Density.lean) checks the quantile bound and attainment under the threshold conditions, the scaled gap, test positivity, mass balance and the objective identity. All six declarations report only `propext`, `Classical.choice` and `Quot.sound`. The cap estimate, sampling, separation, geometry and asymptotics are outside this formal check. From the repository root run

```sh
p=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-extract
(cd lean &&
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$p/Density.lean")
node graph/github_math.cjs "$p/density.md"
```

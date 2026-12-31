# A single price orbit forces high rank after relabeling

**Structural lower bound, author argument.** [Slack obligation](../../../../../../OBLIGATIONS.md) · [Assignment](../../../../SPRINT.md#charging-repeated-use). The cubic decision is **open**.

Consider any exact pair and a common list of $r$ nonnegative products for its translated positive slacks. The columns stay fixed as the prices move. Mark each product by up to two labels in any way. Even after seeing the list, one may choose the markings, move slots inconsistently from price to price, reuse the same slot arbitrarily often, and ignore all slots touching two spare labels at each test. The rule below makes precise what a relabeling can read.

* We find a single price orbit on which any fixed fractional drop in the rank of the error, at a positive fraction of the disjoint spare pairs, costs $`\Omega(n^3)`$ **distinct products**. The errors, their kernels and the attempted explanations need no consistency across pairs. No group acts on the lift.
* At $`r=o(n^3)`$, almost every spare pair in the test requires nearly full error rank. With the block size chosen for the budget this means $`(1-o(1))D`$. This holds even measuring the error only after alternating four prices and four columns. Thus one cannot get the rank deficit from local relabeling of the given rows alone. The bound prices a **deficit**. It leaves open how to charge the same unrestricted product that contributes to many of these large errors.

The [reviewed rank proof](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-rank/review.md) at `21fa79da8f5ecacbc928bea36af0e276723ac384` assumes equivariance of the good coefficients on a family of orbits and eliminates one exceptional column space across the price steps. Here one orbit works by itself. The two spare labels let us vary all block pairs independently despite the [orientation problem](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-rank/review.md#2-identify-the-coefficients-including-orientation-and-parity) with a single transposition. We give the comparison access to arbitrary new real numbers in place of the actual spare-label coefficients.

## 1. Tests and quantifiers

Use the correlation polytope $`C_n`$ in the singles and distinct pair coordinates, $`D=n(n+1)/2`$, a nonempty real polytope $Q$ and $`R=C_n+Q`$. Put $`Q=\mathrm{conv}\{q_j\}`$. Use the whole translated block of the sprint matrix on a finite set of prices $W$,

```math
 h_R(w)-w\cdot(p(x)+q_j)=\sum_{s=1}^r U_s(w) z_s(x,j),
 \qquad U_s(w),z_s(x,j)\ge 0.                                      \qquad (1)
```

A positive real lift with $b$ inequalities gives (1) with $`r=b`$ by support duality, taking one preimage for each point. This allows arbitrary real coefficients, equations, affine outputs and unbounded fibers. A factorization of both blocks works unchanged, even with separate generators. The negative block is never charged again.

Fix a width cap $`B\ge r`$, $`d\ge2`$ and $`m=\lfloor(n-2)/d\rfloor\ge 2`$. Write

```math
 \ell=\lfloor n/2\rfloor,\qquad M=\binom m2,\qquad
 q=(d-1)^2,\qquad N=qM.
```

Choose $`\ell`$ disjoint pairs of spare labels. At each pair $`(c,f)`$ make an arbitrary placement of $m$ groups of $d$ labels on the other positions, fixing a reference in each. The spare labels and leftover positions are unused. For each placement let $`N_i`$ count the bits in group $i$. All placements use the **same** parameters $`t=(t_{ij})_{i\lt j}`$. The primary price $w$ is

```math
 -\sum_i(N_i-1)^2+\sum_{i\lt j}t_{ij} N_iN_j,
 \qquad |t_{ij}|\lt 1/(4D),                                         \qquad (2)
```

with the constant dropped and bit squares reduced. The perturbation has absolute value below $`1/4`$ on words. A unit penalty excludes every word violating a group count. All one-per-group words maximize. Set unused bits to zero in the tested columns.

Include the primary and the switched prices $`(a\,c)(b'\,f)w`$ for every $a$ in group $i$ and $`b'`$ in group $j$, $`i\lt j`$. This needs only $`\ell(1+Md^2)`$ prices per tuple. Include these for a finite menu specified in Section 3 **before factoring**, alongside all other required prices and facets. The test prices for a single tuple lie in one label orbit. No vertex, column or inequality is moved in defining (1).

At each primary fix one maximizing $`q_j`$ and add that point to all its tested words, using the same translated columns also at the switched prices. In each group pair take all $q$ four-word changes against the references, holding the other groups at their references. Let $Z$ be the $r$ by $N$ matrix of changes of the $`z_s`$ with signs $`+,-,-,+`$. Tightness gives

```math
                U_s(w) Z_{s,*}=0 \quad\text{for every }s.            \qquad (3)
```

Indeed every primary contribution vanishes individually on each of the four words. The added point may lose at every switched price.

## 2. What the switches read

For each pair of nonreference labels $`a,b'`$ in distinct groups $`i,j`$ take minus the four-row difference of $U$ at the switched prices, varying $`a,b'`$ against their references $`a_0,b_0`$. Stack these rows in an $N$ by $r$ matrix $A$. The same alternating difference of the **prices**, without the minus sign, evaluated on words with unused bits zero is

```math
             t_{ij}(x_a-x_{a_0})(x_{b'}-x_{b_0}).
```

In fact the swaps replace the two counts by $`N_i-x_a,N_j-x_{b'}`$. Only their product involves both choices. In the slack calculation support values and all translations cancel on column differences. Varying a different pair of groups gives zero. On this pair of groups, changing from the reference to label $u$ changes $`x_a-x_{a_0}`$ by $`1+\mathbf1_{a=u}`$. Thus for $`H=I+\mathbf1\mathbf1^\top`$ of size $`d-1`$,

```math
 AZ=\mathrm{diag}_{i\lt j}\big(t_{ij}(H\otimes H)\big).
```

The inverse of $H$ is $`I-\mathbf1\mathbf1^\top/d`$. Apply the fixed rational inverse within each block of columns of $Z$, obtaining $`Z'`$ with

```math
                    AZ'=\mathrm{diag}_{i\lt j}(t_{ij} I_q).         \qquad (4)
```

This changes no ranks, and (3) still holds. It checks the all-exceptional case immediately. With no prediction at all and nonzero parameters the mixed rank is exactly $N$, whatever the addition or lift.

## 3. A finite menu survives adversarial factorization

After the bodies and placements are fixed, choose a nonempty open box in (2) on which each placement can keep a fixed maximizing $`q_j`$. Avoid the finitely many proper ties of the affine evaluations at the listed points. Identical evaluations cause no problem. Use

```math
                       L=1+\ell B N
```

tuples in that box with all $`LM`$ entries jointly algebraically independent over the rationals. This is a finite existence test over exact reals. One can successively avoid a countable algebraic closure in each open interval. Neither an effective description of the tests nor a finite bit bound is used.

For any (1), each placement now uses just **one** $`Z'`$ over the menu. Let $K$ be the field generated over the rationals by the entries of these $`\ell`$ matrices. Its transcendence degree is at most $`\ell B N`$. At least one tuple still has all $M$ entries algebraically independent over $K$. Otherwise each tuple contributes at most $`M-1`$ additional independent elements, giving at most $`\ell B N+L(M-1)\lt LM`$ overall. This proves the claim simultaneously at all placements. The tuple may depend on the factorization. Any prespecified $h$ additional real constants chosen by the factorization can be included in $K$ by increasing $L$ by $h$.

There are two useful variants.

* With a fixed all-price representation it suffices to choose one tuple independent over the field after fixing the columns in the box.
* For a menu before even the bodies, with $`\mathrm{xc}(Q)\le B`$, use $`1+\ell B N 2^B`$ jointly independent tuples in the original parameter box. Record the columns for one listed index per vertex of $Q$ at every placement, so the field now needs at most $`\ell B N 2^B`$ generators. Every vertex is exposed and its inverse image is a distinct face in a lift with at most $B$ inequalities, giving the claimed vertex bound by tight sets. For the surviving tuple choose any maximizing vertex. This also allows a new pair selected after the menu.

## 4. Paying for a rank deficit

At the selected tuple consider a placement separately. Allow a comparison matrix $P$ of the same size as $A$. On slots with $`U_s(w)=0`$ let its entries belong to a field $E$ algebraic over $`K(\xi_1,\ldots,\xi_p)`$ for **any** $p$ new real numbers. On slots with $`U_s(w)\ne0`$ allow arbitrary entries, by (3). This includes taking four-row differences of predictions with the same permissions. In particular $`PZ'`$ is over $E$. Allow also an arbitrary signed correction $J$ of rank at most $u$ on the $N$ by $N$ readings. Write $`\rho`$ for the remaining rank. Then

```math
 \boxed{\quad \rho=\mathrm{rank}\big((A-P)Z'-J\big)
                    \ \ge\ q(M-p)-u .\quad}                          \qquad (5)
```

**Proof.** At least $`M-p`$ of the $`t_{ij}`$ can be retained algebraically independent over $E$. Indeed a maximal independent sublist over $E$, together with the $p$ numbers, must account for all $M$ degrees over $K$. If $`p\ge M`$ the conclusion is immediate. Restrict $`AZ'-PZ'`$ to the principal blocks indexed by this sublist. Its determinant as a polynomial over $E$ contains the product of all retained variables to the power $q$ with coefficient one, from the diagonal in (4). Every other contribution has lower total degree. This determinant is nonzero at the chosen values. Subtracting $J$ can lose at most $u$ further dimensions.

For $`d=2`$ there is another proof. Take a largest nonsingular principal submatrix of $`AZ'-PZ'`$, allowing the empty one. Border it by each remaining index. The determinant must vanish, and is linear in the new diagonal variable with nonzero coefficient equal to the old determinant. Thus all remaining parameters lie in the field generated by $E$ and the parameters of that submatrix. Its order is at least $`M-p`$. Neither proof assumes a symmetric comparison matrix or fixed kernels across different tuples.

### The charge on physical inequalities

After seeing the tests and representation give each slot **any** set of at most two labels, fixed across the placements. At spare pair $l$ let $`I_l`$ be the slots meeting that pair and $`p_l=|I_l|`$. On each switched row one may attempt the following comparisons for every $s$ outside $`I_l`$.

1. Keep its own primary coefficient, or any multiple of it. This predicts zero on the changed columns by (3).
2. Read **any** primary coefficient on $`I_l`$, or any value algebraic over $K$ and the $`p_l`$ readings together. The choices may vary on every row and slot. One may even replace the $`p_l`$ readings by arbitrary real numbers at this placement, shared over its rows.

Ignore all errors on $`I_l`$ itself. This costs at most $`p_l`$ rank since the discarded product factors through those coordinates. Form the error matrix on the remaining slots by taking their actual minus predicted mixed readings. Let $`\rho_l`$ be its rank, minimized if desired. Use $P$ zero on $`I_l`$ and $`J=A_{*,I_l}Z'_{I_l,*}`$ in (5). This proves

```math
  \sum_{l=1}^{\ell}(N-\rho_l)
     \le (q+1)\sum_l p_l
     \le 2(q+1)r .                                                   \qquad (6)
```

The last inequality counts each physical index at most twice because the spare pairs are disjoint. More generally one can prescribe **any** sets $`I_l`$ with total incidence at most $`kr`$ and use $k$ in place of two. Unrestricted real functions returning separate new numbers from a single real code are outside the field bound. Selection among the actual readings themselves needs no regularity.

For example, (6) allows transporting slots by permutations with supports of size at most two. A nonspare slot whose support moves to a spare label reads a spare slot. A support fixed pointwise by the two disjoint swaps has an even permutation fixing it, which suffices under the [small-support rule](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-rank/review.md#review-design-and-dependency). This includes orientations and parity. In fact the comparison above needs neither a permutation of slots nor distinct images. If only a list of good terms has this action, mark the remaining slots by the empty set and predict zero there. Their mixed contribution then supplies the entire error. Its rank may be measured afresh at each placement, even if the exceptional set changes, provided the same tags grant the stated comparisons to all other slots. The inequality also applies to any fully paid replacement list by repeating the test with its actual width.

### Consequences and the precise obstruction

If at least $`\eta\ell`$ placements have $`\rho_l\le(1-\delta)N`$ for fixed $`\eta,\delta\gt0`$, then

```math
          r\ge \frac{\eta\delta\ell N}{2(q+1)}.                      \qquad (7)
```

At $`d=2`$ this is $`\eta\delta(1+o(1))n^3/64`$. For a comparison requiring at most $`2(a+b)`$ terms, this would give $`a+b\ge\eta\delta(1+o(1))n^3/128`$. No averaged copy has been added to either lift.

Conversely take a hypothetical sequence of subcubic width caps $B$. For fixed $d$ the fractional rank loss averaged over placements is $`o(1)`$ by (6). One can take $`d\to\infty`$ slowly with $`d=o(n)`$ and $`d^2 B=o(n^3)`$. Then $`N/D\to1`$ and (6) still gives $`\rho_l\ge(1-o(1))D`$ at all but $`o(n)`$ placements, for every choice of markings and comparisons. One may include all admissible $d$ in the finite price set before factoring. The good tuple is selected separately for each $d$.

This is a barrier to the **rank-deficit step**. In particular a loss that seems to disappear by choosing a different signed error kernel at each tuple still has to pass (5) at the selected one. The all-exceptional endpoint in (4) already survives arbitrary column choices. Applying the same calculation to $`(Q+R,2R)`$ just uses the translated columns of that pair. The common addition disappears in the differences and (3) holds anew. The size cap for both blocks changes to at most $`a+2b`$, still subcubic on the hypothetical sequence. Nothing identifies a positive factor with a negative one.

**Remaining implication.** Large $`\rho_l`$ at many placements does not itself require different slots. The rank bound uses one list of columns for each placement. The same physical slot may make an error at every placement irrespective of its tags. No bound on that multiplicity follows from (6), which charges only rank *lost* to the attempted comparisons. To obtain the cubic decision by this route one would need, for example, a structural reason from the two entire lifts forcing the deficit in (7), or a bound on the number of times an indispensable error can be charged. The numerical tables alone do not give that step. There is no upper construction or unrestricted cubic claim here.

## Sources and verification

* The starting point is the [two-group swap review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-rank/review.md) pinned above. The [earlier full-rank control](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-binary-panels/result.md) at `48b23b532386aed96b118c3f686c7ee1275b344a` concerns different order panels on a containing polytope. Its scope excludes the full sum. The proof here is independent of the control.
* [Kaibel, Pashkovich and Theis, v3, Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15) and the [journal edition](https://doi.org/10.1137/110839813) supply the group comparison. The lemma gives an alternating pointwise stabilizer inside a small-index subgroup. Only the comparison with the previous proof uses it. The bound (6) requires no group theorem.
* The field counts are standard transcendence basis exchange, as in [Stacks, Lemma 9.26.3](https://stacks.math.columbia.edu/tag/030F). For comparison, [Bernstein, Blekherman and Sinn, v2, Example 3.1](https://arxiv.org/pdf/1802.09513v2#page=9) and the [journal article](https://doi.org/10.1016/j.laa.2019.09.001) treat unspecified diagonal entries in a completion problem. In (5) the diagonal is prescribed and the subtractand can vary with it through a field of bounded transcendence degree. The determinant argument is included in full.

I searched the shared program and historical indexes, semantic matches and the academic graph for equivariant slack, asymmetric lifts, exceptional rank, transposition tests and generic matrix completion. I checked the primary statements above and compared preprint and journal citation records. The local coverage includes arXiv 316 through 29 December 2026, the November 10 S2AG CS snapshot (both endpoints in CS, citing years from 2020, abstracts from 2018), July 2026 Crossref matches and selected updates. The symmetry journal record has two S2AG citations and 25 OpenAlex citations in the sample sources. The preprint links instead to an earlier conference edition. I found no S2AG neighborhoods for either completion identifier. Some historical records were stale. **Priority remains open.**

From the repository root run

```sh
sh programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-symmetry/verify.sh
```

[Exact checks](checks.py) cover 13,599 mixed entries with arbitrary fixed row offsets, four block determinant expansions including repeated variables, and 238 incidence tests. Finite integral examples test the identities, without claiming genericity. [Orbit.lean](Orbit.lean) verifies the two-factor switch identity and the determinant and width inference for the selected independent submatrix when $`q=1`$. Its premise supplies for each diagonal entry a field containing the other entries and excluding that entry. The five declarations passed on Lean 4.19.0 with trust level zero and axioms `propext`, `Classical.choice` and `Quot.sound`. Field selection, the full geometric argument, repeated blocks and the final counting and limit statements have hand proofs. Independent verification is pending.

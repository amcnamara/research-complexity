# Forcing the next deletion after a cheap restriction

**RECURSE · signed · author result.** One register can test many different groups of gates on a residual graph. Quotient out every signal that could be supplied from outside each group. The remaining price directions give a lower bound on *physical deletions* on one child. The bound allows overlap with fractional weights. A second version also accounts for how many gate positions it takes to supply those directions. Neither version needs bounds on real coefficients. The rate for minimum graphs is **Open**.

Use the [sprint model and test (2)](../../../../SPRINT.md). Let $n$ denote the current length, possibly after earlier restrictions and complete redesign. The input prices score all singles and distinct unordered pairs, of dimension $`D_n=n(n+1)/2`$. For every real price, one acyclic graph returns the maximum $`h_n`$ over all binary words. All affine operations, signs, raw skips and reuse are free. Count a physical binary maximum once. A fixed finite absolute error on the whole space suffices. Divide every wire at $`tw`$ by positive $t$ and send $t$ to infinity. By induction the biases disappear and maxima commute with the limit. The output becomes exact by homogeneity and the error bound.

## The structural test on the current representation

Normalize the homogeneous graph to $`g=Bw+A[g]_+`$ with $A$ strictly lower triangular by subtracting one slot from the other and absorbing the subtracted slot into linear wiring. Include arbitrary linear price and hinge terms at the output. Let $N$ be the number of gates and put $`L=B`$. Use the following two possible columns at gate $i$ in $`\mathbb R^N`$.

```math
 d_{i,0}=e_i,\qquad d_{i,1}=e_i-Ae_i .                                      \qquad (5)
```

At one price the vector $`Lw`$ is a combination of **one column per strict gate**, with signed coefficient $`g_i`$. Take slot zero for a negative gap and one for a positive gap. There is no term at a tie. This follows by moving the positive parts to the left. In particular this identity does not condition a gate on the as yet unknown choices of its descendants.

Choose sets $J$ of physical gates and weights $`\lambda_J\ge0`$ with $`\sum_{J\ni i}\lambda_J\le1`$ at every gate. For each set let $`P_J`$ quotient out both columns at every gate outside $J$. Use $`L_J=P_JL`$. Concretely, keep rows in $J$ and reduce modulo the column space of $`A_{J,J^c}`$. Thus signed incoming wires count even if a particular resolution would not use them.

Fix $`K\ge 2n`$ integral, $`\ell=\lceil\log_2(nK+1)\rceil`$ and $`p=n-\ell\ge1`$. Choose the same $p$ retained bits $x$ and register on the remaining bits for every group. Write $U$ for the register integer and $`T_a b`$ for the **price vector** of

```math
              (a\cdot x-U)(b\cdot x),\qquad a,b\in\mathbb R^p,                  \qquad (6)
```

with bit squares reduced. Define the following quantities before choosing the register coefficients.

* $`r_J=\max_{a\in\mathbb R^p}\mathrm{rank}(L_J T_a)`$.
* For $`0\le r\le r_J`$, let $`c_J(r)`$ be the minimum number of gates in $J$ from which one can choose at most one projected column per gate so that their span meets $`\mathrm{im}(L_J)`$ in dimension at least $r$. Thus $`c_J(0)=0`$ and $`c_J(r)\ge r`$. Taking all zero slots suffices.
* Write $`S=\sum_J\lambda_J c_J(r_J)`$. One may use $`r_J`$ in place of $`c_J(r_J)`$ for a simpler lower estimate. Only the estimates on one current graph are combined.

**Deletion rule.** There is one choice of $`a\in\{0,\ldots,K-1\}^p`$ and one exposing price for which the child graph has at most

```math
               N-\left\lceil\sum_J\lambda_J(1-r_J/K)c_J(r_J)\right\rceil
               \ \le\ N-\lceil(1-p/K)S\rceil                                 \qquad (7)
```

maxima. The child is exact simultaneously on the entire price space of $`C_p`$. The bound is existential. Choosing an optimal packing is optional. It depends on no assumed cost at length $p$.

### Why the weights buy actual deletions

For each grid point $a$ take the prices of

```math
          -(a\cdot x-U)^2+(a\cdot x-U)(b\cdot x),\qquad \|b\|_1\lt1 .
```

Each retained word has one completion with zero discrepancy since $`p(K-1)\lt 2^\ell`$. Every other completion has integer discrepancy of absolute value at least one and strictly negative score. The entire ball therefore exposes the same face, which projects onto all of $`C_p`$ by retaining singles and **all** retained pair products. Varying $b$ is important. At the central price alone there need only be one vector to recover.

Choose one open patch of $b$ with constant ternary signs at every physical maximum. Such a patch exists by finite piecewise linearity, including when some comparisons tie persistently. Let $I$ be the strict set on this patch. Subtract the column identity (5) at two points in it. The differences in $b$ span $`\mathbb R^p`$, so $`\mathrm{im}(L_J T_a)`$ lies in the span of the columns **actually chosen** at $`I\cap J`$, for every $J$ at once. Hence $`|I\cap J|\ge c_J(r_J)`$ whenever the rank attains $`r_J`$.

The entries of $`L_J T_a`$ are affine in $a$. One nonzero minor of order $`r_J`$ has degree at most $`r_J`$ and vanishes with probability at most $`r_J/K`$ on the uniform grid. For the grid estimate, expand in the last variable to degree $s$. The leading coefficient has degree at most the total degree minus $s$. Apply induction on its exceptional slices and use at most $s$ roots on the other slices. Rank zero is automatic. Thus

```math
 \mathbb E |I|\ \ge\ \sum_J\lambda_J\mathbb E |I\cap J|
        \ \ge\ \sum_J\lambda_J(1-r_J/K)c_J(r_J).
```

Select a single trial attaining at least this expectation. No simultaneous avoidance of exponentially many exceptional sets is needed.

At a price in the selected patch take right directional derivatives in the transpose of the coordinate projection. At each strict gate substitute its winning derivative at all consumers. At each tie take the maximum of the two derivatives once. All other operations are linear. For each direction the finite losing words stay out for sufficiently small positive steps, so the resulting scalar is the support of the projected face for that direction. The graph and all its substitutions are fixed before the direction is supplied. This proves (7) with zero replacement maxima, even if a deleted gate had no backward influence on the scalar.

## Reading the rank from the raw prices

Let $`d_J`$ be the rank of $`L_J`$ on the retained price coordinates alone. Then

```math
                   d_J\ \le\ \binom{r_J+1}{2}.                                \qquad (8)
```

Identify a row on the retained coordinates with a symmetric matrix $H$, singles on the diagonal, pair entries repeated off diagonal. The retained part in (6) pairs with this row as $`a^\top H b`$, since the pair price is $`a_i b_j+a_j b_i`$. Let $W$ be the resulting row space of dimension $`d_J`$. Set $`r=\max_z\dim Wz`$. The homogeneous linear part in $a$ of the matrix in the definition of $`r_J`$ has maximum rank $r$. A nonzero minor keeps its highest degree part after adding the fixed register terms. Hence $`r_J\ge r`$.

Here is a direct proof that $`\dim W\le \binom{r+1}{2}`$. For $`r=0`$ it is immediate. Choose $`v_1,\ldots,v_r`$ so that for a generic $z$ and also for every $`z=v_i`$, the tests $`y\mapsto(v_j^\top y)_{j=1}^r`$ are injective on $Wz$. To justify the self-tests, take a nonzero $`H\in W`$. A generic $z$ has $`\dim Wz=r`$ and $`z^\top H z\ne0`$ by symmetry. Its own test is nonzero on $Wz$, and the other $`r-1`$ tests can complete it. For each $i$ this gives a nonempty polynomial open condition on the tuple, witnessed by a nonzero minor. Take their intersection by multiplying the minors. For the resulting tuple the same rank then holds on a dense open set of $z$ since it holds at $`v_1`$.

If $`v_i^\top H v_j=0`$ throughout the tuple, the self-tests give $`Hv_i=0`$ for every $i$. By symmetry the generic tests give $`Hz=0`$ on a dense set, so $`H=0`$. The symmetric compression is injective, giving (8). All matrices on a fixed coordinate subspace attain equality in this contraction estimate without register offsets.

### The same rule for arbitrary lifts

Work separately with any pair $`Q,R=C_n+Q`$ and any given real polyhedral lifts with $N$ total inequalities. Count row positions in the two lifts separately. For each lift restrict covectors to the direction space of its affine hull and let $L$ be the direct sum of the pullbacks of a common price through the two linear parts of the projections. Use just one column per row, its normal in the corresponding summand. These columns span $`\mathrm{im}(L)`$ since both projected polytopes are bounded, so every common kernel direction of the rows projects to zero. Compute the same quotients, ranks, costs and packing.

For each $a$ choose an open patch in (6) on which both projected optimizing faces are fixed, using their finite vertex sets. In each lift take **all** preimages of the corresponding optimizing face. The pulled objective lies in the span of rows tight throughout that preimage. Indeed average one slack witness for each remaining row to get a single point strict on them all. In the absence of remaining rows take any point of the preimage. Every direction in the common kernel of the tight rows within the affine hull can be followed for small steps of either sign, forcing zero objective change. This argument permits unbounded fibers and needs no selected lift vertex.

Subtracting two objectives on the patch now proves (7) for tight rows. Restrict both lifts to the optimizing preimages by free equations, changing every such tight inequality to an equation. Project both onto the retained coordinates. Since maximizer sets add under Minkowski addition at a common price, the second image equals $`C_p`$ plus the first. This is a legal pair for $`V(p)`$. No inequality was counted twice, and (8) is unchanged. This proof requires no circuit-to-lift converse.

## Choosing a descending path

Start at length $m$ with cost $M$. For any legal first portion of the path ending at length $n$, suppose the explicit graph left by those operations costs $`M-d`$. A further exact redesign may cost $`N=M-d+e`$, where $e$ is signed and **includes all repairs**. A bound on the available saving to maximize over these choices and over packings on the resulting representation is

```math
      d-e+\left\lceil\sum_J\lambda_J(1-r_J/K)c_J(r_J)\right\rceil ,
      \qquad k=m-n+\ell .                                                    \qquad (9)
```

For the comparison with (2) subtract $`M(1-f(m-k)/f(m))`$ from (9) before comparing paths of different lengths. A single nonnegative margin suffices at a strict record. The choice is existential on a given representation. A positive first loss need not be estimated if $`N\le M`$. The packing uses only the *new* graph. With arbitrary intervening replacement by a minimum, a guarantee for every possible new minimum suffices. A guarantee for one explicitly constructed affordable child also suffices, since one may decline a destructive change of representation. Assertions about old gate identities do not pass through replacement.

For a concrete first step fix one label to zero, differentiating at its negative single price, then remove all strict gates. Even if that saves very little, the following are sufficient conditions on the **resulting** graph, or on a same-cost or cheaper redesign. Use $`K=2n`$ so $`k=O(\log m)`$. The same arithmetic works after any first portion using $`O(\log m)`$ labels and for (7) on pairs.

* Suppose a packing has $`\sum_J\lambda_J d_J\ge\eta N`$ and every $`d_J\le b`$ with $`b\ge1`$. Then (8) gives $`S\ge\eta N/\sqrt b`$. Thus the final cost is at most $`(1-\eta/(2\sqrt b))M`$. Bounded $b$ and constant positive $`\eta`$ would give fixed fractional loss. More generally $`\eta m/(\sqrt b\log m)\to\infty`$ beats $`AkM/m`$ for **each** fixed $`A\ge4`$ at sufficiently large lengths. For instance, constant density and $`b=o(m^2/\log^2 m)`$ suffice. The condition concerns independence after quotienting out incoming wires, not the size of a printed layer.
* A different sufficient test uses only $J$ equal to the whole set. Here $`r_J=p`$ by (8) since $L$ is injective. For circuits, a price in $`\ker B`$ has all gaps zero by triangularity, so the support is linear on that line. For the positive lift, a price in the pullback kernel is constant on $R$. Both imply zero price by full dimension of $`C_n`$, seen from the empty word, singletons and doubletons. Thus if **every** choice of columns spanning $p$ independent directions in the price image needs $`\delta N`$ positions for fixed $`\delta\gt0`$, (7) gives fixed fractional loss even at unbounded cost. This condition allows completely dense wiring.
* At records with $`M=o(f(m))`$, a score $`S=\Omega(m^2/\log m)`$ would suffice for $`f(m)=m^3/\log_2^2(2m)`$, since the needed loss is at most $`3kM/m=o(m^2/\log m)`$. For cubic the corresponding sufficient score is $`\Omega(m^2\log m)`$. For $`f(m)=m^2\log_2(2m)\log_2\log_2(4m)`$, $`\Omega(m\log^2 m\log\log m)`$ suffices by the same estimate with a bounded logarithmic derivative $`mf'(m)/f(m)`$.

Each sufficiency statement requires its hypothesis at all relevant large lengths. Fixed fractional loss at every large minimum could be iterated with fresh representations from the start down to half length, taking at least order $`m/\log m`$ steps. Positivity at the last length would give $`2^{\Omega(m/\log m)}`$. The degree test needs only the corresponding records. An ambient dimension argument for the full set alone supplies $p$ in this test, too little for any of these conclusions.

**First gap.** No packing of the requisite size has been forced on some affordable residual representation at each record. Dense shared inputs can erase local ranks. Conversely a dense graph could admit small choices of columns for the full-set test. These tests drop the compatibility of the chosen columns with the actual signs. Failure of the tests leaves the true deletion problem open.

## Dependencies and replay

The sprint and historical evidence links use revision `81a9c69df9ff40ecefe28213ffb707354b12f65e`.

* The [reviewed depth argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md) and the [conditional register](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/uniform-cost/cones.md) already use integer squares, grid avoidance and derivatives. The [two-slot identity](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/permutation-masks/sections.md) already represents a price variation by the strict columns. The step tested here is varying the discrepancy by an arbitrary retained linear form, then charging projected spans simultaneously, including after a reset. The [conditional loss controls](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/gradient-fibers/result.md) caution against adding losses computed after different choices. All local credits in (7) are taken from one strict set.
* Compression of quadratic forms is closely related to the Jacobian criterion and faithful homomorphisms in [Beecken, Mittmann and Saxena, Theorem 12 and Lemma 14](https://arxiv.org/pdf/1102.2789#page=7) ([journal](https://doi.org/10.1016/j.ic.2012.10.004)). The self-test argument supplies the homogeneous symmetric dimension directly. Minimizing a support for a subspace is classical, compare [Wei, generalized Hamming weights](https://doi.org/10.1109/18.133259). Here the quantity concerns a prescribed image, outside quotient and possibly two mutually exclusive columns per physical position. Neither reference is needed as a premise. Priority is open.

[Register.lean](Register.lean) proves the symmetric dimension bound given the separating frame and its tests, and the selection of one trial from the expected credits with unit capacity. The generic frame, grid estimate, representations, child correctness and rates are hand proofs. Run from the repository root.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Register.lean")
node graph/github_math.cjs "$d/register.md"
```

Both axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. No independent review is claimed.

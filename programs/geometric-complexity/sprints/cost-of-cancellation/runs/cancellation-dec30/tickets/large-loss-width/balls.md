# From a positive lift to one addition protecting all losses

## The reduction

Use Euclidean cut coordinates as in [the forward implication](walls.md), with $`D=\binom{n+1}2`$. Write $`b_+(N)`$ for the least number of real inequalities for a lift of **some** $`C_N+Y`$ with $Y$ an arbitrary nonempty polytope. Fix $n\ge4$, an integer $M\ge1$, $`0\lt\theta\le1/2`$ and $W\ge1$. There is an integer

```math
N=O\left(D^4\left(D\log(2D)+\log(2M/\theta)\right)^2\right)            \qquad (1)
```

such that **one** addition $Z$ with at most $`b_+(N)`$ real lift inequalities has the following property.

1. Choose any chain of whole exposures and real affine maps sending $`C_n`$ onto $`C_m`$ for any $`4\le m\le n`$. Apply the same exposures and linear parts to $Z$, giving $Z'$ up to translation. A single restriction is included.
2. Choose any nonempty polytopes $Y_1,Q$ in the terminal space such that $`h_{Z'}+h_{Y_1}-h_Q`$ has at most $M$ affine pieces on each real line. Zero correction is allowed.
3. In any two unit cut directions $u,v$ with $`\|u-v\|_2\ge2\theta`$, no point of $Q$ has support deficit at most $W$ in both. In every unit direction the width of $Q$ is greater than $2W$.

The quantifiers over chains, corrections and prices come **after** the choice of $Z$. We build a polytope $H$ as a projection of one face of $`C_N`$. Every positive lift as above will supply a lift of a suitable scale of $H$ **plus another summand**. This suffices even with paid removal, since the assertion allows arbitrary further additions. No description of the other summand is required. The reduction is for comparing lower bounds and does not supply a polynomial bound on $`b_+(N)`$.

## A common summand living in every surviving affine span

Put $`B=16(D+1)^{D+4}`$, $`\rho=1/(2(D+1)B)`$. For a linear space $`V\subseteq\mathbb R^D`$ and integer mesh denominator $L$ use

```math
K_L(V)=\mathrm{conv}\{g/L:g\in\mathbb Z^D\cap V,\ \|g\|_2\le L\}.
```

For every $`1\le r\le D`$ consider all ordered affinely independent tuples $`\sigma=(x_0,\ldots,x_r)`$ of source cut vertices. Write $`c_\sigma`$ for the barycenter and $`V_\sigma`$ for the span of their differences. Take

```math
H_r=\mathrm{conv}\bigcup_\sigma\left(c_\sigma+\rho K_L(V_\sigma)\right),
\qquad H=\sum_{r=1}^D H_r .                                        \qquad (2)
```

These tuples exist since singleton and two-label cuts span the edge space and zero is a cut. Any unit vector in $`V_\sigma`$ expands in the columns $`x_j-x_0`$, $`1\le j\le r`$, with coefficients of magnitude at most $r!$. Indeed take nonsingular rows and use Cramer's rule with nonzero integer denominator and numerator bounded by $r!$ by the determinant expansion. Thus the sum of absolute coefficients is at most $B$. Every point of the piece in (2) has strictly positive barycentric weights on its tuple, since the change to each weight, including the zeroth, is at most $`\rho B`$. In particular $`H_r\subseteq C_n`$.

Pull a given chain back to the source, as follows. Compare the pulled-back scores in their successive order, discarding constants. This lexicographic rule retains exactly the source generators surviving the chain. It applies equally to each summand, since taking an exposed face commutes with linear images under pullback and maximizing faces add. Positive weights decreasing sufficiently fast preserve all first strict comparisons among the finite lists simultaneously. Write $F$ for the resulting target face of $`C_n`$, $V$ for its direction space, $r=\dim V$, and $A$ for the composite linear part. The terminal target is $`AF`$ up to translation. In particular $r\ge1$.

Use the summand in (2) with precisely this $r$. At each stage some whole tuple piece from $F$ is still available since $F$ contains an affine basis of cut vertices. Its support value equals the current target maximum. An exposed piece can contribute only if **all** its vertices $x_j$ tie for that maximum, by strict positivity of the barycentric weights. By induction over the chain exactly the pieces based on tuples in $F$ contribute, with all their points. Every one of those tuples spans the same $V$. Therefore the terminal image of $H_r$ is, up to translation,

```math
 A\,\mathrm{conv}\{c_\sigma:x_j\in F\text{ for all }j\}
      + \rho A K_L(V).                                               \qquad (3)
```

The common second summand is the reason for indexing by affine dimension. A tuple that survived but only spanned a proper subspace would give no such guarantee. Formula (3) makes no assumption on the number of source words, on multiplicities, or on whether the image of every vertex is integral.

## Uniform conditioning in terminal units

Let $`T=(A|_V)^*`$ denote the adjoint into $V$. For every terminal vector $w$,

```math
 B^{-1}\|w\|_2\le\|Tw\|_2\le B\|w\|_2 .                              \qquad (4)
```

For the upper bound, expand a unit vector of $V$ in any of the tuple bases of differences just used. Images of those differences have norms at most $`\sqrt D`$, since both endpoints map into the same translate of a cut hull. The bound $`r\,r!\sqrt D\le B`$ applies even for a real affine map with unbounded entries off $V$. For the lower bound the width of the terminal target in direction $w$ is at least $`2\|w\|_2/(3n)`$ by the edge-unit identity in [walls](walls.md). It cannot exceed $`\sqrt D\|Tw\|_2`$ by the diameter of $F$.

Given $`0\lt\eta\lt1`$, take $L$ to be the first power of two at least $`4B/\eta`$. In a tuple basis round the coefficients of $`(1-\eta/2)x`$ to multiples of $1/L$ for each unit $`x\in V`$. The resulting vector is in $`V\cap L^{-1}\mathbb Z^D`$, and rounding costs at most $`r\sqrt D/L\le\eta/2`$ in norm. It has norm at most one and is within $`\eta`$ of $x$. Consequently

```math
 (1-\eta)\|Tw\|_2\le h_{A K_L(V)}(w)\le\|Tw\|_2 .                    \qquad (5)
```

The large $B$ costs logarithmically many bits. These conditioning bounds concern the particular rank-matched summand. They never require bounding the lift's coefficients.

## Paying for a correction on a short interval

Set
```math
 \kappa=1/(8B^7),\qquad \delta=\theta/M,\qquad
 \eta=\kappa\delta^2/(64B),\qquad S=64W/(\theta\kappa\delta).
```

It will suffice to have $`(S/\rho)H`$ as a summand of $Z$. Then $Z'$ has $`S A K_L(V)`$ as a summand by (3). First exclude a point $q$ with deficits at most $2W$ for two **nonopposite** unit endpoints $u,v$ at half-distance $`s=\|v-u\|_2/2\ge\theta`$. Write
```math
 c=\|u+v\|_2/2,\qquad b=(u+v)/(2c),\qquad e=(v-u)/(2s).
```

Here $b,e$ are orthonormal and $c\gt0$. Put $`f(w)=h_Q(w)-q\cdot w`$. The nonnegative convex function $`g(t)=f((1-t)u+tv)`$ is at most $2W$ on $[0,1]$. On $[1/4,3/4]$ every secant slope lies between $-8W$ and $8W$ by comparison with the exterior secants to zero and one. For $`|z|\le s/2`$ we have

```math
 f(b+ze)=g(1/2+cz/(2s))/c .
```

Hence $`f(b+ze)`$ is $`4W/\theta`$-Lipschitz on this interval. The factors of $c$ cancel even for nearly opposite endpoints. Merely rescaling a bound on the values would lose this uniformity.

For $`l(z)=\|T(b+ze)\|_2`$ on this interval, differentiation gives

```math
 l''(z)=
 \frac{\|Tb\|_2^2\|Te\|_2^2-\langle Tb,Te\rangle^2}{l(z)^3}
 \ge\kappa .
```

The two eigenvalues of the Gram matrix are at least $`B^{-2}`$ by (4), and $`l(z)\le2B`$. Thus its centered second difference on endpoints distance $`\delta`$ apart is at least $`\kappa\delta^2/4`$, by convexity after subtracting $`\kappa z^2/2`$. For the support in (5) the corresponding lower bound is $`\kappa\delta^2/4-4B\eta\ge\kappa\delta^2/8`$.

On some closed subinterval of length $`\delta`$ the paid correction is affine, since the total length is $`s\ge\theta`$, there are at most $M$ pieces and the correction is continuous. There $f$ has centered second difference at least $`S\kappa\delta^2/8`$. The other summands are convex and both the correction and the linear subtraction have zero second difference. But the Lipschitz bound gives at most $`4W\delta/\theta`$, strictly smaller by the choice of $S$. This is a contradiction.

If a direction had width at most $2W$, take a point maximizing an orthogonal direction. It has deficits at most $2W$ in both directions, which the preceding result excludes. This also excludes deficits at most $W$ at both opposite endpoints, whose sum equals the width. This proves the full angular statement.

## One exposed image of a larger correlation polytope

It remains to justify (1) and the single lift. This is a statement about faces of polytopes. None of the following Boolean certificate variables are counted as inequalities in a linear formulation of the hull.

Let $`h=\lceil\log_2(2B L)\rceil`$. For each $`r=1,\ldots,D`$ use binary fields for $r+1$ cut words, giving integer columns of the $`D\times r`$ matrix $X$ of differences from the first, and a signed integer vector $g$ of length $D$. Require

```math
 \|g\|_2^2\le L^2,\qquad
 G X=q I_r,\quad 1\le q\le D!,\qquad
 y=Gg,\quad Xy=qg .                                                 \qquad (6)
```

Use auxiliary signed integer fields for the $`r\times D`$ matrix $G$ with entries of magnitude at most $D!$, the scalar $q$ and the vector $y$ of length $r$ with entries of magnitude at most $`D D! L`$. These bounds fit in $O(h)$ bits each. Equations (6) imply independence and $`g\in\mathrm{im}(X)`$. Conversely for independent columns take a nonsingular row minor, use its absolute determinant for $q$ and its signed adjugate composed with row selection for $G$. The determinant expansion bounds the entries. If $g$ lies in the column space then $`XGg=qg`$. Hence the exact possible linear outputs $`c_\sigma+\rho g/L`$ are precisely the points used before convexification in (2).

Here is the size and equality accounting. Include binary fields for each word's cut entries, computed as exclusive-or of its endpoint bits with the root fixed. Integer fields are affine combinations of bits, for instance a shifted nonnegative binary expansion. For each product of bits needed in checking (6) introduce one binary variable constrained to the product. The penalty $`ab-2az-2bz+3z`$ vanishes exactly when $z=ab$ and is nonnegative on all bits. With product variables in place, each equality in (6) is linear in the bits. Inequalities become linear equalities with binary slack of sufficient length. Use negative squares of the linear discrepancies plus the negatives of the product penalties. Cut entry relations are handled in the same way by $`a+b-2ab`$. The resulting score is a linear price on correlation coordinates up to a constant, with zero penalty attained. This single face retains all and only satisfying words. Standard changes between cut and binary coordinates have polynomial encoding length.

There are $`O(D^3)`$ scalar products of integer fields to expand per $r$, counting the individual multiplications in each matrix product. Each costs $`O(h^2)`$ bit products. There are at most $`O(D^2)`$ fields, output cut bits and equalities per $r$, and the slack lengths are $O(h)$ since $h$ dominates $`\log_2 D`$. All prices and output coefficients have polynomial bit length. Take all $D$ blocks on disjoint bits and sum the scores. All choices in the blocks coexist, with no constraint on cross products other than the ambient binary word. Project by summing their outputs. The convex hull of these sums is exactly $H$, since arbitrary mixtures in each block can use the product mixture. Therefore $H$ is an affine image of a single face of $`C_N`$ with $`N=O(D^4h^2)`$. Since $`h=O(D\log(2D)+\log(2M/\theta))`$, this proves (1).

Now fix a lift of $`C_N+Y`$ of size $`b_+(N)`$, expose at that same score, project by that same output and scale by $`S/\rho`$. Call the whole result $Z$. All maximizers are used. By additivity of faces, $Z$ contains $`(S/\rho)H`$ as a Minkowski summand up to translation. By adding the optimum equation to the original lift this costs exactly the original inequality budget, with arbitrary real coefficients, free equations and possibly unbounded fibers. No lift of $Y$ is used. The resulting one addition is fixed before any of the chains in the statement.

For polynomial-length rational lifts, rational $W,\theta$ of polynomial bit length and $`\log M`$ polynomial in $n$, the construction uses polynomially many bits. The optimum value in the added equation has polynomial bit length by a basic feasible solution. Alternatively retain a dual optimum certificate as variables, impose dual feasibility and equality of values, at most doubling the inequality count. This gives a uniform transfer if a uniform rational family of suitable positive lifts is supplied. A general real existence result carries no such uniformity.

## Consequences for the exact tests

At $`\theta=1/64`$ the separation includes every two normalized prefix centers on distinct triples, after passing to unit cut prices. Here is a check in the units of [walls](walls.md). For $`t_A=w_A/P`$ the binary sum norm is at most 13, by adding selector costs $3+6$, payload costs $`\ell^2/P`$ and cross costs $`3\ell^2/P`$. The cut price $`u_A`$ for this functional has Euclidean norm at most 21 since each pair coefficient is replaced by three coefficients of half magnitude. It has norm at least one from any internal selector pair. Take an internal edge of the first triple outside the second triple's edge set and vice versa. Each corresponding internal coefficient is one. On the other triple that same coefficient is at most $`(2\ell-1)/(2P)\le1/2`$. Testing the difference of these two coordinates on the **unit** directions gives at least $1/21$ for their separation in this functional, so their Euclidean distance is at least $`1/(21\sqrt2)\gt2/64`$. This is independent of order.

Put $`p=1/3072`$, $`s_1=3p(1-p)^2`$ and take $`W=1/s_1`$. A deficit at most $W$ on a normalized center implies a deficit at most $W$ on its unit direction. Thus no point of the residual $Q$ works on two rows at that tolerance. By [the paired count (2)](../adaptive-triples/controls.md) at `533cfc3f80189817932e08fedcceeac7f95e59f4` every list of at least two triples has extra singleton average at least $1/2$ for any choice of one point per word shared across rows. In detail, two singleton events coincide with probability at least $`s_1^2`$ under independent bit inclusions with probability $p$. Disjoint triples give equality and a specified common hit alone has probability at least $`p(1-p)^4\ge s_1^2`$ in the overlapping case. On the intersection the two deficits sum to at least $W$. Sum over unordered row pairs, counting each row's expected deficit times its own singleton indicator at most $L_{\rm rows}-1$ times for a list of $`L_{\rm rows}`$ rows. Divide the resulting bound by the total singleton mass $`L_{\rm rows}s_1`$. One row always admits an optimizer.

The width statement was made in cut units. For unit **binary** prices use the inverse transpose of the binary-to-cut map to obtain their cut prices. Their norms are at least $`1/(3n)`$ by the Frobenius bound on the forward map. Multiplying the desired binary width threshold by $3n$ in choosing $W$ thus suffices.

For the [pinned correction model](../adaptive-triples/blocker.md) at the same revision, choose $`M=2^{a-1}`$ for $a\ge1$. Fewer than $M$ breakpoints on each line is equivalent to at most $M$ pieces. A removed summand with a lift of $b$ inequalities has at most $`2^b`$ line pieces by preimages of its exposed vertices as distinct faces. For a signed affine and maximum circuit for the total correction, let $`B_j`$ sum $`\binom f2`$ over physical maxima of arity $f$ at height $j$. On each earlier affine interval each pair of slots at the next height has at most one isolated crossing. Coincidences add no cuts. Thus $`\prod_j(1+B_j)\le M`$ suffices. Each physical maximum counts once, even with skip wires and arbitrary sharing. These are sufficient budgets and make no assumption that a small lift has a shallow circuit.

Exact corrections paid before a chain also pass to terminal supports by taking one-sided directional derivatives on exposures and linear price substitutions on projections. The derivative of a support is the support of its whole exposed face. A maximum keeps all winning slots in the derivative, with one slope per physical node. More generally, for a signed difference of supports with the stated line bound, a derivative restricted to a line is the pointwise limit of difference quotients with at most $M$ pieces. A continuous piecewise linear limit cannot have more pieces. Around each of its distinct breakpoints choose disjoint small intervals with a nonzero secant discrepancy on three fixed points, which must persist in the approximants. No finite-box approximation is differentiated.

## Verification

With `D` the ticket directory from the repository root, use

```sh
python3 -B "$D/basis.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Chord.lean")
```

[basis.py](basis.py) tests the integer left inverse, grid membership, approximation inside the ball and positive simplex weights with exact rational arithmetic at a test tolerance of $1/128$. All 272 displacements across cyclic choices of base word on the guarded five-bit face passed. Its seventeen words have affine dimension eleven and project to the four-bit target with one extra fractional image. The sixteen words in three independently arranged signed copies of five cut labels have dimension ten. All 240 tested displacements passed there. These are finite tests of the identities and estimates.

[Chord.lean](Chord.lean) checks the middle secant estimate from convexity's secant inequality, cancellation of the positive bisector scale, loss under inside approximation and the final quantitative contradiction on a flat piece. All four axiom reports with Lean 4.19.0 contain only `propext`, `Classical.choice` and `Quot.sound`. The calculus, construction, chain argument and counting of auxiliary bits remain hand proofs.

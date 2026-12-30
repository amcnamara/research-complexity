# Which negative lifts must leave an affine support?

**Candidate for `faces`.** Fix $`C_n+Q=R`$ after any paid deletion or redesign. Here $`C_n`$ is the hull of the singles and distinct unordered pair products of a binary word. Put $N=n+1$, $`D=\binom N2`$. A sufficient condition on $Q$ is that its edge directions lie in polynomially many linear spaces each missing at least $`n^{1+\delta}`$ dimensions for some fixed $`\delta\gt0`$. Their sum may be the whole space. Then **one** price exposes a face of $`C_n`$ projecting by retained labels onto $`C_m`$ for $`m=\Omega(n^\delta/\log n)`$, and exposes just a point on $Q$. Thus $R$ needs at least $`(3/2)^m`$ inequalities. The proof permits an arbitrary number of edges per space and gives a stronger version testing only certain edges.

In particular this excludes a polynomial positive lift opposite a linear image of a product of polynomially many arbitrary polytopes whose individual output dimensions are at most $`D-n^{1+\delta}`$. Their supports may have unrestricted depth. It also excludes a cheap positive lift when **one more** summand on the negative side has a shallow signed support, with the quantitative allowance below. The conclusion is an exclusion within a class. Existence of a polynomial pair outside the class remains open.

## Finite test after the choices

Allow nonempty real polytopes with

```math
C_n+K+S=R,\qquad Q=K+S.
```

Take $`2\le t\lt N`$. Use the cut coordinates on labels $`0,\ldots,n`$, the edges $0i$ being the singles $`x_i`$, and edges $ij$ having value $`x_i+x_j-2x_{ij}`$. This is an invertible linear change, with inverse given by halving the corresponding difference. Complementing all sides if needed shows that the target in these coordinates is the complete cut polytope. A signed $t$-block face refers to the exact target face in [the partition lemma](blocks.md), with all blocks nonempty.

Call an edge of $K$ eligible if it lies in the whole maximizing face $`F_K(u)`$ for **some** price $u$ exposing exactly such a target face. One may instead cover all edges, or all edges in maximizing faces at nonzero prices tying at least two winning target words. The latter suffices since $`t\lt N`$ and the target spans the ambient space. A cover assigns the direction of every eligible edge to at least one linear space $`V_s`$, fixed before the partition. Suppose their codimensions are at least $`128Nk_s`$ for integers $`k_s\ge t`$ satisfying

```math
\sum_s 4t^2\exp(-k_s/(16t))\lt1 . \qquad (3)
```

Then there is a single price $u$ and a principal selector $`\pi`$ keeping $m=t-1$ original bits such that

```math
\pi F_{C_n}(u)=C_m,\quad F_K(u)=\{z\},\quad
C_m+\pi F_S(u)=\pi F_R(u)-\pi z . \qquad (4)
```

**Proof.** Choose the partition using (3) so its direction space $W$ avoids every $`V_s`$ except at zero. Choose label zero as representative of its block and any one representative in each other block. Normalize signs to make these representatives positive. Signed block flips preserve the face. Restriction to the representatives followed by the inverse cut map is exactly the principal selector in the original coordinates.

In $`W^\perp`$ the exposing normals for this whole target face contain a nonempty open set, since all excluded cuts have a strict gap at the internal penalty. For each edge of $K$ outside $W$, orthogonality to it cuts a proper hyperplane there. Avoid this finite union within the open set. Every edge of $`F_K(u)`$ is an edge of $K$ lying in $W$, hence eligible and covered. Transversality forbids every such edge. Any positive-dimensional polytope has an edge, so $`F_K(u)`$ is a point. The entire face of a sum is the sum of the entire faces, since support deficits are nonnegative and add. Projection is linear. This proves (4), without a choice among the tied target words or a decoder of any auxiliary variables.

A product lift with independent factors and one affine output satisfies the edge-cover hypothesis if the linear images of the individual direction spaces do. On an exposed edge of the sum each factor face is a point or varies in the edge line, and some factor must vary. This also applies if the output has another presentation. In general the edge test requires **no** product decomposition. A direct test upstairs on a bounded lift can cover the nonzero images of its edges. The preimage of an exposed output edge is a face whose vertices project onto both endpoints, so edge connectivity supplies a nonconstant projected edge. Testing output edges directly allows unbounded lifts.

## Cost of the surviving support

For $`S=\{0\}`$ the new negative support is linear, at zero maximum depth. More generally let $`h_S`$ be computed exactly on every real price by a finite acyclic circuit of signed real affine gates and finite maxima. Count from inputs and constants, allow biases and arbitrary reuse, and let $d$ be maximum depth and $`B\ge1`$ bound the sum of $`\binom{f}{2}`$ over physical maximum gates of arity $f$, including repeated slots. After (4) take the one-sided derivative at $u$ in direction $`\pi^\top v`$. Each affine gate uses its linear part on the derivatives. Each maximum takes the maximum of derivatives over **all** slots winning at $u$. This follows inductively on each ray by the strict gaps of losing slots. Applying the same rule to the vertex forms shows the result is exactly $`h_{\pi F_S(u)}(v)`$. Shared gates keep one value, slots only shrink and the selector adds no comparisons. Adding back the translation uses a single linear form. If the original error is uniformly bounded over all real inputs, first evaluate at a positive multiple, divide by that multiple and take the limit to infinity to remove biases and obtain the exact homogeneous output with the same graph. No finite-box derivative claim is made.

For any lift of $R$ with $b$ inequalities add the equation setting the output price to its maximum. Compose its output with the selector and translation. This preserves $b$ even with unbounded fibers and free equations. Thus by the [reviewed exact depth theorem](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md) at `8cc0adacd0a635709d6830de6c9320275e05a665`,

```math
m\le d\left\lceil\log_2(2mB+1)\right\rceil+\log_{3/2} b . \qquad (5)
```

The point case needs just [Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), [journal](https://doi.org/10.1007/s00454-014-9655-9), on the translated ordinary lift. Taking $`k_s=\lfloor n^{1+\delta}/(128N)\rfloor`$ and $t$ a sufficiently small constant times $`n^\delta/\log n`$ meets (3) for polynomially many spaces. Nonvacuous asymptotic dimensions here require $`\delta\lt1`$, or one can use a fixed fractional codimension $cD$ with $`0\lt c\lt1`$ and get $`m=\Omega_c(n/\log n)`$ for a fixed polynomial list budget. In particular $`m\ge n^\alpha`$ eventually for every fixed $`0\lt\alpha\lt\delta`$ in the first case. Polynomial $b,B$ rule out $`d=o(m/\log m)`$. All asymptotic constants may depend on the fixed budgets.

**Making a price finite.** For an explicit bound with $F$ edges of $K$, use a basis of $`W^\perp`$ given by internal edge units and, within each cross block pair, differences of signed units against one fixed signed unit there. The signs are the products of the endpoint signs. Each basis column has sum norm at most two. Let $a$ count basis columns. Multiply the internal penalty by $2aF+1$ and add a combination of basis columns with coefficients in $`\{0,\ldots,F\}`$. The target has integral gap at least one before multiplication, so every such perturbation preserves it. Each unwanted tie removes at most a $1/(F+1)$ fraction by varying one coefficient. There is a common surviving price. The case $F=0$ needs just the penalty. The change back to original prices uses the transpose of a matrix with $O(D)$ nonzeros of magnitude at most two. Each resulting coefficient needs $`O(\log(2N)+\log(1+F))`$ bits. This is existential and charges no enumeration as an efficient construction.

If $K$ has a lift with $q$ inequalities then $`F\le 2^q`$ by distinct preimage faces and their tight sets. The same bound holds using a lift of $Q=K+S$, since distinct exposed faces of $K$ yield distinct faces of the sum. Indeed equality of two sum faces forces every decomposition of every point on that face to maximize each term at both prices. This gives both inclusions on the component faces. Hence the one price takes $`O(D(q+\log(2N)))`$ bits in this case. For polynomial printed rational lifts, finite optimum values and output vertices also have polynomial bit length by taking basic solutions after splitting free variables and introducing slacks, then using determinants. In (4) $z$ has this guarantee if $K$ itself has such a description, or use the untranslated equation with the full negative face. Real splittings alone carry no bit guarantee. With explicit outputs, the face equation has $O(D)$ entries, and copying the retained output costs $`O(t^2)`$ wires and no auxiliary inequalities. Neither the certificate spaces nor the supporting graph are obtained from a real lift here.

## An intrinsic consequence for the whole edge set

Take $K=Q$, $`S=\{0\}`$, and $`b\lt(3/2)^{t-1}`$. There exists a probability measure $`\mu`$ on eligible edge lines of $Q$ such that **every** real linear space $V$ of codimension at least $128Nk$, $`k\ge t`$, satisfies

```math
\mu(V)\le 8t^2 \exp(-k/(16t)). \qquad (6)
```

Here $`\mu(V)`$ counts lines contained in $V$. If $`128Nk\gt D`$ for all $`k\ge t`$ the estimate is vacuous but an eligible line still exists by the next argument. For each nonempty partition outcome use the generic perturbation above to avoid all edges outside $W$, without imposing a cover. There must be an edge left or (4) gives the forbidden ordinary lift. Choose one such line per outcome. Sample the partition experiment conditional on no empty blocks. If the right side of (6) is below one, (1) bounds the empty-block probability by less than $1/2$ as well. Membership of the chosen line in $V$ implies nontrivial intersection, so conditioning costs at most a factor two. Otherwise the bound is automatic. This one law works before $V$ is selected. In particular nonnegative fractional covers of those lines by subspaces also pay for their full weighted mass.

For a dictionary of $`M\ge2`$ fixed output vectors, suppose each eligible line is spanned by a combination of at most $s$ vectors. For $`1\le s\le D/2`$ there are at most $`M^s`$ ordered lists allowing repetitions. Use (3) with $`k=\lfloor D/(256N)\rfloor`$ when $`k\ge t`$. Necessarily

```math
s\log M+\log(4t^2)\ge k/(16t).
```

With polynomial $b,M$ choose $`t=\lfloor\log_{3/2} b\rfloor+2`$. Thus some eligible line needs $`\Omega(n/\log^2 n)`$ dictionary entries, or is outside the dictionary span. This applies, for example, to a polynomial printed list of columns of a lift's affine readout. Every lifted displacement realizing that line then changes at least this many coordinates. There is no assumption that distinct changes incur distinct inequalities.

## Paying for deletion and redesign

For $`Q=Q_0+H`$ and $`R=R_0+H`$, exact cancellation gives $`C_n+Q_0=R_0`$ by subtracting the same finite support in every direction. Nonempty compact convex sets are determined by their supports. Grant any such deletion at printed size. Independent product descriptions for $H$ and the remaining terms add their sizes, plus the output addition. When only the enlarged lifts are available, a separate residual lift budget for $`R_0`$ must be justified to use (5) there. No bound on the cost of Minkowski subtraction from an arbitrary lift is assumed. The theorem applies anew to **every** resulting identity with its actual positive cost. Thus (6) applies even after a redesign without any relationship between old and new negative edges. A lower bound merely on the support depth of the supplied common $H$ would not have this property.

The first missing implication is a reason that polynomial printed cost on both sides permits a residual decomposition with (3) and the shallow $S$ budget while retaining small positive cost. A general linear image of a coupled feasible set need not have such a product presentation. The [tests](tests.md) distinguish the supplied pyramid, the conflict face and the danger of imposing the cover on a redundant description.

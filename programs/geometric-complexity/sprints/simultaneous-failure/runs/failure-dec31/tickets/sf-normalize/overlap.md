# Charging a signed contact on a retained face

**NORMALIZE · structural lower bound · author evidence conditional on the joint record argument.** A physical multiplier tight on the positive side can have nonzero payment on the negative side. The payment may be constant while many opposite profiles vary. The part that can actually contribute to the smaller slack matrix is restricted by the intersection of two column spans. A group with zero intersection disappears. A group with a one-dimensional intersection costs at most two terms. More generally one can count oriented directions on the intersection, simultaneously for disjoint groups.

## 1. One joint minimum throughout

Use the [joint record argument](../../reports/2026-12-31-070739-joint.md) at `d00efc6852e8091bbf832cc349ca9b4cc3a0a8e6`. Let $j(n)$ minimize the joint nonnegative rank of the two complete blocks of $Q$ and $`R=C_n+Q`$ over all nonempty real polytopes $Q$. Here $`C_n`$ is the convex hull of all binary singles and unordered pair products. All supports use the same bodies and lifts before the prices. Physical inequalities count once per lift, equations are free, affine output, arbitrary real coefficients, unbounded fibers and redesign are allowed.

If the cubic bound fails, work on **one sequence of record lows** of $`j(n)/n^3`$ tending to zero, and put $s=j(n)$. Use only the joint class of [the minimum argument](normalization.md) at `b1c9622dd37546b3a21435f5d6c463856e921cd1`. It is nonempty by definition and each individual cost is at most $s$. The condition $`s+1\lt D^{3/2}`$ with $D=n(n+1)/2$ holds eventually. As the record argument explains, this suffices for the compactness proof and joint signed payments (4)–(5). No hypothesis $`V(n)\le s`$ is needed. The two physical lifts together cost at most $2s$. The pair can differ from the separate minimum used in [the price charge](valuation.md#3-same-sizes-arbitrary-padding-fresh-lifts). In particular, the separate cost increase in [the padding argument](padding.md#2-the-positive-obstruction-survives-every-iteration) does not transfer to this minimum.

The following calculation applies to every joint factorization $`U[V_Q\mid V_R]`$ of width $s+e$ with $`e\ge0`$. The signed lists at this chosen minimum are guaranteed at $e=0$. Select any common succession of faces and linear images leaving $`C'=C_{n-d}`$ up to translation, $`1\le d\lt n`$. Write $R'=C'+Q'$. Take generators for each final body and fixed original right columns $`Z_Q,Z_R`$ on preimages, as in the report. If necessary absorb translations into the outputs. Pull the final support rows back by the procedure in that report. In particular there is **one** matrix $P$ of nonnegative row combinations such that, writing $L=PU$,

```math
                     [S'\mid T']=L[Z_Q\mid Z_R].
```

The rows suffice for the final relative facets with affine hulls enforced. Write $`H'(c)(w)=h_{C'}(w)-w\cdot c`$ for a target slack. Define $I$ to be any set of coordinates vanishing on all columns of $`Z_R`$. It can include the support of every $`U^\top f\ge0`$ giving zero on each of those columns. The individual $f$ may be signed. Use the same restriction and the same chosen columns for the entire union.

## 2. A direct charge on one-sided zeros

For any subset $`B\subseteq I`$ and its complement $J$ in the **whole** coordinate set put

```math
 E_B=\mathop{\mathrm{span}}\nolimits L_{*,B}\cap \mathop{\mathrm{span}}\nolimits L_{*,J}.
```

For a subspace $E$ of the final price-row space write $`\rho(E)`$ for the number of distinct positive rays of nonzero coordinate evaluations restricted to $E$. These are linear forms on $E$. Two opposite forms count separately. Thus $`\rho(0)=0`$, and $`\rho(E)\le2`$ in dimension one. The quantity can be large even in dimension two.

For **every** collection $`\mathcal B`$ of disjoint subsets of $I$,

```math
 \sum_{B\in\mathcal B}\max(0,|B|-\rho(E_B))-e\ \le\ s-j(n-d)\ \le\ 3ds/n .                                    \qquad (16)
```

In particular all groups separated linearly from their complements can be charged in full. One-dimensional intersections cost at most two per group even when the full factorization has arbitrarily large nullity. This argument uses neither the number of times a multiplier occurs nor the amount of its slack payment.

**Proof.** Denote the contribution on the opposite columns by $`M=L_{*,B}(Z_Q)_{B,*}`$ and that of the other coordinates by $`N=L_{*,J}(Z_Q)_{J,*}`$. Choose any single $`c\in C'`$. For each generator $`q_i`$ of $Q'$, take a convex combination of the selected $R'$ generators giving $`r_i=q_i+c`$. The same combination of $`Z_R`$ is zero on $B$. The slack vector $`t_i`$ of $`r_i`$ therefore lies in the span of $`L_{*,J}`$. Since $`t_i=M_i+N_i+H'(c)`$ with the **same** $H'(c)$ for every column, we have

```math
                 M_i-M_j=(t_i-t_j)-(N_i-N_j)\in E_B.                       \qquad (17)
```

Every row of $M$ has minimum zero on the $Q'$ generators. Indeed $M,N$ are nonnegative, and their sum is an actual support slack with a maximizing generator. If a coordinate evaluation vanishes on $`E_B`$, its row of $M$ is constant by (17) and therefore zero. If two evaluations are positively proportional on $`E_B`$, their rows are proportional with that same factor up to an additive constant. Both minima are zero, so that constant is zero. Keep one row for each such ray and recover its whole class by nonnegative multiples. This proves $`\mathrm{rank}_+(M)\le\rho(E_B)`$. The other block of this contribution is zero.

Choose the smaller of this width and the old $`|B|`$ for each group. Add these nonnegative contributions and leave the other terms alone. The smaller joint matrix has width at most $s+e$ minus the sum of savings. This proves (16) by the record inequality. The spans are computed on the original list for this restriction, so the simultaneous replacement does not require the other groups to survive unchanged.

## 3. Before the projection, for actual tight witnesses

Suppose $I$ is the union of supports of $`U^\top f\ge0`$ tight on all selected original $R$ preimages. This includes the relevant [signed witnesses](normalization.md#3-two-signed-lists-with-exact-price-balance) whenever they have the indicated common face. Then for each group we can also intersect $`E_B`$ with

```math
             P\left(\mathop{\mathrm{span}}\nolimits U_{*,B} \cap \mathop{\mathrm{span}}\nolimits U_{*,J}\right).        \qquad (18)
```

In this refinement the preimages of $Q'$ may be reselected once. There is no claim about all original preimages of a projected point.

To prove it, keep a finite subfamily covering $I$. For each $f$, the price $`p=W^\top f`$ satisfies $`f^\top h_R\ge h_R(p)`$ by positivity on every original slack column. Equality on the selected points forces them all to maximize $p$. Thus the sum of these prices exposes their common intersection of maximizing faces on $R$.

The succession of restrictions lifts back to faces of the three original bodies with a common final map. Indeed a face of an image pulls back to a face and each later price can be imposed within an earlier face. Each stage preserves the summand identity, by additivity of support and equality in both summands. Within these retained original faces intersect further with the maximizing face of the sum price on $R$. All selected $R$ preimages survive, so their projected hull still gives $R'$. The new $`Q,C_n`$ faces still project onto all of $Q',C'$ respectively. Their images are contained in the old ones and the sums agree, so the two nonnegative differences of supports add to zero at every price.

Now choose one preimage in the new negative face for each $`q_i`$, and a single target point in the new target face. All their original sums maximize every one of the witness prices. Every right lift of these sums vanishes on $I$ because each physical product is nonnegative and their tested sum is zero. Apply (17) **upstairs** with this fixed target point and then apply $P$. The new negative preimages serve all groups at once. This gives (18).

In particular the dimension in (18) is bounded by $`\mathrm{rank}(U_{*,B})+\mathrm{rank}(U_{*,J})-\mathrm{rank}(U)`$, which is at most $`s+e-\mathrm{rank}(U)`$. Full column rank deletes all of $I$. With nullity one the entire union costs at most two terms. One cannot assume either hypothesis for a minimizing lift.

## 4. Padding and what would decide the question

At the joint minimum the same inherited $U$ serves every $`Q_\tau=Q+\tau R`$, $`R_\tau=(1+\tau)R`$ with $`\tau\ge0`$ by [the joint padding calculation](padding.md#3-how-much-of-the-positive-body-can-the-joint-factors-remove) at `a5a117e262f43c3948555fdea6af99d6d7c4c53e`. On a retained face one can use the scaled positive generators, so their zero sets persist. The extra negative columns use sums of a retained negative column and $`\tau`$ times a retained positive one. On $I$ this keeps the negative entries exactly, with possible repetitions. In particular scaling the positive body cannot dilute this opposite payment. Signed contacts tight on $R$ stay tight on its positive scaling and have unchanged gaps on $`Q_\tau`$. Fresh factors must be tested anew at their actual width, with $e$ paid in (16). The left spans of different choices cannot be pooled.

A saving of $`c d n^2`$ after $e$ in (16) on one restriction per record, with $`c\gt0`$ absolute, would force $`j(n)\ge c n^3/3`$. The two missing facts are concentration of enough signed contacts on a common retained face and control of the directions in (17). A large payment at one price forces neither. The square example in the [joint report](../../reports/2026-12-31-070739-joint.md#the-unresolved-charge) explains why a bound by affine dimension alone is unsound. [CERT, Section 1](../sf-cert/retention.md#1-which-loss-would-prove-the-lower-bound) at `de3495b9f0af30bcaf9de9f3e2640aabefcf14cf` studies products disappearing on both sides. Equation (16) pays the effective cost of those still present on the opposite side using their contribution to the final matrix.

[Overlap.lean](Overlap.lean) checks the difference identity row by row, the zero and proportional row implications and the budget arithmetic. Lean 4.19.0 with [the pinned dependencies](normalization.md) prints only `propext`, `Classical.choice` and `Quot.sound` on all four declarations. The geometry, subspaces, rank compression, records and asymptotic implication are hand arguments. There is no independent verdict on this note or the joint report.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-normalize
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Overlap.lean")
node graph/github_math.cjs "$d/overlap.md"
```

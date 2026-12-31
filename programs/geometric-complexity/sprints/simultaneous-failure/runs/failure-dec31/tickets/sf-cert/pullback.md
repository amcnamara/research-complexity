# The strongest universal linear certificate only needs the positive body

**CERT · structural lower bounds · author proof.** Fix the correlation polytope $C=C_n$ and $D=n(n+1)/2$. Write $R=C+Q$ for any nonempty real polytope $Q$ in the same space. Let $a,b$ count inequalities in arbitrary real lifts of $Q,R$ respectively, with free equations, affine outputs and possibly unbounded fibers. The lifts are fixed before the prices. The [sprint question](../../../../SPRINT.md) remains open.

A test on a nonnegative matrix $M$ is a real linear functional $L$, with arbitrary signs, satisfying

```math
 L(uv^\top)\le 1\qquad\text{whenever }u,v\ge0,\quad uv^\top\le M.
```

Write $\tau(M)$ for the supremum of $L(M)$ over tests. Every nonnegative factorization of width $r$ proves $L(M)\le r$ by addition. This is the self-scaled bound $\tau_+$ of [Fawzi and Parrilo, v1, Definition 2, (8) and Theorem 2](https://arxiv.org/pdf/1404.3240v1#page=6).

Use the [full matrix](../sf-matrix/proof.md) of `sf-matrix` at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a`, with all words, all listed translations and a finite price set containing the relative facet normals of the three bodies. Write $J(Q)$ for its test supremum. Write $F(R)$ for the test supremum on the facet-by-vertex slack matrix of $R$. Then

```math
 \boxed{\displaystyle \inf_Q J(Q)=\inf_Q F(C+Q).} \qquad (1)
```

The equality concerns lower certificates. It makes no assertion that the test supremum equals extension complexity. It also holds for any fixed full-dimensional target polytope in place of $C$, using its vertices.

## Quantitative implication for a given pair

For $t\ge0$ use the [padding test](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9`, with $Q_t=Q+tR$ and $R_t=(1+t)R$. Its combined budget is at most $a+2b$ by the product and dilation rules. For **every** test of value $V$ on the full padded matrix, there exists a test on the original $R$ facet slacks giving

```math
 b\ \ge\ F(R)\ \ge\ V-\frac{a}{1+t}. \qquad (2)
```

Here the second test may depend on the first. The estimate is uniform over the added prices, scales, all representations by generating lists and all choices of signs, even ones changing with $t$.

**Reducing the rows and columns.** If $M'=UMV$ for nonnegative $U,V$, pulling a test back by the same map preserves its value. Each dominated product maps to a dominated product, including zero. This is the mechanism behind [Fawzi and Parrilo, Theorem 3](https://arxiv.org/pdf/1404.3240v1#page=9). Thus duplicated rows or columns and their nonnegative combinations cannot improve a test.

Take as rows the outward facet normals of $R$, a full-dimensional body. Its normal cones also serve $R_t$. Every extra price is a nonnegative sum of facet normals tight at a maximizing vertex of $R_t$, by the normal cone description. On decomposing that vertex into a point of $C$ and a point of $Q_t$, both points maximize each such normal. Hence the same coefficients recover both blocks of the row, including on ties. This is the row argument of `sf-matrix`, §1. The columns of each block are slacks of a generating list of its body. Any other generating list gives convex combinations, fixed before the row is read, in both directions. This also handles redundant columns, affine hulls, and a point as the negative body. In particular $J(Q)$ is independent of the choices and $J(Q)\ge F(R)$ by retaining the positive block.

**Paired vertices.** For each vertex $r$ of $R$ write $r=c_r+q_r$ with $c_r\in C$ and $q_r\in Q$. Every price maximizing at $r$ maximizes at both points separately. Thus $q_r+tr$ maximizes that price on $Q_t$. As every price has a maximizing vertex of $R$, these points generate $Q_t$ by equality of supports. No simultaneous choice of lift preimages across the two blocks is needed.

Let $A$ denote the slacks of $r$ on $R$ and $B$ those of $q_r$ on $Q$, on the same facet rows. We have $0\le B\le A$ because $A-B$ is the target deficit at $c_r$. Use the above negative list and the positive list $(1+t)r$. After division by $1+t$ the joint matrix is

```math
 [\,(1-s)A+sB\mid A\,],\qquad s=\frac{1}{1+t}. \qquad (3)
```

**Pulling back the functional.** Write the reduced test as $(N,P)$, acting by addition on the two blocks. For any dominated nonnegative product $X\le A$, the concatenation $[(1-s)X\mid X]$ is one admissible product in (3). For any such product $Y\le B$, the concatenation $[Y\mid0]$ is also admissible since $B\le A$. Therefore $G=(1-s)N+P$ is a test on $A$ and $N$ is a test on $B$. Linearity gives the exact accounting

```math
 V=G(A)+sN(B). \qquad (4)
```

By ordinary support duality, $B$ has a nonnegative factorization of width at most $a$. Each price uses one optimum multiplier and each $q_r$ one fixed lift point. Hence $N(B)\le a$ even if the coefficients of $N$ are unbounded below. Applying support duality to $A$ gives (2). The two different product challenges are legitimate because the test must accept **every** dominated product, even those absent from the actual factorization.

**Conclusion.** For fixed $Q$, $F(R)\le J(Q_t)$ by the positive block and invariance under scaling. By (2), $J(Q_t)\to F(R)$ as $t\to\infty$. Taking infima proves (1) without exchanging a limit and an infimum. In particular a uniform certificate $V\ge cD^{3/2}$ on the joint matrices forces $b\ge cD^{3/2}$ for every pair, with no constant loss. If a certificate argument assumes a putative sequence $a+b=o(D^{3/2})$, even $t=1$ preserves this hypothesis and the loss $a/2$ is negligible. The reduction works after arbitrary replacements and for separate factors. It leaves the first missing inequality $\inf_Q F(C_n+Q)\ge cD^{3/2}$ itself to prove.

## Checks and comparison

For a point $Q$, $B=0$ and the positive body is a translate of $C$. At $t=0$ the two tests in (4) are simply the two individual block tests. The [signed price control](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md) at `4508d253cdbcad025c179c64da823afbc0fe6a4b` already disallows a universal cubic certificate confined to its prices, by its quadratic width bound on all translated columns. The reduction retains all facet rows. It requires no upper cap on any off-target entry.

The [earlier perturbation estimate](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/hamming-prior/limits.md) at `fb49aba9fee50b82df8d2279cea5fccca5e54110` uses domination to control tests varying with the perturbation. Here the paired vertices give an exact two-block identity for all prices and transfer the universal threshold. [Fawzi and Parrilo](https://doi.org/10.1007/s10107-015-0937-7) supply the test, and [Pelleriti and Pokutta, v2, §5](https://arxiv.org/pdf/2612.14834v2#page=29) separate it from nonnegative rank on spanning tree tables. No rank separation for the present family follows from theirs. The argument above is direct. Priority and independent review are open.

[Charge.lean](Charge.lean) checks the two product challenges and (4) for linear maps on real arrays, plus the scalar inference in (2). Both axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The geometry, linear maps for changing lists, support duality and limiting argument are hand proofs. Replay from the repository root with Lean 4.19.0.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-cert
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Charge.lean")
node graph/github_math.cjs "$d/pullback.md"
```

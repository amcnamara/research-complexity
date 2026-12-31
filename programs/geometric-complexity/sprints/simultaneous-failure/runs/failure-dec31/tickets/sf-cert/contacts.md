# What a linear lower bound can charge to the target

**CERT · author theorem for the unrestricted certificate question.** In the [sprint](../../../../SPRINT.md), let $`C=C_n`$, $Q$ be any nonempty polytope in the same real space, $R=C+Q$, and $a,b$ the two inequality counts. Use the [signed tests](pullback.md) at `3324fb7bf48fa2039365502fc37fd705236f1232`. They charge at most one to each nonnegative product dominated by the tested matrix. Write $`\tau`$ for the supremum of their values. The costs count each physical inequality once, with arbitrary affine projection, free equations, unbounded fibers and unrestricted choice of lifts before the price.

**Result.** The contribution of the correlation slacks to such a certificate, uniformly over all dilations of the addition, is exactly a test on **maximizing translations**. In that test product values at all other cells must be allowed to grow without limit. This applies even to signed weights chosen after seeing the scale, bodies and extra prices. It yields a necessary and sufficient condition for a universal cubic linear certificate and an obstruction to charging the target alone. The cubic lower bound itself is open.

## 1. The contact test

Use the facet normals of $R$ as rows. Write $`q_j`$ for all vertices of $Q$ and $p(x)$ for the vector of singles and distinct pair products of each binary word. The columns in the first block are indexed by $j$, and those in the second by $(x,j)$. Set

```math
 \begin{aligned}
 S_{wj}&=h_Q(w)-w\cdot q_j,& H_{wx}&=h_C(w)-w\cdot p(x),\\[0pt]
 B&=[S\mid (S_{wj})_{w,(x,j)}],&
 A&=[0\mid (H_{wx})_{w,(x,j)}],\\[0pt]
 M_t&=tB+A,\qquad t\ge1,&
 Z&=\{e:B_e=0\}.
 \end{aligned}
```

Thus $`M_t`$ is the full table for $tQ$ and $C+tQ$. A cell $e$ belongs to $Z$ precisely when its translation maximizes the row price. On these contacts retain **all** target words, losing or tied. Define

```math
 G(Q)=\sup_{\ell}\ \sum_{e\in Z}\ell_e A_e,\qquad
 \sum_{e\in Z}\ell_e X_e\le1
 \quad\text{for every } X=uv^\top,\ u,v\ge0,\ X_e\le A_e\ (e\in Z).
 \qquad (5)
```

Every translated column uses the same row factor. There is **no constraint off** $Z$ beyond nonnegativity and being the same product. The first block can be dropped in (5), since its contact caps are zero and its column factor can always be zero. Zero extension of the weights yields a test on the positive block at every $t$. In particular $`b\ge G(Q)`$. Write $`F(Q)=\tau(B)`$, equivalently the test supremum on the slacks of $Q$ alone. The repeats are immaterial and $`a\ge F(Q)`$.

**All price and column choices.** Exactly the same facet list works for every $`t\gt0`$. Indeed, the dimension of $`F_C(w)+tF_Q(w)`$ is the dimension of the sum of the two direction spaces, independent of $t$, where $`F_X(w)`$ denotes a maximizing face. For any other price use a nonnegative combination of these facet normals tight at one maximizing point of $R$. That point decomposes into common maximizers of the summands on the constituent normals. Thus the combination works simultaneously on $A,B$. The row argument is in [MATRIX, section 1](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a`. Extra translations are convex combinations of vertices, keeping $x$ fixed. Any generating list contains the vertices.

Consequently the same nonnegative row and column maps recover the expanded $A,B$ separately. On any expanded contact, **every** source cell with positive coefficient is a contact because $B$ is nonnegative. A product admissible in (5) maps to an admissible product there. Pulling weights back therefore preserves the contact score and validity. The reverse restriction uses zero weights on the extra cells. For full tests the pullback preserves both the total score and the contribution of $A$. This is why an arbitrary choice of extra prices and lists **at each scale** cannot escape the finite argument below.

## 2. Exact limiting contribution with arbitrary signs

Write $`L(X)=\sum_e L_e X_e`$. Among all tests on $`M_t`$ with nonnegative total score, let $`U_t`$ be the supremum of $L(A)$. Then

```math
 \boxed{\displaystyle \lim_{t\to\infty} U_t=G(Q).} \qquad (6)
```

The lower inequality holds at each $t$ by extending a nonnegative-scoring contact test. For the reverse take any sequence tending to infinity and any such tests along it. Set coefficients of zero cells of $`M_t`$ to zero. This changes neither score nor validity. If the table has $m$ cells, then

```math
 L_e(M_t)_e\le1,\qquad |L_e(M_t)_e|\le m+1
```

at each cell. The first follows by testing the product supported only at that cell with its exact entry. The second follows by summing the other upper bounds and using the nonnegative total. In particular negative coefficients cannot hide unbounded cancellation after entrywise weighting.

All remaining coefficients lie in the fixed box $`|L_e|\le(m+1)/(A_e+B_e)`$, and those off $Z$ tend to zero. Take a convergent subsequence. For each **fixed** nonnegative product $X$ satisfying the contact caps, every off-contact entry eventually satisfies $`X_e\le tB_e+A_e`$, since there are finitely many cells. Thus $`L(X)\le1`$ eventually. Passing to the limit gives a valid test in (5). The subsequence was chosen before $X$ and no uniform bound on possible $X$ was used. The limit of $L(A)$ is the score of that contact test. Any sequence exceeding $G(Q)$ by a fixed positive amount would contradict this conclusion, proving (6).

In particular this result includes tests annihilating the common shift, $L(B)=0$, with nonnegative value. The supremum of their total scores also converges to $G(Q)$, by the same contact extension and (6). Exact cancellation by the weights cannot use any hidden contribution from unbounded off-contact entries in this limit.

## 3. The unrestricted lower-bound criterion

For $J(Q)$ the full test supremum in [the first result](pullback.md), let $`J_\star=\inf_Q J(Q)`$ and $`K_\star=\inf_Q(F(Q)+G(Q))`$, at each fixed size. Then

```math
 \boxed{\displaystyle K_\star/2\ \le\ J_\star\ \le\ K_\star.} \qquad (7)
```

Indeed $`J(Q)\ge\max(F(Q),G(Q))`$. Conversely $`X\mapsto L(tX)`$ is a test on $B$ whenever $L$ is a test on $`M_t`$. Hence every nonnegative score satisfies

```math
 L(M_t)\le F(Q)+L(A)\le F(Q)+U_t.
```

Use $`J_\star\le J(tQ)`$, take the limit superior with $Q,n$ fixed, and finally take the infimum over $Q$. No assumption on the size of the off-contact losses or any uniform convergence in $n$ enters.

Thus a bound $`F(Q)+G(Q)\ge cD^{3/2}`$ for every $Q$ would prove $`a+b\ge cD^{3/2}`$ directly, or give a single test worth at least half that. Conversely **any** universal cubic test for the full matrix forces this sum bound. By [the positive-only transfer](pullback.md), $`J_\star`$ is also the infimum on $C+Q$ alone. These are implications about a method of proving lower bounds. They do not identify either infimum with the least physical size.

**Where the budget enters.** On a hypothetical sequence $a+b=o(D^{3/2})$, one has $`F(Q)\le a`$ and $`G(Q)\le b`$ on the same bodies. Even if the full-certificate argument assumes this budget, the stress test at every $`t\ge1`$ preserves it. Indeed $C+tQ=R+(t-1)Q$ costs at most $a+b$ using the original lifts and the cost of $tQ$ remains $a$. Thus for a proof claiming a uniform constant $c$ on that sequence and its dilations, (6) requires a contact test of supremum at least $cD^{3/2}-a$. Equivalently one can choose a single scale separately at each size with $`U_t\le G(Q)+1`$, before the choice of test. The combined accounting is at most $2a+b$. There is no exchange of independently chosen witnesses across sizes. Replacing lifts, the [other padding direction](pullback.md) and separate factors are all allowed.

## 4. One adverse product at a changing maximizer

Let $`I_j`$ be the set of rows maximizing at $`q_j`$ in the facet list of $R$. Put $`d=\max(1,\max_j|I_j|)`$. Every real weighting of the contacts with positive score $V$ admits a single product satisfying the contact caps and scoring at least $V/(4d)$. In particular

```math
 G(Q)\le4d. \qquad (8)
```

Mark each row independently with probability $1/(2d)$. Use its mark as row factor. At a column $(x,j)$ set the column factor to zero unless exactly one member $i$ of $`I_j`$ is marked and the weight at $(i,x,j)$ is positive. In that case use $`H_{ix}`$ as column factor. Take zero on the first block. On every contact the product is zero or that exact target entry, with no negative weight contributing. For each positive-weight contact, the probability that its row is uniquely marked among $`I_j`$ is at least $1/(4d)$, by conditioning on its mark and using the union bound on the other rows. The expected score is at least the asserted amount, hence some one product attains it. The uncapped cells are essential.

For example, on any simple full-dimensional $Q$ whose normal fan refines that of $C$, $d=D$. Each cone of maximizing prices for a vertex of $Q$ lies in a cone for a vertex of $C$. Adding supports therefore keeps the fan of $Q$ unchanged. Equivalently, every vertex cone of $Q$ is a vertex cone of the sum by simultaneous maximization, and these cones already cover price space. There are exactly $D$ incident facets per vertex. Such refinements exist by the generic facet perturbation argument of [the local incidence proof](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/incidence.md) at `22cc23392be8a8e262e0ec59a5f2b373c78cb35a`, section on covering cones. For that geometric observation one keeps the normals of $C$ fixed. A sufficiently small generic change of support numbers makes each tight set independent, and by boundedness and finiteness every new tight set was tight somewhere before. Thus each new cone lies in an old one. **No cheapness of such a refinement is assumed or obtained.**

This rules out a universal cubic certificate annihilating the added slack even with arbitrary signs, arbitrary prices, every translation and unrestricted choice of the weights at each scale. More generally on these fans, a full test worth $cD^{3/2}$ at all scales would already force $`F(Q)\ge cD^{3/2}-4D`$. The remaining lower-bound question is to force that cost from the addition whenever its contacts are too weak, including fans with many incident facets. A low contact score alone is no counterexample to the sprint decision.

## 5. Controls, provenance and verification

* For a point $Q$, every entry is a contact. For example use one selector and $k=n-1$ data bits with the sprint prices, all selector-one columns and their subset labels. Disjoint entries equal one, single hits equal zero. The valid-set argument of [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) allows at most $2^k$ disjoint entries in the support of a dominated product. Weight each of the $3^k-2^k$ disjoint entries with nonempty row by $2^{-k}$. This gives $`G(Q)\ge (3/2)^k-1`$. Extra rows pull back as above.
* On the [signed split prices](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md) at `4508d253cdbcad025c179c64da823afbc0fe6a4b`, the known joint width on those prices caps the corresponding restricted contact test too. The [capped comparison](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/caps.md) at `3e28deb14438430c7361ed2b2c5d4d914af62aa8` controls an intersection layer by clipping products. Here every fixed product eventually satisfies all omitted bounds, without clipping the products or the test.
* [ENTROPY, second interpretation](../sf-entropy/capacity.md) at `aaad3ebaa2093434e2de64d256f37c24597ee20d` gives the information comparison with the self-scaled bound, including the warning about a prescribed number of factors. That comparison is separate prior work here. Equations (5)–(8) are about signed linear certificates only.
* [Contact.lean](Contact.lean) checks the signed bound, compact subsequence, vanishing off contacts, preservation of any fixed lower score and eventual legality for every fixed product. It allows any fixed family of challenges, using the single-cell upper bounds separately. Both axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The passage to suprema, geometry, isolation argument and asymptotic implications are hand proofs. Exact finite checks are in [checks.py](checks.py). These check 21,844 combinations of marks and contact sets, five missing cross entries up to $2^{1024}$ and 144 row and column mixtures. The small arrays test the inequalities and do not represent general polytopes. No independent verification or priority claim.

**Literature coverage.** Local lexical and semantic searches covered self-scaled bounds, partial nonnegative matrices and perturbations. I compared [Fawzi and Parrilo, v1, Definition 2 and Theorem 3](https://arxiv.org/pdf/1404.3240v1#page=6) and [Kaibel and Weltge, v6](https://arxiv.org/pdf/1307.3543v6#page=3) and checked references and citations under both preprint and [first journal](https://doi.org/10.1007/s10107-015-0937-7) and [second journal](https://doi.org/10.1007/s00454-014-9655-9) identifiers. The offline index reports arXiv metadata through 29 December 2026, S2AG CS through 10 November, Crossref to arXiv through July and selected OpenAlex updates. The cumulative local shard flagged staleness. Citation links, editions and current web results are incomplete. The extra step here is the converse passage to contact constraints under dilation, including a signed test that varies with the dilation.

Replay using the checkout's Lean 4.19.0 toolchain.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-cert
python3 -B "$d/checks.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Contact.lean")
node graph/github_math.cjs "$d/contacts.md"
```

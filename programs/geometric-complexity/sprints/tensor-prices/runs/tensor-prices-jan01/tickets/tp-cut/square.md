# The price of four readings of the same table

CUT · [Transfer](../../../../../../OBLIGATIONS.md) · author candidate. Work on the [direct model](../../../../../objective-mixtures/MODEL.md) and [price](../../../../TRANSFER.md) at `4529bbda0f9b89ce95cd552baaf13095d3828b3b`. No external tensor theorem is needed.

**Decision.** One law can charge alternatives using incompatible cuts. In the example below the answer is exactly $`4\sqrt{c(S)}`$. The same argument puts a ceiling on a class of such transfers. Every test obtained by a positive linear map with its full rank-one cost charged, however nonlocal the map, gives at most the original numerical cover bound $c(S)$ on width. This extends to independently calibrated multilinear maps and to networks priced by the cuts they cross. It does not bound the price of every exact representation.

## A dual that survives overpayment

Use all positive cut weights normalized to sum to one, dropping cuts of weight zero. All arrays here are finite. For each cut $C$ take a nonnegative array $`z_C`$ satisfying

```math
 \sum_e z_{C,e} R_e\le 1 \qquad
 (0\le R\le X,\ \mathrm{rank}_C R\le 1).
```

Call this set $`D_C(X)`$. No restriction on a coordinate with $`X_e=0`$ is needed. Then the numerical price in the brief has the formula

```math
 F_w(X)=\max_{z_C\in D_C(X)}\sum_e X_e\prod_C z_{C,e}^{w_C}. \qquad (1)
```

For a fixed law $P$ supported on positive entries, its loss on cut $C$ equals the maximum over $`z_C`$ of

```math
 \sum_{e:P_e\gt 0} P_e\log_2\frac{X_e z_{C,e}}{P_e}.
```

Indeed, for any $`R\in K_C(X)`$ positive on that support, Jensen bounds the mean log of $`R_e z_{C,e}/P_e`$ by zero. At an optimal $R$ for the loss, set $`z_{C,e}=P_e/R_e`$ on the support and zero elsewhere. Such an $R$ exists by compactness and the availability of singleton atoms. The one-sided derivative of the loss toward each atom $A$ is nonnegative, giving $`\sum_e z_{C,e} A_e\le1`$. This attains equality. Now take one supremum over $P$ and all the duals together. At fixed duals the maximizing probabilities are proportional to the summands of (1), by Jensen. All-zero scores can be discarded for nonzero $X$. Singleton tests bound the relevant dual coordinates, so the maximum exists. For zero $X$ both sides are zero. The one-cut version is ordinary fractional covering duality, with cost $c(X)$ as in [Section 2](../../../../TRANSFER.md#2-a-price-that-allows-different-cuts).

For any nonnegative arrays $`Y_s`$ and nonnegative numbers $`t_s`$,

```math
 Y_s\le X\ \text{for all }s,\qquad \sum_s t_sY_s\ge X
 \quad\Longrightarrow\quad F_w(X)\le\sum_s t_s F_w(Y_s).                \qquad (2)
```

Every dual in (1) remains feasible for each smaller array. Multiply the covering inequality by the same product of dual coordinates at each entry and sum. This uses no monotonicity of the price under arbitrary entrywise decrease. Such monotonicity would fail already for the identity inside the all-ones matrix.

## A sharp comparison with incompatible cuts

Fix any nonzero matrix $S$ and adjoin one null row and column with zero entries. At the four corners $A,B,C,D$ place indices $i,j,k,l$ respectively, with $i,l$ row indices and $j,k$ column indices of this extension. Take two cuts $`AB\mid CD`$ and $`AC\mid BD`$ with weights $p,1-p$ in the open unit interval. Use the **untagged** tensor

```math
 X_{ijkl}=S_{ij}+S_{ik}+S_{lj}+S_{lk}.
```

It includes tuples where all four terms pay. Each term is rank one on one cut. On the other cut its price is $c=c(S)$, since adjoining dummy coordinates and repeating rows or columns preserve this cover cost by restriction and replication. A nonzero rank-one flattening has loss zero at every law, so (2) gives the upper bound in

```math
 F_w(X)=2c^p+2c^{1-p}\le 2 b^p+2 b^{1-p},\qquad b=\mathrm{rank}_+(S). \qquad (3)
```

For the lower bound keep scores only on tuples where just the two ends of one edge are non-null and that edge pays. At either cut, a dominated rank-one array can be positive on at most one of the four groups of these tuples. In fact two distinct internal edges lie on opposite sides, so one exchanged tuple is entirely null. An internal and a crossing edge have an exchange leaving a single non-null index. Two different crossing edges exchange to two rows or two columns. In all cases at least one exchanged value vanishes, contradicting the rank-one product identity.

Take an optimal one-cut dual $z$ for $S$. On an isolated edge use $z$ on its crossing cut and $z/c$ on its internal cut. Set the other scores to zero outside these four groups. On the crossing cut a restriction to this edge is dominated rank one. On the internal cut entrywise domination suffices since $`\sum S_{ij} z_{ij}=c`$. The exchange argument therefore makes both duals feasible. The edge contributes $`c^\alpha`$ in (1) when its crossing weight is $`\alpha`$, proving (3). In particular at equal weights one common law chooses an edge uniformly and then samples $`(i,j)`$ with probabilities $`S_{ij}z_{ij}/c`$ there. Independent optimizations would give $`2+2c`$ on each cut, strictly too high when $`c\gt1`$.

**A numerical test.** For the matrix with diagonal one and both other entries $`0\lt d\lt1`$, any dominated atom has diagonal sum at most $`1+d^2`$, by the product identity and $`(1-R_{11})(1-R_{22})\ge0`$. The outer products of $`(1,d)`$ and $`(d,1)`$ with themselves, each given weight $`1/(1+d^2)`$, cover. Thus $`c=2/(1+d^2)`$. The support price of the square stays four. The numerical price at equal weights is strictly larger and varies with $d$.

For the sprint take all rows at the vertices of the closed optimizer cells of one fixed real $Q$, including ties, and all paired columns $`(x,q)`$, even losers and coincident sums. Each edge uses this *same* table with the *same* factor dictionary. No input index is copied to another site. Each addition uses four alternatives and each crosses just one cut. Equation (3) at equal weights gives $`F_w(X)\le4\sqrt b\le4\sqrt{a+b}`$, where $`a=\mathrm{xc}(Q)`$. The null extension is a pair of local zero paddings. All other mixture rows follow by convex interpolation on their cells. This works for the cover too, since interpolation preserves rank one, individual domination and aggregate coverage. Finite restrictions suffice for all prices used here.

## How far positive placements can go

Fix $S$ and allow the choice of maps, sites and weights to depend on it. They stay fixed during the following substitutions.

1. Let $L$ be **any** nonnegative linear map from the table to a placed tensor. Let $K$ bound $`F_w(LU)`$ on every nonnegative rank-at-most-one $`U\le S`$. For a cover of $S$, positivity and linearity transport both inequalities of (2). Hence $`F_w(LS)\le K c(S)`$. Even the best such ratio for $`K\gt0`$ is exactly $c(S)$ if arbitrary placements are allowed. Put $S$ on opposite corners $A,D$ across both cuts, multiplying by separate all-ones vectors at $B,C$. Both losses then use the same flattening up to repetition. The sharp bound with genuinely alternating cuts and charge $`4\sqrt b`$ is witnessed separately by (3).
2. For a positive multilinear map on $d$ occurrences, test **independently** substituted dominated rank-one matrices in all slots and let $K$ bound every output price so obtained. Then $`F_w(L(S,\ldots,S))\le K c(S)^d`$. Use products of cover weights. Each substituted output is at most the original. Their weighted sum is the map applied to the covering sum in every slot and therefore dominates the original. The same proof uses different source tables and the product of their cover costs. It does not suffice to test just identical rank-one arguments. Reusing a computed array in two multiplicative slots still contributes twice in this bound.
3. For a sharper crossing charge, suppose a term is formed from matrices on edges, local nonnegative tensors, equality labels and nonnegative linear maps acting separately at the sites. Local maps include contractions with fixed tensors at one site. On each cut, noncrossing data are local to its two sides. Use products of covers for the crossing matrices only, and charge each equality with $q$ labels meeting both sides once at $q$. Applying the two local maps gives a dominated cover across that cut, since a product of rank-one matrices is rank one. Thus the term costs at most
```math
 \prod_e c(S_e)^{\alpha_e}\prod_j q_j^{\beta_j},
```
where $`\alpha_e`$ is the weight separating the endpoints and $`\beta_j`$ the weight splitting the sites sharing label $j$. This follows by bounding each fixed-law loss by the log of its cut cover cost. Add these bounds on *prices* over alternatives by (2), permitting a different network for every term. A choice of auxiliary sites is legitimate if the cut law extends with the prescribed terminal marginal, counting trivial terminal cuts as zero loss. For support alone use support covers in each argument and replace positive maps by their support relations.

In particular any inference obtained by replacing these source costs by $b$ and inverting the resulting increasing budget cannot force more than $c(S)$ for the one shared source. This applies to arbitrarily many such tests on the same body. It allows equality labels, auxiliary placements and independent routing decisions. It does **not** cover bounds exploiting equalities among the actual factors, signed subtraction of an auxiliary table or a better estimate proved only for factorizations that extend to exact ones. For the unrestricted minimum it leaves precisely the one-cut cover problem for this class, with [the contact comparison](../../../../TRANSFER.md#5-contact-reduction-after-arbitrary-dilation) up to an additive $a$ after optimizing dilation.

**Smallest adverse test.** Put $`S_{(i,j),k}=\mathbf1_{i=j}v_k`$ with $v$ positive and $i,j$ ranging over $m$ labels. Its width is one. After splitting the row into two sites, either cut separating them has price $m$ and the third cut has price one, with one uniform diagonal law attaining the two expensive losses. Already $m=2$ refutes a free split. The same row can encode any nonnegative matrix. Sending one index to the other site with an equality label costs its cardinality on separating cuts, exactly tight for the diagonal example. This test concerns general decoders. The actual columns of the slack table require a separate test.

## Checks and source comparison

[PaidCuts.lean](PaidCuts.lean) verifies restriction of admissible duals, (2) and transport through an arbitrary nonnegative linear map from the dual form. Its caps quantify over tests, allowing any nonnegative combination function including the geometric mean. All three trust-zero reports list only `propext`, `Classical.choice` and `Quot.sound`. The entropy derivation, application to cuts, tensor products, square and physical specialization are hand proofs. [square.py](square.py) checks 8,064 cross pairs over all binary two-by-three supports and 3,072 over sixteen positive examples, their numerical covers and 31 row splits. These checks are finite and author-run.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut
python3 -B "$d/square.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/PaidCuts.lean")
```

The fixed-law dual step is classical convex-corner entropy splitting applied to the downward closure of the divided atoms. See [Csiszár, Körner, Lovász, Marton and Simonyi, 1990, Theorem 1](https://www.renyi.hu/~simonyi/csklms.pdf#page=2) and [Vrana, §5](https://arxiv.org/pdf/1903.01857#page=20). [Fawzi and Parrilo, §2 and Theorem 3](https://arxiv.org/pdf/1404.3240#page=9) treat equality with weighted atoms and ordinary subadditivity. Here the dual is nonnegative, aggregate excess is permitted, and the marginals on different cuts must originate from the same law. Compare [Chee, Le and Ta, v3, §4](https://arxiv.org/pdf/2308.07187v3) for the matrix support invariant. No numerical multiplicativity is used. The [field comparison E379 and G379](../../../../SOURCES.md#euclidean-prices) and [earlier transfer under a degree cap](../../../../../../../algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-review-three/review.md) motivate moving the cut. Here entrywise nonnegativity is indispensable. The [earlier selector calculation](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/tensor.md) at `e53f9f78a873e359ae665f60d1ff95aed1e55cd1` pays a split via bounded selector dependence. No such promise holds in this model.

For attribution I searched the programs and local records for nonnegative tensors, varying cuts and fractional rectangle covers, including semantic search with a stale local shard warning. I checked the academic title index, reference and citing links under arXiv and DOI identifiers for the preceding entropy and rank comparisons where available, and public text. Snapshot coverage includes S2AG CS v2 of 10 November 2026, arXiv 316 updated through 29 December and Crossref to arXiv of July 2026. Early references and recent citations are incomplete. I used the CLT preprint for the comparison and did not match its theorem numbering to the ISIT version. No priority, independent verification or new unrestricted asymptotic bound is claimed.

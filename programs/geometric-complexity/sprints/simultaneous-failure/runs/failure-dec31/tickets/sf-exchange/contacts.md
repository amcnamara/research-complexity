# What an opposite column must obstruct after joint padding

**NORMALIZE · [Faces](../../../../../../OBLIGATIONS.md) · structural lower bound · hand argument.** A set of positions that vanishes on the positive side of a restriction can have full nonnegative rank on the opposite side. At the joint record there is a stronger necessary test. Charge *ordinary* rank for signed pieces of the opposite contribution that fit into supports of surviving positive products. The pieces may overlap and cancel. If the total charge is below the required loss, some matched vertex must have a signed price reading that detects the negative block, kills the positive column and kills all the proposed correction directions available at that vertex. One common padding suffices in the contradiction. No bound on the total cost of splitting the pieces has been proved.

## 1. The physical budget and the common lists

Use the [joint record report](../../reports/2026-12-31-070739-joint.md) at `d00efc6852e8091bbf832cc349ca9b4cc3a0a8e6`. Write $`j(n)`$ for the minimum full joint width of the support slacks of $Q$ and $`R=C_n+Q`$, where $Q$ is any nonempty real polytope, $`C_n`$ is the hull of the binary singles and pair products, and the same bodies serve every price. Equations are free, outputs may be affine, all inequalities of each lift count once, and arbitrary sharing, unbounded fibers and redesign are allowed. By [MATRIX](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a` and [CHECK](../sf-check/review.md) at `b1bf8cbb3f80c021e0587c32aba64319b0f11f85`, a joint width $s$ costs at most $2s$ in total and the minimum joint width is at most the minimum physical total. On a hypothetical subcubic sequence take record lows of $`j(n)/n^3`$ tending to zero and set $`s=j(n)`$ throughout.

Fix any presentation of joint width $`s+e`$. Take one common sequence of exposures and projections with final target $`C=C_{n-d}`$ up to translation, $`0\le d\lt n`$. Absorb translations consistently and write $Q,R$ hereafter for the retained bodies, so $R=C+Q$. Use a finite price matrix $W$ containing the facet normals of $R$. Use the **same** columns after pulling the price rows back through the restriction as in the joint report. The positive body is full dimensional. For each vertex $`r_i`$ of $R$ let $`r_i=q_i+c_i`$ be its unique decomposition. Indeed a strict exposing price has singleton maximizing faces on both summands. These lists generate both summands and every price winning at $`r_i`$ also wins at both summand points. With $`h_X`$ denoting the vector of supports on $W$, put

```math
 T_i=h_R-Wr_i,\qquad S_i=h_Q-Wq_i,\qquad H_i=h_C-Wc_i,\qquad
 T_i=S_i+H_i .
```

For one nonnegative matrix $U$ and fixed nonnegative right columns $`v_i,z_i`$ of length $`s+e`$ we have $`S_i=Uv_i`$, $`T_i=Uz_i`$. These price rows suffice for the joint test. Every price is a nonnegative combination of normals incident to a maximizing vertex of $R$, with equality of support in each summand. Every other point, including each cross sum, uses a convex combination of the appropriate vertices.

Take any position set $I$ with $`(z_i)_I=0`$ for all $i$, and denote its complement by $J$. Write $`u_j`$ for a column of $U$. On the price side define

```math
 K=\mathop{\mathrm{cone}}\nolimits\{u_j:j\in J\},\qquad
 L_i=K+\mathbb R T_i,\qquad
 A_i=\{j\in J:T_i-\delta u_j\in K\text{ for some }\delta\gt0\}.
```

The cone $`L_i`$ is the tangent cone of $K$ at $`T_i`$. Every given positive coefficient in $`z_i`$ lies in $`A_i`$. Conversely one can have all of $`A_i`$ positive at once by averaging finitely many representations of $`T_i`$. Zero generators can just be ignored. Each nonzero $`u_j`$ for $`j\in A_i`$ vanishes on every row incident to $`r_i`$.

## 2. An unavoidable signed contact

For each $`j\in J`$ choose **any** subspace $`D_j`$ of price columns supported on $`\mathrm{supp}(u_j)`$. Charge

```math
 b_j=\dim(D_j+\mathbb R u_j)-\dim(\mathbb R u_j),\qquad
 B=\sum_{j\in J} b_j .
```

The spaces are shared across the entire vertex list. They may be selected after seeing all the data. If

```math
                  B\lt |I|-e-\bigl(s-j(n-d)\bigr),                    \qquad (13)
```

then for some $i$ there is a signed price combination $f$ satisfying

```math
 U_{*,J}^{\top} f\ge0,\quad
 f^\top T_i=0,\quad
 f^\top H_i=-f^\top S_i\gt0,\quad
 f^\top D_j=0\quad(j\in A_i).                                      \qquad (14)
```

Thus this witness persists even if the recorded opposite columns can move in the proposed spaces. Its price $`p=W^\top f`$ actually maximizes at $`r_i`$, since $`f^\top T_l\ge0`$ at every vertex $`r_l`$. In particular $`p`$ also maximizes at $`q_i,c_i`$. The sign on the opposite block is essential. At least one position of $I$ must pair negatively with $f$.

### Proof using a finite common padding

First, for any finitely generated nonnegative cone $K'$ containing all $`T_i`$, the condition

```math
                 S_i\in K'+\mathbb R T_i\quad\text{for every }i         \qquad (15)
```

is equivalent to simultaneous membership of $`S_i+\tau T_i`$ in $K'$ for one finite $`\tau\ge0`$. Indeed if $`S_i=k_i+a_iT_i`$ choose $`\tau\ge\max(0,\max_i(-a_i))`$. This is precisely the [joint padding identity](../sf-normalize/padding.md#3-how-much-of-the-positive-body-can-the-joint-factors-remove) at `a5a117e262f43c3948555fdea6af99d6d7c4c53e`. The paired columns are the slacks of $`q_i+\tau r_i`$ in $`Q+\tau R`$ and $`(1+\tau)r_i`$ in $`(1+\tau)R`$. They generate the two padded bodies, since any price has a common maximizing index. The target difference stays $C$. The positive facets still suffice at all prices. Therefore (15) forces the number of generators of $K'$ to be at least $`j(n-d)`$. This comparison uses a joint width. It does not assume free changes to a minimum separate total.

Suppose there is no (14). By separation of the finitely generated cone $`L_i+\sum_{j\in A_i}D_j`$ we then have, for every $i$,

```math
                    S_i\in L_i+\sum_{j\in A_i}D_j .                   \qquad (16)
```

In fact a separating functional is nonnegative on $K$, vanishes on $`T_i`$ and the displayed spaces, and is strictly negative on $`S_i`$. This is exactly (14).

To see the cost of (16), select $`b_j`$ vectors from $`D_j`$ independent modulo $`u_j`$ and spanning it modulo that line. Scale them to $`x_1,\ldots,x_{b_j}`$ so that all of

```math
           u_j-\sum_l x_l,\quad u_j+x_1,\ldots,u_j+x_{b_j}             \qquad (17)
```

are nonnegative. This is possible because the directions are supported where $`u_j`$ is strictly positive and the list of prices is finite. Their average is $`u_j`$. If $`b_j=0`$, keep $`u_j`$. Let $K'$ be the cone of all these columns for $`j\in J`$. It contains $K$ and has at most $`s+e-|I|+B`$ generators.

At any $i$ using $j$, positive mass on $`u_j`$ in $`T_i`$ gives positive mass on **every** column of (17). Both signs of each such column are in $`K'+\mathbb R T_i`$ since a sufficiently small multiple can be subtracted from $`T_i`$ inside $K'$. Thus the entire $`D_j`$ lies there for every $`j\in A_i`$. The same (17) works across all active vertices. By (16) this gives (15), contradicting (13). All steps use finite identities. No limiting admissibility of a perturbation is needed.

## 3. Ordinary ranks in the opposite block

Define $`M_i=U_{*,I}(v_i)_I`$. Suppose $`M_i=N_i+\sum_{j\in A_i} X_{ji}`$ for all $i$ where $`N_i\in L_i`$ and each $`X_{ji}`$ is a **real** column supported on $`\mathrm{supp}(u_j)`$. Write $`X_j`$ for the matrix of those columns, using zeros elsewhere. Then

```math
 |I|-e-\frac{3ds}{n}
 \ \le\ |I|-e-(s-j(n-d))
 \ \le\sum_{j\in J}\left(\mathrm{rank}[u_j\mid X_j]-\mathrm{rank}[u_j]\right)
 \ \le\sum_{j\in J}\mathrm{rank}(X_j).                                \qquad (18)
```

Indeed $`S_i-M_i\in K`$ and the column spans of $`X_j`$ give (16). For the first inequality use the record ratio and $`1-(1-d/n)^3\le3d/n`$. Signed overlaps and arbitrary multiplicities are allowed. For example, the condition holds with $`N_i=0`$ for some decomposition, since $`0\le M_i\le S_i\le T_i`$ and every positive entry of $`T_i`$ lies in at least one surviving product rectangle. The cost of that decomposition can be large.

A useful special case partitions $I$ into groups. If a group's entire contribution is supported in one surviving product rectangle, its ordinary rank suffices, even if its nonnegative rank equals the group size. Several groups using the same rectangle are added **before** taking the rank. The same argument can mix these charges with the [old opposite nonnegative rank charge](../sf-normalize/overlap.md#2-a-direct-charge-on-one-sided-zeros) at `69bb77d205b351a8f6fdd05f94b302b698a1524d`. Keep any untouched groups in the first place, taking their chosen nonnegative factors as extra columns and setting their coefficients to zero on the positive list. Count those extra columns in (18). No double use of savings is allowed.

Here is another form when a single surviving product does not cover the entire group. Write $Y$ for its nonnegative contribution and $`r=\mathrm{rank}(Y)`$. Suppose some $`g\ge0`$ is positive on every row used by $Y$ and $`-g\in L_i`$ whenever $`Y_i\ne0`$. Then the group's cost in the same contradiction is at most $r$. For $`r\gt0`$ normalize the nonzero columns to sum one. They lie in an affine space of dimension at most $`r-1`$ inside the coordinate set of the used rows. A simplex in that space containing them has at most $r$ vertices, which may have negative entries. For example in affine coordinates use lower bounds on each coordinate and an upper bound on the sum, chosen strictly outside this finite list. To each vertex add a sufficiently large nonnegative multiple of $g$. The resulting columns are nonnegative. Each $`Y_i`$ is a nonnegative combination of them plus a nonnegative multiple of $`-g`$ that already belongs to $`L_i`$. When $r=0$ there is no contribution. This proves the charge by (15), also for disjoint groups tested together. The overlap assumption is substantive. If $`Y_i`$ is nonzero at every vertex, $g$ would have to vanish on the union of all incident price rows, hence on all facet rows.

## 4. A check against merely counting contacts

Consider no correction spaces. At fixed $K$ the obstruction (14) is equivalent to the failure of (15) for $`K'=K`$. Let $`\eta=f^\top H_i\gt0`$. For an original opposite point $q$ define $`S(q)=h_Q-Wq`$. Then

```math
       f^\top S(q)=h_Q(p)-p\cdot q-\eta,\qquad p=W^\top f.             \qquad (19)
```

For example, at a minimal subset of the removed columns added back to restore (15), deleting any one restored position $l$ gives such a witness. It pairs negatively with $`u_l`$ since otherwise it survives the restoration. Normalize that pairing to $-1$. If the opposite columns on the *restored* cone are represented there without padding, their coefficient on $l$ is at least $`\max(0,\eta-h_Q(p)+p\cdot q)`$ by (19). With padding the additional reading $`\tau f^\top T`$ must be included for the chosen matching column. It vanishes at the bad vertex. The unpadded inequality cannot be assumed for columns represented only after padding.

One might try to eliminate all obstructions with a few opposite columns $`S(q)`$ by hitting every open set $`h_Q(p)-p\cdot q\lt\eta`$. This requires every distinct $`q_i`$ at a bad vertex if the proposed list is finite. To see this, add to $f$ an arbitrarily large multiple of the sum of the coordinate vectors of the incident facets at $`r_i`$. These added price rows pair nonnegatively with the surviving generators, and their readings on both $`T_i,H_i`$ are zero. The sum of those facet normals exposes $`r_i`$ uniquely and hence also $`q_i`$ on $Q$. At any finite list of other points all these new readings in (19) eventually become positive. Conversely taking the bad $`q_i`$ themselves suffices by (19). Thus a small hitting set does not follow from one large overlap at the original prices.

The [earlier normalized balance](../sf-normalize/normalization.md#3-two-signed-lists-with-exact-price-balance) is a different statement. Its witnesses are nonnegative on the complete physical list. Here a witness is allowed to pair negatively with a deleted position. There is no identification with a split of the same price on another panel.

## 5. Application to the exchange test and limits

The [full-tree comparison](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678` can use nonnegative exposing multipliers of the joint lift. Choose a generic price on the current parent exposing exactly the target child, avoiding negative ties outside the space of child directions. The finitely many strict inequalities on both sides persist under sufficiently small perturbations by a comparison price constant on those directions. Thus a difference of two support readings gives the signed comparison on the entire lifted parent. The nonnegative supports used in the two readings are zero on **both** retained lists. This avoids opposite reappearance for that family, without controlling the number of distinct positions used.

The one-sided test (13) is useful for further positions forced only on the positive side. It applies also to the [projected full cube](projection.md) at `1612773b9d6e29984e524f448c1526283942c0be`, charging all original bits lost to get there. A single restriction with $`|I|-e-B\ge c d n^2`$ for absolute $`c\gt0`$, where (16) holds and $`d\ge1`$, would imply $`s\ge cn^3/3`$. Ordinary padding costs at most $`a+2b`$ in the separate model, and the joint class permits the common scaling used in (15) at the inherited width. A fresh factorization must be retested and its actual excess $e$ paid. No step supposes that separate and joint minima coincide.

**First gap.** Even though the positive products cover every required entry of $M$, splitting $M$ on their rectangles can increase the sum of ranks in (18). Many vertices can draw on different active generators. Low rank of $M$ on the whole panel, a long list of switches or a large mean in [the clipped test](exchange.md) does not supply the common spaces in (16) at the required cost. I have no estimate forcing either enough positions on one branch or a cheap enough simultaneous split. The full physical decision remains open.

**Verification.** [Tangent.lean](Tangent.lean) checks the average and coefficient identities of (17), nonnegativity for admissible scalings, common padding arithmetic, persistence of a contact, the normalized private payment and the record inequality. The seven declarations print only `propext`, `Classical.choice` and `Quot.sound` on the [pinned installation](exchange.md#6-sources-and-coverage). Separation, the cone and geometry arguments, and their application to full lists are hand proofs. No independent verdict.

**Prior comparison.** The [earlier overlap estimate](../sf-normalize/overlap.md) charges oriented evaluations in an intersection of spans. The additional freedom here is a different space at each positive product and a common padding after varying those spaces. For comparison [Krone and Kubjas, §3, (3.1)–(3.2)](https://arxiv.org/pdf/1902.02868#page=8) impose first-order equations for motions of two factors of a fixed matrix, with nonnegativity for small times. Our calculation changes the allowed number of generators in a record contradiction, preserves the entire positive list and tests a second list via the exact membership (15). I searched program history and the shared semantic and [academic snapshot](exchange.md#6-sources-and-coverage) for nonnegative factorization rigidity, perturbations and tangents. References and citations were sampled at arXiv `1902.02868` and the [journal DOI](https://doi.org/10.1137/19M1279472). The preprint had no linked S2AG corpus identifier in this snapshot and outgoing citation coverage was incomplete. The journal edition was not compared line by line. Priority remains open.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-exchange
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Tangent.lean")
node graph/github_math.cjs "$d/contacts.md"
```

# Which anchored product is still missing?

## Joint Alice with all compatible columns

Suppose the public idle address $a$ has a **fixed** defect vector $`d^0`$ of odd total. The second [anchor identity](sparse.md#and-with-alice-joint) reduces the entire block to the one-bit product game

```math
 d^0+\partial(u s),\qquad u=x+a.                             \qquad (7)
```

Conversely every slope word $s$ is admissible if no further restriction is made. Take a fixed edge word $h$ with $`\partial h=\sigma+d^0`$ by even total and put $t=h+a s$. This supplies a Bob input privately for any $s$. Translations are public on the address side. Thus on **any** retained address set, the maximal compatible product has exactly the depth of (7) on its translate, for vertex answers. Extra offset choices cannot increase that depth. This is a one-bit product, whereas the supplied linear bound has independently variable offsets.

### Suppressing degree-two paths

Take a bounded-degree graph $F$ without isolated vertices and a subdivision $G$ of it of order $n$. Fix a direction on every old edge. For one replacement path $P$ of length $l$ write $`w_j=u_js_j`$ for the product on its $j$th edge. Let $`h_1=0`$ and let $`h_j`$ be the sum of the demands $`d^0`$ at the internal vertices before edge $j$. If all internal vertices pass, then $`w_j=w_1+h_j`$. Put $`I=\{j:h_j=0\}`$. It always contains the first edge.

The two sides separately supply bits

```math
 X_P=\bigwedge_{j\in I}u_j,\qquad Y_P=\bigwedge_{j\in I}s_j .
```

Then $`X_P Y_P=w_1`$ on every passing path. Indeed the product of the two conjunctions is one precisely when all the products in that nonempty class are one. [Suppression.lean](Suppression.lean) checks this identity from the path equalities. Charge the last endpoint by the extra fixed bit $`h_l`$. Across all paths this keeps the total charge on the old graph odd, since each internal demand has been added once.

Run a deterministic tree for these one-bit products on $F$. At the old vertex it returns, exchange the two incident end factors of each incident path to check the actual answer. If that vertex passes in $G$, at least one incident path has an endpoint product different from the value predicted using $`X_P Y_P`$ and the fixed endpoint correction. The parties can identify it with $O(D)$ more bits by sharing the two conjunctions and endpoint products there. This path cannot pass internally. Find a wrong internal vertex as follows. At least one position has $`w_j+h_j`$ different from the first position. If the last endpoint is wrong relative to the prediction, compare it with the first actual value. If those two corrected values already differ, keep the two ends. Otherwise the first product itself differs from $`X_PY_P`$. In that case $w_1=1$ and at least one party can name a position in $I$ with its own bit zero. It has corrected value zero. Communicating such a position takes $`O(\log_2(2n))`$ bits. Bisect between two unequal corrected values, exchanging one product's factors at each midpoint. Adjacent different corrected values give a real defective interior vertex. Only logarithmic overhead is needed, even for long paths.

In particular when $`d^0`$ is a singleton **at an old vertex** and addresses range freely, writing $`D_\times`$ for common-leaf depth of the one-bit product game,

```math
 D_\times(F,d^0)\le D_\times(G,d^0)
 \le D_\times(F,d^0)+O_D(\log_2(2n)).                        \qquad (8)
```

For the lower inequality repeat each player's old bit on every edge replacing its old edge. Products then agree internally and every defect is a genuine old answer. An old edge with Bob bit zero becomes an entire path of zero slopes. This can create linearly many isolated vertices, explaining exactly how this converse avoids the [connectivity obstruction](paths.md). For an internal singleton the upper reduction moves the demand to the chosen last endpoint. The reverse inequality as stated is only for old singletons.

On three-edge paths with an old singleton one can also charge the logarithm of the number of possible vectors of **all-one** path indicators. If this set is small Bob sends its index, Alice computes the old products, and they verify the resulting old answer as above. A stronger variant uses any public family of allowed mask patterns per path with no complementary pair, and Bob names one product of such families containing his pattern vector. Alice uses the local uniqueness argument in [the path proof](paths.md). This costs the logarithm of the number of products in the cover, rounded up, plus $`O_D(\log_2(2n))`$. Sending all the exceptional path data in (3) is one special cover.

## Direct effect on the small-shore witness

Use the [supervisor's full-product report](https://github.com/amcnamara/research-complexity/blob/bdae17961e2c0e51cb507b8e11dd6fe251a4ddc0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-003342-binary-tree.md#a-small-operator-for-each-possible-answer) provisionally. There $`k=\lfloor(n-1)/2\rfloor`$. At a leaf naming $z$ the witness agrees with the sum over shores of size $k$ avoiding $z$, with sign $`(-1)^{\sum_{w\in U}d_w}`$ for shore $U$. Call this latter matrix $`M_z`$.

In (7) with $`d^0=\mathbf 1_z`$, at $x=a$ **every** one of those signs is positive. With probability measures on the two sides, testing the operator on the constant function on Bob's side gives

```math
 \|M_z\|_{\mathrm{op}}\ge
 \sqrt{\Pr[x=a]}\,{n-1\choose k}.                            \qquad (9)
```

On a simple cubic block with the uniform physical address law this is at least $`2^{n/4-1}/n`$, independently of the slope law. If every support graph is connected, the full small-shore witness still has mean one for uniform Alice by the nonempty masked cuts. Hence the desired exponentially **small** norm fails at the actual normalization. Discarding the base from the measure would evade (9), but leaves the [sparse deletion protocols](sparse.md) valid on the remaining domain.

More generally take any product law, any matrix $M$ of nonzero mean and matrices $`M_w`$ agreeing with $M$ wherever $w$ is an admissible answer. For a deterministic tree of depth $d$, each leaf rectangle has absolute contribution to the mean at most its probability's square root times $`\max_w\|M_w\|_{\mathrm{op}}`$, by testing with the two indicator functions. Summing and using the partition gives

```math
 |\mathbb E M|\le 2^{d/2}\max_w\|M_w\|_{\mathrm{op}}.
```

Thus on the shallow products changing the measure or the particular witness alone cannot fix the loss. These arguments do not address arbitrary disconnected masks on the unsuppressed graph, other restrictions with more idle answers, or non-ordered ways of applying a menu.

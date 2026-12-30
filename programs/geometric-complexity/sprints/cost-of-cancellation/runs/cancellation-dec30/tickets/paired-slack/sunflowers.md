# A lower bound from just the singleton layer

**Author theorem.** Take $L$ distinct selector sets of size $k$, with $1\le k\lt n$, $m=n-k$, $P=m^2+1$. Use **one arbitrary** ordered-prefix center per set as in [the upper bound](prefix.md). Choose any summand $Q$ and any one $q_B\in Q$ per binary word $B\subseteq[n]$, fixed over all rows. Let $r$ be the nonnegative rank of the numerical sum of the two slacks. Put $p=1/(1024k)$. Draw a uniform row $A$ and a column $B$ by including each label independently with probability $p$. Define

```math
 \delta=\mathbb E\left[
 \frac{h_Q(w_A)-w_A\cdot q_B}{P}
 \ \middle|\ |A\cap B|=1\right].
```

There is an absolute $C$ with

```math
 \frac{(Ck)^{Ck}r}{L}+8k\delta\ \ge\ 0.97 .                         \qquad (6)
```

There is **no** bound on the entries at disjoint pairs or higher intersections. The same holds for nonnegative extra defects unrelated to a polytope, such as loose right sides included in $\delta$. In particular $\delta\le1/(16k)$ forces $\Omega_k(L)$ factors for fixed $k$. A lift with $b$ inequalities for $C_n+Q$ implies $r\le b$ by LP duality using optimal support certificates and one feasible preimage per word. Unbounded fibers, arbitrary auxiliary variables, free equations, unlimited factor sharing and real coefficients are allowed.

For all triples this gives $`\Omega(n^3)=\Omega(D^{3/2})`$ under that condition. It is sharp in order on the chosen rows by the one-factor-per-row bound. For $Q=0$, letting $k=\lfloor n^\alpha\rfloor$ for a sufficiently small fixed $\alpha\gt0$ gives $`2^{\Omega(k\log n)}`$ on all $k$-sets by $\binom nk\ge(n/k)^k$. Even one split per triple can therefore cost the cubic scale with no cancellation. A linear-size negative lift can defeat the premise simultaneously for many $k$, as [the shared cone](prefix.md) demonstrates. This is **not** a cubic bound under unrestricted redesign.

## A maximal inequality for ordered sets

Let $\mathcal A$ be any ordered list of distinct $k$-subsets. For a prefix $I$ of this list and a random $B$ as above, write $d_I$ and $s_I$ for the counts of sets in $I$ meeting $B$ zero and one times, respectively. Include the empty prefix. We claim

```math
 \mathbb E\max_I\left(d_I-\frac8p s_I\right)\le C_k,
 \qquad C_k\le (Ck)^{Ck}.                                         \qquad (7)
```

The constant is independent of the number of labels and of the order. The maximum **inside** the expectation matters for unbounded factors.

A sunflower of $t\ge2$ sets consists of a core common to all and pairwise disjoint nonempty remainders called petals. Recall the Erdős–Rado bound. More than $k!(t-1)^k$ distinct $k$-sets contain such a sunflower. For $k=1$ this is immediate. Otherwise take a maximal disjoint subfamily. Either it already has $t$ members, or its union hits all sets and has at most $k(t-1)$ elements. One of them lies in more than $`(k-1)!(t-1)^{k-1}`$ sets. Remove that element from those sets and apply induction.

In any fixed sunflower with petal size $a$ from one to $k$, a given petal meets $B$ once with probability $`ap(1-p)^{a-1}\ge p/2`$, independently across petals. By the elementary lower-tail Chernoff bound, the chance of fewer than $pt/4$ such hits is at most $\exp(-pt/16)$. When the core misses $B$ these hits are singleton rows. When it meets $B$ the whole sunflower contributes zero disjoint rows.

### A short list controlling all prefixes

Fix an integer $j\ge2$. Scan the original order without looking at $B$. Keep a set unless it contains the core of a $j$-sunflower of previously kept sets. The retained list has length at most $N=k!j^k$. Indeed a $(j+1)$-sunflower there would have lost its last member. For each core used for a rejection, record the first witnessing sunflower, so that its petals were present before every rejection using that core. There are at most $2^kN$ such cores, since each is contained in a retained set.

Except on probability at most $2^k N\exp(-pj/16)$, **every** such witness has at least $pj/4$ petals with one hit. On this event, any prefix with fewer than $pj/4$ singleton rows has lost no disjoint row. Otherwise the disjoint rejected set would have a missed core with that many earlier singleton rows.

### Bounding the excess

Consider a prefix with $d_I=j$ and $d_I\gt(8/p)s_I$. On the preceding good event its retained prefix still has $j$ disjoint rows and fewer than $pj/8$ singleton rows. Set

```math
 h=\left\lfloor(j/(2k!))^{1/k}\right\rfloor
```

and for now take $j$ large enough that $h\ge2$. For **each** retained prefix separately, peel off disjoint groups of $h$ rows forming sunflowers until no such group exists. The remainder has at most $k!(h-1)^k\le j/2$ rows. These groups are fixed before $B$ is drawn. There are at most $N(N+1)$ groups across the retained prefixes. The groups need not be probabilistically independent.

Outside an additional event of probability at most $N(N+1)\exp(-ph/16)$, each group has at least $ph/4$ petals with one hit. In every group the disjoint count is therefore at most $4/p$ times the singleton count, including the case of a hit core. Adding the remainder gives $j\le j/2+(4/p)s_I$, a contradiction.

Thus the chance of **any** positive excess with disjoint count $j$ is at most

```math
 (2^kN+N(N+1))\exp(-ph/16).
```

For clarity take $`j\ge j_0=(2^{30}k^6)^k`$. Then $`h\ge j^{1/k}/(4k)`$, the prefactor is at most $`4j^{4k}`$ and the exponential is at most $`\exp(-j^{1/k}/(65536k^2))`$. The product is at most $`j^{-3}`$. Indeed with $`x=j^{1/k}`$ the function $x/\ln x$ is increasing there and already exceeds $65536k^3(4k+5)$ at $`2^{30}k^6`$, using $`\ln(2^{30}k^6)\le27k`$. Bound the maximum for smaller counts by $j_0$ and sum $`j\cdot j^{-3}`$ for larger counts. This gives (7) with $C_k=j_0+2$. No useful numerical threshold is intended.

## Capping a product without bounding its largest entry

For any nonnegative matrix $X$ on the list against **all** subsets, let $\mathbb E_i$ mean the conditional expectation under the above random pair given intersection size $i$. Then

```math
 (1-p)^k\mathbb E_0\min(X,1)
 \ \le\ 8k(1-p)^{k-1}\mathbb E_1 X
      +\frac{C_k}{L}\mathrm{rank}_+(X).                             \qquad (8)
```

For a product $f(A)g(B)$ sort the rows by decreasing $f$, breaking ties once. For every fixed $B$ and every threshold $0\lt t\le1$ the rows where this product is at least $t$ form a prefix. Integrate its indicator over $t$ to obtain the product capped at one. By (7), the expected sum of the capped product on disjoint rows is at most $8/p$ times its expected sum on singleton rows plus $C_k$. Now sum over products. On disjoint rows the sum of the caps dominates the cap of the sum. On singleton rows it is at most the sum. Divide by $L$ and insert the two intersection probabilities. This proves (8). No zero pattern or bounded completion of $X$ is needed.

## Application to paired slacks

Take $X$ to be the paired slack divided by $P$. At a disjoint pair the target slack is $P-l^2$, where $l$ is the number of active payloads. At a singleton the target slack is the sum of $l$ selected odd costs in one permutation less $l^2$, at most $2l(m-l)$. In both conditional laws $l$ is binomial with parameters $m,p$, since the selector bits alone determine the conditioning and all sets have the same size. Thus

```math
 \mathbb E_0\min(X,1)\ge 1-p^2-p/m,\qquad
 \mathbb E_1 X\le 2p+\delta .
```

Substitute into (8) and use $(1-p)^k\ge1-kp$ to get (6). In particular the conditional defect need only be small **on average** at a singleton. The column choices may depend on the complete list of prices and the lift. Random sampling is only a proof device.

### One price per split and the intersection control

When $Q=0$, every polyhedron containing $C_n$ and attaining its support at one center for each of these $L$ splits pays (6), even if it has extra optimizers. In particular the [sprint intersection](../../../../SPRINT.md) for all $k$-sets is not polynomial for the growing $k$ above. The separate [two-clique control](../expanded-probes/intersection.md) at `303343aae` shows that this intersection can *also* be wrong on a further price. A hard outer set can still be a strict relaxation.

For an arbitrary $Q$ and a fixed point $q$, suppose $L$ different $k$-splits each have some center with defect at most $P/(16k)$ at $q$. Choose those centers and take $q_B=q$ throughout. A positive lift with $b$ inequalities then forces $L\le 3C_k b$. A list of $J$ points covers at most $3J C_k b$ splits in this sense. This last consequence concerns points and tolerates all ties. It cannot count $J$ itself as inequalities. The stronger form (6) also permits different points on different words.

## Comparison

[Sinha, SODA 2018](https://doi.org/10.1137/1.9781611975031.104), [v1, Theorem 1.3 and (1.1)](https://arxiv.org/pdf/1711.10145v1#page=4) treats all $k$-sets against all subsets with disjoint entries **equal** to one and singleton entries at most $1-\rho$. In the printed parameter range the bound has the form $`\binom n{\alpha\rho^8 k}`$. That result can handle gaps much smaller than the one assumed here. Formula (8) instead allows arbitrary row subfamilies, caps only for the disjoint average, and gives a linear dependence on the number of rows for fixed $k$ and sufficiently small singleton average. In the ordinary prefix case one can also restrict the column universe and rescale columns to use a lopsided theorem, but the prescribed disjoint value need not survive column-dependent defects.

[Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10) gives a balanced rectangle estimate with a maximum over the two layers. The [earlier defect bound](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/defect.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3` uses a row-constant correction on different probes. Neither of these statements supplies the ordered maximum in (7). The sunflower lemma, elementary binomial tails and factorization principles are standard. The prefix estimate, threshold integration with (7), and application are author arguments. No priority or independent review claimed.

[Prefix.lean](Prefix.lean) checks the deterministic step from a prefix maximum to one capped product by summation by parts, and the inequalities when summing caps. Use the [same Lean command](cone.md) with `Prefix.lean`. All three axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The probabilistic argument and the applications are hand proofs.

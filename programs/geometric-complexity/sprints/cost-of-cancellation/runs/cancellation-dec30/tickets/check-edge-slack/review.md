# A uniform prefix bound and the cost of excess at zeros

**Both statements are confirmed with the same constant $C=2$.** I reviewed only (12) and the table form of (11) in [the one-edge argument](../paired-slack/edges.md) of `paired-slack`. The complete local parent and its result are pinned at `78a4dee43789f983ea8a8558456de85fb10e7b5c`. The verdict does not extend to the other price families, factor constructions or consequences for arbitrary lifts.

I had reviewed ordered prefix faces, projected ties and edge incidence in earlier assignments. I knew the program and sprint and had seen references to slack and rectangle tests. Before opening this parent I recorded that exposure and froze tests using stars, bipartite blocks, very small prefixes aligned across coordinates, and concentrated excess with unbounded positive entries. The proof below counts increments of the running maximum. It uses all coordinate biases without a marking threshold.

## Setting and verdicts

Take $`t\ge1`$, $`m\ge2`$, $`N=\binom m2`$. A row consists of an unordered edge $`e=\{a,b\}`$ of the complete graph on $`[m]`$ and an endpoint choice $`\sigma\in e^t`$. A column $`y=(i,S)`$ consists of $`i\in[t]`$ and $`S\subseteq[m]`$. The binary entry $`V(e,\sigma;i,S)`$ is one exactly when $`\sigma_i\in S`$ and the other endpoint is outside $S$.

1. **Confirmed for every row order.** With $`h=2^{-t}`$, the prefix of length $j$ has mass $`W=jh`$ and $`Y_i(S)=h\sum_{\text{prefix}}V(e,\sigma;i,S)`$. For uniform $S$, $`\sum_i\mathbb E_S\max_j(Y_i(S)-9W/10)\le2`$. Each column may choose its own maximizing prefix, including the empty one. The order is shared.
2. **Confirmed for every entrywise nonnegative real table $E$ of this shape.** Under independent uniform rows and columns, let $`\delta=\mathbb E[E\mid V=0]`$. If $r$ is the nonnegative rank of $`V+E`$, then $`2r/(tN)+27\delta/40\ge1/40`$. Part 2 uses part 1 and the probability that $V=1$. It imposes no upper bound on $E$ at the ones.

## 1. From the cut moments to a maximum over all prefixes

Fix an order. Write $`k=2^{t-1}`$ so $`h=1/(2k)`$. For functions of columns put $`\langle f\rangle=\sum_i\mathbb E_S f(i,S)`$. This sums over coordinates without averaging them.

### A necessary cut event at a fixed prefix

For the moment fix $`j\ge1`$. On each edge choose a reference endpoint. Represent the choices of endpoints by independent uniform signs $`\epsilon_i`$, with positive sign denoting that reference. Let $`F_e`$ be the indicator of the choices retained on edge $e$ by this prefix. Taking expectations over all endpoint choices on that edge, define

```math
 p_e=\mathbb E F_e,\qquad b_{ei}=\mathbb E[F_e\epsilon_i],\qquad
 u_{ei}=|b_{ei}|,\qquad \sum_e p_e=W.
```

The two masses choosing the respective endpoints in coordinate $i$ are $`(p_e\pm b_{ei})/2`$. If the edge is cut by $S$, at most $`(p_e+u_{ei})/2`$ can contribute. Otherwise it contributes zero. For the independent subset signs $`\xi_a=2\mathbf1_{\{a\in S\}}-1`$, define

```math
 Q_i=\sum_{e=\{a,b\}}u_{ei}\xi_a\xi_b,\qquad
 H_i=\sum_e u_{ei}^2.
```

Since $`u_{ei}\le p_e`$ and the cut indicator equals $`(1-\xi_a\xi_b)/2`$, we get

```math
 Y_i(S)\le \frac W2+\frac14\sum_e u_{ei}(1-\xi_a\xi_b)
           \le \frac{3W}4-\frac{Q_i}4.                                      \qquad (1)
```

Here and below each product of endpoint signs in an edge sum uses the endpoints of that edge. Write $`d_y(j)=(Y_i(S)-9W/10)/h`$ for excess in row counts and $`z_y(j)=Q_i/h`$. Positivity of $`d_y(j)`$ forces $`3j\lt-5z_y(j)`$.

### Budget for the coordinate biases

For each edge put $`B_e=\sum_i b_{ei}^2`$ and $`G=\sum_i b_{ei}\epsilon_i`$. We have $`\mathbb E G=0`$ and $`\mathbb E G^2=\mathbb E[F_eG]=B_e`$. Expanding $`\mathbb E(F_e-p_e-G)^2\ge0`$ gives $`B_e\le p_e(1-p_e)`$. A second bound is important when tiny prefixes match many coordinates. By independence only pairings survive in the fourth moment of $G$, so $`\mathbb E G^4\le3 B_e^2`$. Hölder gives $`B_e\le p_e^{3/4}(3 B_e^2)^{1/4}`$, hence $`B_e\le\sqrt3\,p_e^{3/2}`$ including $`B_e=0`$.

Summing and using $`p_e\le W`$ gives the first two estimates below. For the third, apply the Euclidean triangle inequality over edges to the vectors of squared biases.

```math
 \begin{aligned}
 \sum_i H_i&\le W,\qquad \sum_i H_i\le\sqrt3\, W^{3/2},\\[0pt]
 \left(\sum_i H_i^2\right)^{1/2}
 &\le\sum_e\left(\sum_i u_{ei}^4\right)^{1/2}
 \le\sum_e p_e\sqrt{B_e}\le W/2 .
 \end{aligned}                                                             \qquad (2)
```

### Cut moments including cycles

Distinct endpoint products are orthogonal, even for edges sharing a vertex. Thus $`\mathbb E_S Q_i^2=H_i`$. In the fourth power each contributing sequence of four edges has even degree at every vertex. Terms containing a repeated edge reduce, after deleting two copies, to two equal edges. They sum to at most $`3H_i^2`$ by the three pairings.

Four distinct surviving edges form a simple four-cycle. With weights $`a,b,c,d`$ in cyclic order, the cycle contributes $`24abcd\le12(a^2c^2+b^2d^2)`$. Each unordered disjoint edge pair is opposite in at most two cycles, corresponding to the two ways to connect its ends. Hence the total from distinct edges is at most $`24\sum_{e\lt f}u_{ei}^2u_{fi}^2\le12H_i^2`$ in any edge enumeration. This proves $`\mathbb E_S Q_i^4\le15H_i^2`$. In particular no joint independence of the cut edges was assumed.

Set $`A_j=\langle z_y(j)^2\rangle`$ and $`B_j'=\langle z_y(j)^4\rangle`$. Then $`A_j=h^{-2}\sum_i H_i`$ and $`B_j'\le15h^{-4}\sum_i H_i^2`$. Substituting (2) and $`W=j/(2k)`$ gives

```math
 A_j^2\le6k j^3,\qquad A_j\le2k j,\qquad B_j'\le15 k^2 j^2.                   \qquad (3)
```

### Sum charges for positive prefixes

Let $`s_j=\langle\mathbf1_{\{d_y(j)\gt0\}}/10\rangle`$ and $`q_j=9s_j/(5k)`$. Set all statistics to zero beyond the last prefix. When the running maximum increases, the new excess is positive and the increase is at most $`1/10`$ in counts, since $`d_y(0)=0`$ and every increment is at most $`1/10`$. Thus

```math
 h\left\langle\max_j d_y(j)\right\rangle\le h\sum_{j\ge1}s_j
   =\frac5{18}\sum_{j\ge1}q_j.                                            \qquad (4)
```

On a positive prefix the pointwise test after (1) gives $`|z_y(j)|\ge3j/5`$. Taking second and fourth powers and summing gives $`18j^2s_j\le5A_j`$ and $`162j^4s_j\le125B_j'`$. In particular $`2kj^2 q_j\le A_j`$. Applying (3) yields

```math
 2k j q_j^2\le3,\qquad j q_j\le1,\qquad 6j^2 q_j\le125 k.                  \qquad (5)
```

Use all three estimates at their respective scales.

- Up to $k$, the first gives $`\sum_{j=1}^k q_j\le\sqrt{3/(2k)}\cdot2\sqrt k=\sqrt6\le5/2`$, using $`1/\sqrt j\le2(\sqrt j-\sqrt{j-1})`$.
- From $`k+1`$ through $`16k`$ use four blocks with $`a=k,2k,4k,8k`$. Each costs at most $`3/4`$ by summing $`q_{a+l}\le1/(a+l)\le1/a-l/(2a^2)`$ over $`1\le l\le a`$.
- Beyond $`16k`$ use $`q_j\le(125k/6)(1/(j-1)-1/j)`$. This costs at most $`125/96`$.

By (4) the answer is at most $`(5/18)(5/2+3+125/96)\lt2`$. Zero padding covers short orders, including one edge. The estimate has no dependence on the number of available prefix lengths. Sharing the order is essential. With a separate order per column one can put all its ones first, giving a sum of $`tN/40`$.

## 2. From ordered prefixes to nonnegative rank

Use any exact nonnegative factorization of $`V+E`$ with $r$ terms. For one term $`a_x b_y`$ sort the rows $x$ by nonincreasing $`a_x`$ once, resolving ties arbitrarily. At each column $y$ the capped values $`g_j=\min(1,a_{x_j}b_y)`$ are nonincreasing in this same order. Put $`g_{L+1}=0`$ for $`L=N2^t`$. Finite summation by parts gives

```math
 \sum_{j=1}^L (V(x_j,y)-9/10)g_j
  =\sum_{j=1}^L (g_j-g_{j+1})d_y(j)
  \le\max_{0\le j\le L} d_y(j).
```

Indeed the coefficients on the right are nonnegative, sum to at most one and vanish inside a tied level. This includes the zero column multiplier. Capping can increase ordinary rank. For instance the product with rows $`(1,2)`$ and $`(1/2,1)`$ has rank one, but capping its entries at one gives determinant $`1/2`$. The argument uses only the row order of the original product.

Sum over columns. By part 1 the right side is at most $`C2^{m+t}`$ for $C=2$. There are $`tN2^{m+t}`$ cells. Therefore the uniform mean reward per term is at most $`C/(tN)`$. Let $G$ be the sum of caps of the individual terms.

- At $V=1$, the terms sum to at least one. Either a term reaches one or clipping leaves all of them unchanged. Thus $`G\ge1`$.
- At $V=0$, the sum of caps is at most $E$ pointwise.

For every fixed row and coordinate, a quarter of subsets contain the chosen endpoint alone among the two. The two cases above now give

```math
 \frac{Cr}{tN}
 \ \ge\ \mathbb E[(V-9/10)G]
 \ \ge\ \frac1{10}\frac14-\frac9{10}\frac34\delta
 \ =\ \frac1{40}-\frac{27}{40}\delta .
```

This applies in particular to a minimum factorization. At $`\delta\le1/54`$ it gives $`r\ge tN/160`$. The missing premise for using this conclusion with arbitrary added slack is a bound on that conditional mean. For example $`E=1-V`$ gives an all-ones table of rank one and $`\delta=1`$. This review supplies no unrestricted lift lower bound.

## Dependencies and comparison with the pinned proof

**Part 1.** The [parent's proof of (12)](../paired-slack/edges.md#one-order-of-all-rows) marks biased coordinates. On an edge of mass $p$ a mark costs more than $`p^2/16`$ in squared bias, so $`B_e\le\sqrt3\,p^{3/2}`$ independently recovers the bound of $`16\sqrt3/\sqrt p`$ marks for positive $p$. Ignoring zero masses is valid. At an unmarked edge the winning mass is at most $`5p/8`$. At a marked edge it is at most $`p(1-\xi_a\xi_b)/2`$, so the stated centered cut domination follows. The cycle count above also bounds the fourth moment on the marked subgraph, even with a star of unbounded degree. Using the last prefix in a mass interval of ratio $`6/5`$ is sound because $`(3/4)(6/5)=9/10`$ and the winning counts never decrease. The resulting small- and large-mass tails are summable. The proof here replaces the marking and geometric selection steps by (1) and the record bound (4).

**Part 2.** The [parent's proof of (11)](../paired-slack/edges.md#all-factors) integrates product thresholds. The finite calculation above independently checks the endpoint and tie conventions, the factor of $`2^t`$ and the conditioning on the original zeros. It needs only (12) and the stated table distribution. No sunflower estimate, geometric realization, identity about lifts or result on other families of prices is required.

**External comparisons.** These are comparisons for attribution. Both derivations above are self-contained.

- [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10) compare mean nonnegative products at intersection sizes zero and one on equal-size subsets. Their error term scales with the largest product on those layers. Here the original product can be arbitrarily large on ones. The cap needs a common order over the different columns.
- [Sinha, v1, (1.1) and Theorem 1.3](https://arxiv.org/pdf/1711.10145v1#page=3) uses all subsets as columns for lopsided unique disjointness, with prescribed values on disjoint pairs and a pointwise gap at intersection one. Our test has an oriented cut and a coordinate choice, with only a mean constraint at original zeros.
- [Kirshner and Samorodnitsky, v1, equations (1) and (2)](https://arxiv.org/pdf/1909.11929v1#page=2) compare moment bounds for homogeneous cube polynomials. The usual fourth-moment estimate at degree two gives the factor $81$ used by the parent. The direct expansion here uses the edge structure to get $15$.

I checked the scoped program evidence and searched for capped products, nonnegative rank, corruption, lopsided disjointness and fourth moments, including semantic search where indexed. The local arXiv 316 data with changes through 2026-12-29, S2AG CS selection of 2026-11-10, July 2026 Crossref data and selective refreshes are incomplete. I checked citation and reference records under the linked preprints and their [journal](https://doi.org/10.1287/moor.2014.0694), [SODA](https://doi.org/10.1137/1.9781611975031.104) and [IEEE](https://doi.org/10.1109/TIT.2021.3071597) identifiers respectively. The [FOCS identifier](https://doi.org/10.1109/FOCS.2012.10) did not resolve in the local graph, and the local outgoing reference lists were empty. I used the specified preprint texts for the comparison. Priority remains open.

## Verification coverage

[Records.lean](Records.lean) verifies the maximum estimate from the pointwise hit implication and the aggregate moment bounds (3). Use columns as the finite type, weight $`2^{-m}`$ per column, and choose a maximizing length separately for every column. The inputs are the count excess $d$ and the scaled cut sum $z$ above. The theorem `EdgeSlack.maximal` gives $`4k`$ in count units, hence two after multiplying by $h$. The proof of the hit implication from the table, the independent-sign calculations and the derivation of (3) are by hand.

[Transfer.lean](Transfer.lean) verifies the second implication for general binary tables. Use $`P=tN`$ and $`H=2^{t+m}`$ in `EdgeSlack.transfer`. `PrefixBound` asks for an upper budget per column on the prefixes containing whole tied levels of a common row score. A decreasing ordering with arbitrary tie breaking and part 1 supplies those budgets with total at most $`CH`$. The counts of ones and total excess on zeros are inputs, as are the factorization identities. The formal proof checks summation by parts by removing the smallest positive weight, then caps, sums over all terms and normalizes. The printed axiom lists in both files contain only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0.

[checks.py](checks.py) uses integers and exact fractions. The exhaustive maxima for $`(m,t)=(2,1),(2,2),(2,3),(3,1)`$ are respectively $`1/80,3/160,7/320,3/160`$, over 41,066 orders in all. It also checks each prefix and cut for four order rules at $`(2,9),(4,3),(7,4)`$, including star-first and complete bipartite blocks. A factor test splits products into thirds, includes ties and zero multipliers, puts excess above $`2^{80}`$ at some ones and concentrates excess at zeros in one column with $`\delta=1/2304`$. These checks use an exhibited factorization and make no estimate of its minimality.

Run from the repository root with the pinned toolchain and built sibling Mathlib packages.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-edge-slack
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d/review.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Records Transfer; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```

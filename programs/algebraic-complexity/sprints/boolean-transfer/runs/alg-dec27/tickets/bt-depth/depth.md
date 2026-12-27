# A restriction from unbounded depth four to tensor rank

**Candidate for [Part, §5, question 2](https://arxiv.org/pdf/2611.01055v1#page=54).** There is an explicit family of polynomial-size tautological DNFs on $K$ bits such that every monotone arithmetic certificate of depth at most four, with either output gate and unrestricted fan-in, has size $`2^{\Omega(\sqrt K)}`$ at every shift $`2^{-c\sqrt K}\le\epsilon\le1`$ for an absolute $`c\gt0`$. This includes shared circuits. The proof uses **one common restriction** of the coefficient tensor. It does not assert that a fourth layer preserves rank on the original inputs.

## Model and the family

Use [Part, Definitions 2.4 and 2.7 and §2.2](https://arxiv.org/pdf/2611.01055v1#page=11). The two formal variables $`x_i^0,x_i^1`$ in a block encode a single bit. The product of the chosen variables, one per block, has coefficient $`c_A(a)-\epsilon`$ in the required polynomial $`\chi(A)-\epsilon\chi(1)`$, where $`c_A(a)`$ counts true DNF terms on the word $a$. Other monomials have coefficient zero. A restriction fixing bit $i$ to $b$ sets $`x_i^b=1`$ and $`x_i^{1-b}=0`$. This selects a slice without changing the shift. Tensor rank $R$ here is the least number of nonnegative products of **unary** functions summing to the coefficient function, including arbitrary real nonnegative weights.

Use sums and products over nonnegative reals with variable or constant leaves. Depth counts operation gates, with a bottom linear form costing one sum. Even allowing scalar weights for free is fine. First count leaf occurrences $S$ in a formula. Prune zeros. Every gate has a fixed block support, equal at siblings of sums and disjoint at siblings of products. Indeed, multiply any monomial at that gate by a fixed monomial from each multiplicative sibling on its path to the root. All these extensions must be full set-multilinear monomials by nonnegativity [Part, Lemma 2.8]. Flatten consecutive like gates and use unary identities to pad shorter paths. This preserves the leaf count.

Let $G$ be a simple connected graph with $n$ vertices, $m$ edges, maximum degree $\Delta$ and edge connectivity at least $`k\ge3`$. Charge one vertex with bit one and all others zero. Write $`T_\epsilon(z)`$ for the number of vertices whose incident edge bits have the wrong parity, minus $\epsilon$. Let $N$ be the least power of two at least $`2m^2`$. Use $N$ data bits and $m$ binary addresses of length $`\log_2 N`$, one per edge, so $`K=N+m\log_2 N`$. Use the following terms.

* For each pair of distinct edge roles and each location, include the conjunction fixing both addresses to this location. Use each unordered pair once.
* For each vertex, each injection of its incident edges into the locations, and each incident bit pattern violating its charge, include the conjunction fixing those addresses and the corresponding data bits.

There are at most $`\binom m2 N+nN^\Delta 2^{\Delta-1}`$ terms of width at most $`\max(2,\Delta)(1+\log_2 N)`$. A collision satisfies the first group. Without a collision the total charge is odd and every edge contributes twice, so a term in the second group holds. With an injection and all data zero exactly one term holds, hence all admissible positive shifts are at most one. For **every** injection and **every** fixing of the unused data, the restricted coefficient function is exactly $`T_\epsilon`$ after renaming. This is the binary addressing construction from [the earlier planted-row calculation, revision 87b3d50](https://github.com/amcnamara/research-complexity/blob/87b3d50461d99b258750126be583f07d2317bc91/branches/tiny-shifts-on-the-planted-public-activation-rows.md#prior-bounds-and-the-changed-step), using different graphs. Only its encoding is needed.

## Sum at the root

The following calculation works for any nonnegative base tensor obtained on every such slice. Suppose a $`\Sigma\Pi\Sigma\Pi`$ formula has $S$ leaves. Each top product partitions the blocks into factors, each a sum of monomials on its own blocks. There are at most $S$ top products and at most $S$ bottom monomial occurrences in total. Different top products may use unrelated partitions. Put

```math
w=2\lceil\log_2(2S)\rceil .
```

Draw a uniform injection of the $m$ roles, pin the addresses to it, and independently set the unused data to fair bits. Call the image $L$. Count only **data** blocks for factor widths, before pinning any addresses.

**Wide factors.** A monomial with data support $B$ of size $b$ fixes one bit per location there. Ignoring its address conditions can only increase its survival probability. For any $`J\subseteq B`$, sampling without replacement gives $`\Pr[J\subseteq L]\le(m/N)^{|J|}`$. Thus

```math
\Pr[\text{survival}]
\le 2^{-b}\mathbb E\,2^{|B\cap L|}
=2^{-b}\sum_{J\subseteq B}\Pr[J\subseteq L]
\le \left(\frac{1+m/N}{2}\right)^b
\le (5/8)^b .
```

Here $`m\ge2`$. Every monomial in a factor of width at least $w$ has this width or larger. With probability at least $`1-S(5/8)^w\ge1/2`$ they all die simultaneously, since $`(5/8)^2\le1/2`$. Call this event $H$. Every product containing such a factor vanishes on $H$.

**Narrow factors.** Fix one top product without a wide factor. Write $`B_j`$ for the data sets in its partition and $`a_j=|L\cap B_j|`$. A restricted factor on $`a_j\ge1`$ live bits has tensor rank at most $`2^{a_j-1}`$. Expand by pinning all but one bit to each possible word and use the remaining unary table as a factor. With no live bits a scalar suffices. Multiplying across disjoint scopes thus costs at most $`2^C`$ terms, where

```math
C=\sum_j\max(0,a_j-1).
```

Reveal the injection in role order. A new location increases $C$ by one exactly when its factor was previously hit. After $i$ draws at most $`iw`$ locations belong to hit factors. Given any prefix, the next draw multiplies the conditional expected weight relative to its current value by at most $`1+iw/(N-i)`$. Iterating **without conditioning on** $H$ gives

```math
\mathbb E\,2^C
\le \prod_{i=0}^{m-1}\left(1+\frac{iw}{N-i}\right)
\le \exp\left(\frac{wm(m-1)}{2(N-m+1)}\right)
\le e^{w/4}\le 2^{w/2}.
```

Let $Z$ sum these weights over all narrow top products, even ones that die. On $H$ the restricted sum witnesses $`R(T_\epsilon)\le Z`$. On other outcomes $`Z\ge0`$. The rank on the left is independent of the draw. Hence

```math
\tfrac12 R(T_\epsilon)\le \mathbb E Z\le S2^{w/2}\le4S^2 .
\qquad (1)
```

No independence between products, and no separate choice of a slice for different partitions, is used.

## Product at the root

Restrict a $`\Pi\Sigma\Pi\Sigma`$ formula to **any** valid slice. Its root factors are nonnegative functions on disjoint sets of live edges, all of positive mean since the target is nonzero. In sign coordinates $`z_e=(-1)^{a_e}`$ the only nonempty Walsh supports of the base are the stars at vertices. Specifically, for charge bits $`c_v`$ and incident sets $`D_v`$,

```math
T_\epsilon(z)=n/2-\epsilon-\tfrac12\sum_v(-1)^{c_v}\prod_{e\in D_v}z_e .
```

A nonzero coefficient at a star is the product of the corresponding coefficients of its intersections with the factor scopes. Each nonempty intersection must itself have nonzero coefficient in the full target, by using the constant coefficients of all other factors. Distinct stars share at most one edge and each has at least three, so no star has a nonempty proper subset in the support. Every star stays together. Connectedness places all edges in one factor. The rest are scalars, and the one remaining $`\Sigma\Pi\Sigma`$ factor has rank at most $S$ by disjointness and single-block bottom forms. This also implies (1).

## Base estimate and conclusion

Here is the needed argument from [Lee, Theorem 1.1, §§2–3](https://zenodo.org/records/24668142/files/Main.pdf#page=6). Let every set of size at most $`n/2`$ have edge boundary at least $h$ times its size. Choose an integer $`d\ge\Delta`$ with $`2d\lt hn`$. Then

```math
R(T_\epsilon)\ge \frac{\epsilon}{n-\epsilon}\,2^{(1-2/k)(d+1)} .
\qquad (2)
```

For clarity, take the linear functional that sums normalized Walsh coefficients on cuts $`\delta(U)`$ with $`|U|\lt n/2`$ and $`|\delta(U)|\le d`$, signed by $`(-1)^{\sum_{v\in U} c_v}`$. Connectedness gives distinct cuts in this list. The displayed star expansion gives value $`-\epsilon`$.

For the indicator fixing edges $F$ to prescribed signs, only cuts contained in $F$ contribute, each with magnitude $`2^{-|F|}`$ and sign given by charge and the product of the prescribed cut signs. If $`|F|\le d`$, deleting $F$ leaves a component larger than half the graph, since otherwise summed expansion gives $`hn\le2|F|`$. The contributing sets are exactly unions of the other components. Their signs multiply over components, so their sum is a product of nonnegative factors of the form one plus a sign. Otherwise, with $p$ residual components, there are at most $`2^{p-1}`$ contributions by complement pairing, and $`p-1\le2|F|/k`$ by summing boundary sizes (trivial for $`p=1`$). The value is therefore at least $`-2^{-(1-2/k)(d+1)}`$ in either case.

Divide each nonzero unary product by its maximum. Each normalized unary factor is a convex combination of the constant one and a single-bit indicator, so the normalized product is a mixture of these cylinders. Each maximum is at most $`n-\epsilon`$ by pointwise domination. Summing gives (2).

Take bounded degree, constant positive expansion and $`d=\lceil hn/2\rceil-1`$ for sufficiently large graphs. Equations (1) and (2) imply

```math
8S^2\ge \frac{\epsilon}{n-\epsilon}\,2^{hn/6}.
```

Thus even $`\epsilon\ge2^{-hn/12}`$ suffices for an exponential lower bound in $n$, and $`K=\Theta(n^2)`$. A proof allowed to use any larger admissible shift satisfies the same lower bound. For a DAG with $s$ wires, unfolding from the output gives at most $`\max(1,s)^4`$ leaf occurrences. With gates counted instead, repeated sums can use weights, repeated nonconstant children at products are impossible after pruning, and constants can be combined. Fan-in is at most the number of gates plus $`2K+1`$, which still gives a polynomial unfolding cost at this depth. The derivation convention also charging the two unshifted polynomials adds only polynomial cost [Part, Theorem 2.3].

**Explicit graphs.** For example take the degree-eight graphs of [Hoory, Linial and Wigderson, Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf), indexed by square orders. Their second eigenvalue is at most $`5\sqrt2`$. Applying the Laplacian to a centered set indicator gives edge expansion at least $`(8-5\sqrt2)/2`$. Delete loops and coalesce parallel edges, retaining expansion $`h_0=(8-5\sqrt2)/16`$ or better. Replace each vertex by a four-clique and each edge by all sixteen edges between the cliques. This simple graph has degree at most 35. Splitting a clique cuts at least three edges, and a nontrivial cut keeping all cliques intact cuts at least sixteen. For expansion, round a set $U$ to the union of cliques having at least two members in $U$, indexed by $B$. The number $r$ of changed vertices is bounded by the number of internal clique edges cut. Across each old edge crossing $B$, at least four inter-clique edges cross the original cut. Its boundary is at least $`r+4h_0\min(|B|,|B^c|)\ge h_0\min(|U|,|U^c|)`$. The construction and DNF enumeration take polynomial time.

## Scope

This changes the **family** compared with unlifted Tseitin. It uses neither a bounded mixed-product depth nor a common partition of the proof. A single vanishingly small shift outside the range could still give an efficient certificate. Unrestricted depth, the all-shifts minimum, and ordinary Boolean circuit lower bounds remain open here. In particular the Boolean function of this DNF is constant one. The coefficient count minus a specified shift is the proof obligation. There is no reduction here from an arbitrary Boolean decision circuit to this certificate.

This is a working derivation pending independent review. The encoding, the base estimate and the known failure of direct flattening under sharing are prior inputs. The proposed additional implication is (1) for the planted slices and its consequence at ordinary depth four. Priority is unresolved.

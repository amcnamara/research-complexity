# What the direction of each threshold buys

## Ordinary degrees admit two additions

Take the [noisy graph and dictionary](mixed.md#one-draw-of-the-graph) and keep the same initial weight. For tests depending increasingly on the vector of ordinary labelled degrees, use $L=2$ in (5). No restriction at all on the number of these tests is needed, even simultaneously. This includes every possible cutoff at every center. The witnessing guard must still satisfy the dictionary condition, which includes any polynomial list of raw conjunctions.

Indeed, each core vertex starts with at least $`u/4`$ optional cross edges. For $`K\le hu/64`$ original pairs, at most $`8K/u\le h/8`$ vertices can have exhausted their supply, even if earlier choices concentrated all additions there. More than $`\lceil n/1024\rceil`$ core edges join two unexhausted vertices. Avoid the guard's pivotal edges at a retained hit. Remove the chosen edge, adding one fresh cross edge at each endpoint. All degrees are preserved or increased, the guard survives and the new graph is a no of weight one greater. Restore the edge to increase the weight by two. On any other step add just the two fresh edges. The [same rank induction](blocks.md#exact-hits-only) proves $`K=\Omega(n)`$ globally.

By contrast, on one labelled star change neighbors from $`\{0,1,2\}`$ to $`\{1,2,3\}`$. Consider these three indicators on the neighbor set $S$.

```math
[|S\cap\{0,1\}|\ge2],\qquad
[3[0\in S]+|S\cap\{1,2,3\}|\ge4],\qquad
[|S\cap\{1,2,3\}|\ge3].
```

The vector changes from $`(1,1,0)`$ to $`(0,0,1)`$. Giving all three weight one loses value despite degree equality. Weighting the last by two restores the sum while two true indicators are lost. The [star argument](rows.md) preserves the value used by each comparison. Preserving every inner bit separately can be impossible even for ordinary degree written as the sum of its singleton indicators. See [the control](rows.py).

## When only the full numerical score is increasing

Suppose $`H(x)=\sum_z g_z(N_z)`$ is numerically nondecreasing on the whole cube. The individual real maps $`g_z`$ may have signed increments. For each endpoint $z$ of edge $e$, let $`\mu_{z,e}`$ be its minimum increment over all settings on that star when turning on $e$. For $`e=\{z,w\}`$ the two minima are attained together on some graph, since the two remaining star supports are disjoint. Thus $`\mu_{z,e}+\mu_{w,e}\ge0`$. Replace each map by

```math
g'_z(N_z)=g_z(N_z)-\sum_{e\ni z}\mu_{z,e}x_e.
```

Each new map is increasing. Restore the removed sum by assigning $`(\mu_{z,e}+\mu_{w,e})x_e`$ to either one of the two new maps. This preserves the total exactly with all maps now increasing. Hence the star bound even covers such tests. This structural rewriting gives no polynomial circuit price for arbitrary maps. It requires monotonicity of the **number** on all inputs. Monotonicity only of its final Boolean threshold does not assert that premise.

## A boundary test with decreasing indicators

If one allows decreasing cutoffs as well, two signed tests certify every yes on the independent-outsider planting. Their conjunction is not increasing. Write $`d_z`$ for degree, $`H=\{z:d_z\ge h-1\}`$ and $`W=\binom h2`$. Require

```math
|H|\le h,\qquad \sum_{z\in H}d_z-\sum_{z\notin H}d_z\ge2W .
\qquad (9)
```

The difference is twice the number of edges within $H$ minus twice the number within its complement. Consequently (9) is equivalent to exactly $h$ high vertices forming a clique and the remaining vertices being independent. Both conditions in (9) are nonnegative outer sums of star indicators if **decreasing inner indicators** are admitted. The first counts vertices of degree at most $`h-2`$. In the second, shift the contribution at each vertex by $`h-2`$ and the target by $`v(h-2)`$. For degree $d$ the shifted contribution is

```math
\sum_{j=0}^{h-3}[d\le j]+(2h-3)[d\ge h-1]+\sum_{j=h}^{v-1}[d\ge j].
```

On [the independent-outsider graph](rows.md#the-replacement-lemma) all outsiders have degree at most $`h-2`$ even at maximum cross levels, by uniqueness. Thus (9) holds on every undeleted graph. A positive rank with two levels on this promise can use

```math
R=\left[\sum_{\{z,w\}}x_{zw}[z\in H][w\in H]\ge W\right].
```

It is one at each such yes and zero after deleting a core edge, because no outsider becomes high. The signed tests imply $`R=1`$ on the entire cube, and the rank-zero lower cut is automatic. Constant true guards with names zero at rank one and $n$ at rank zero suffice on the promise.

**Costs.** All degree thresholds use at most $`2v(v-1)^2`$ binary AND and OR gates by prefix counting. Two ANDs per edge and at most $`2n^2`$ further binary gates compute the rank. On the promise this rank bit itself gives the answer with zero NOTs. If implementing the signed certificates too, complement at most $`v(h-1)`$ degree thresholds and charge that many NOTs. The two outer counts cost $`O(n^2)`$ binary gates by repeating wires for the displayed integer coefficients, since each count has $`O(n)`$ entries with repetition. Add one AND for their conjunction. These signed tests would not be available for free in a positive implementation.

**First failures.** With an isolated $h$-clique, adding a single edge among outsiders at $`h\ge4`$ keeps them low but breaks (9). Thus the certificate fails already with noise on the outside. The positive rank itself has false positives globally. A complete bipartite graph with parts as equal as possible has all vertices high and at least $W$ edges, yet no $h$-clique for $`h\ge3`$. Neither construction supplies a global directional cover on native HC.

[signed.py](signed.py) verifies the shifted formula and equivalence in (9) on every labelled graph of orders five, six and seven. It counts respectively 160, 1,280 and 46,585 accepting graphs among 1,024, 32,768 and 2,097,152. Run `python3 -B signed.py` from this ticket directory.

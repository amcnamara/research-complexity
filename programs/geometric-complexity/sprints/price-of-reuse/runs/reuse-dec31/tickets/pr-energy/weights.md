# When can another comparison avoid the preceding ones?

**ENERGY · [Slack](../../../../../../OBLIGATIONS.md) · author result.** On a fixed compatible pool, the best length under the insertion rule in [the brief](../../../../SPRINT.md) is within a factor of three of the reciprocal optimal energy. A common metric controlling the crossed losses places a constant ceiling on both quantities. The metric can vary between groups at the cost of a factor equal to the number of groups.

## Optimized and adaptive choices

Take a finite nonempty family of switches from a single experiment, including every crossed reading. Allow repeats as separately labeled occurrences. Write $`A_{ij}`$ for the negative gap at start price $i$ on the fixed end column $j$. Assume $`A\ge0`$ entrywise and $`A_{ii}\gt0`$. Let

```math
 K_{ij}=\min\{1,A_{ij}A_{ji}/(A_{ii}A_{jj})\},\qquad
 E(x)=x^\top Kx,\qquad m=\min_{x\ge0,\ \sum_i x_i=1} E(x).
```

This is the test in (2) of the brief, pinned at `abe7aa3861c296222cf8a3837ba67764172b8619`. It certifies at most $`1/m`$ physical negative inequalities by this test alone. For the lower certificate, normalize each nonnegative rank-one payment on the diagonal by that diagonal entry. The normalized vectors have mass one. The sum of equal-index products for two vectors is at most both one and the full crossed product ratio. Cauchy on their weighted mean gives $`1/a\le E(x)`$ for any such factorization with $a$ terms.

Take a minimizer $p$, which exists by compactness. Varying it towards each point mass shows $`(Kp)_i\ge m`$ for every $i$, with equality on its support by averaging. This needs no positive semidefiniteness. Also $`m\gt0`$ by the unit diagonal.

For **any** nonnegative preceding weights $h$ on the pool, of total $W$, a probe drawn from $p$ sees expected interaction

```math
 p^\top Kh=mW+\sum_i h_i\big((Kp)_i-m\big).
```

The excess is nonnegative. If the right side is below one and each previously used weight is at least one, some fresh probe has interaction below one. With arbitrary positive weights on the preceding set $P$, it suffices that the right side be below $`1-p(P)`$, by discarding $P$ from the average. Conversely the history $`h=p/m`$ blocks every candidate at threshold one. These are statements about weights, which can differ from unit insertions.

For unit insertions within the support of $p$, every history of length $`k\lt 1/m`$ extends, since its expected interaction is $km$ and each used probe sees at least one. For **any** list obtained by appending at interaction strictly below one, its uniform energy is at most $`(k+2(k-1))/k^2`$. Thus the maximum length $L$ satisfies

```math
 \lceil 1/m\rceil\le L\le 3/m.
```

In particular there is no asymptotic escape by optimizing the weights if **all orders** stop early. A poor first choice alone says much less. All assertions here keep the pool fixed. Recomputing old columns during insertion changes the problem.

## Four directed edges

Partition the comparisons into $g$ nonempty groups. In each group suppose there is a nonnegative array $C$ with positive diagonal, positive row scales $s_i$ and a common distortion $`T\ge1`$ satisfying

```math
 C_{jj}\le C_{ij}+C_{ik}+C_{jk},\qquad
 A_{ij}\ge s_i C_{ij},\qquad A_{ii}\le T s_i C_{ii}.                 \qquad (1)
```

All indices here range over the group. For example $`C_{ij}=d(u_i,v_j)`$ in any metric satisfies the first inequality by the path from $`u_j`$ through $`v_k,u_i`$ to $`v_j`$. No restriction is imposed on the other crosses beyond nonnegativity. Put $`\delta=1/(24T^2)`$. Then for **every** probability vector,

```math
 E(x)\ge\frac{\delta}{6}\sum_{G}\left(\sum_{i\in G}x_i\right)^2
       \ge\frac{\delta}{6g}.                                         \qquad (2)
```

To prove it, write $`l_i=C_{ii}`$. Orient $`i\to j`$ if $`4 C_{ij}\lt\min(l_i,l_j)`$. Both directions are allowed. Unless at least one orientation is present,

```math
 l_i l_j\le24 C_{ij} C_{ji}.
```

Indeed, say $`l_i\le l_j`$. Then $`l_j\le C_{ij}+l_i+C_{ji}`$ by (1). Multiply by $`l_i`$ and bound the three terms by $4,16,4$ times the product of crosses respectively.

Among **any four** positions in a group some pair must satisfy that product bound. Otherwise choose a shortest position. Two other positions both point to it or both are pointed to by it. Using an orientation between those two gives a triple $`i\to j\to k`$ with $`i\to k`$ and a shortest position at one extreme. Each of $`C_{ij}, C_{ik}, C_{jk}`$ would be below $`l_j/4`$, violating (1). Three positions can fail, by taking the three edges of a directed triangle on distinct metric points. In this case each pair has a zero cross.

The pair found has $`K_{ij}\ge\delta`$. Draw four times independently within the group from its normalized weights, allowing repeated positions. The sum over six pairs is at least $`\delta`$ in every outcome. Its expectation is six times the conditional energy. Multiply by the squared group mass and sum, omitting empty support. Cauchy proves (2). In particular no choice of unit insertion order reaches length exceeding $`18g/\delta`$.

There is a sparse obstruction even before optimizing. In each group greedily retain a maximal subset with all distinct pair interactions below $`\delta`$. There are at most three positions per group. Every candidate has interaction at least $`\delta`$ with a retained position, including itself if retained. Thus a distribution uniform on these at most $3g$ positions has interaction at least $`\delta/(3g)`$ with every candidate. This gives one blocking weighted history after rescaling. It does not assert that an arbitrary short initial list blocks everyone.

## Controls and comparison

* All ones gives energy one. The identity gives minimum $`1/k`$ in order $k$. Diagonal one and all other entries $`1/k`$ gives $`E(x)=1/k^2+(1-1/k^2)\sum_i x_i^2`$, minimized at uniform weights with value at most $`2/k`$.
* Adjoin to the identity a first row and column of ones. Starting there prevents the next insertion. The remaining $k$ positions admit length $k$ and uniform energy $`1/k`$. Indeed putting mass $p$ on the first position costs at least $`2p-p^2+(1-p)^2/k\ge1/k`$. This array of order $`k+1`$ can be read as negative gaps on a cube with unit coordinate prices and the displayed columns as points. The controls do not assert legal register switches with positive witnesses.
* For the directed cycle control in the brief all pair interactions equal one. An entrywise dominated nonnegative rank-one term has diagonal product at most $`\varepsilon^3`$ and hence diagonal sum at most $`2+\varepsilon`$. Thus (2) of the brief and the diagonal test (3) can distinguish different features of a table.
* [Braun and Pokutta, Corollary 6.1](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=21) (TR13-056, revision 5, 23 June 2016) take a set of $k$ positive entries of a nonnegative matrix. Their base-two logarithmic certificate subtracts from $`\log_2 k`$ the sum of **unclipped square roots** of crossed ratios over ordered distinct entries, divided by $k$. On our selected diagonals this penalty is at least $`k E(\mathrm{uniform})-1`$ since each root dominates the clipped ratio. The certificate is therefore at most $`\log_2 k+1-km\le\log_2(1/m)+O(1)`$. The floor in (2) limits this application too. Other entries or a different nonnegative rank bound may behave differently.

[Energy.lean](Energy.lean) checks the four-position product argument and its averaging for **one group**, assuming a symmetric nonnegative kernel that detects the product bound. Global grouping, optimization and the geometric premise are by hand. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [controls.py](controls.py) checks the arrays above and all 455,126 four-edge multisets on the three-bit cube. No independent review or priority claim.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-energy
python3 -B "$d/controls.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Energy.lean")
node graph/github_math.cjs "$d/weights.md"
```

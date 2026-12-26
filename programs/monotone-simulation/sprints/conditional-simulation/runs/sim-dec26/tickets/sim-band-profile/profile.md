# When short intervals consume the saving

**BAND · sim-band-profile · partition.** At one common polynomial degree a growing saving by the interval selector is possible exactly when, for each fixed width, all but a vanishing fraction of **weights** lie in some certified interval of at least that width. Those intervals can overlap arbitrarily. For a common ordinary width with singleton exceptions, fragmentation alone can change the charge by at most one NOT. It can change whether a specified budget is met.

## Cost model and exact selector

Fix $A$ and a total increasing bit $`f_n`$ of hypothetical ordinary size at most $`n^A`$ eventually. Use one exact nonuniform Boolean DAG, binary AND and OR, unary NOT including at inputs, free constants, wires and fan-out, arbitrary depth. If $`f_n(0)=1`$ use the constant one. Otherwise partition weights $`1,\ldots,n`$ into $K$ consecutive nonempty intervals. A certificate is a positive circuit on the original inputs correct on **every** word in its interval. Answers elsewhere are free. A certificate works on each subinterval at the same cost.

Write $S$ for the number of gates in the union of the chosen certificates, counting actual common gates once. Disjoint copies give $`S=\sum_i s_i`$. The following implementation builds its selector separately, without simplifying constant inputs. Its exact charge is

```math
q=\lceil\log_2 K\rceil,\qquad P=2^q,\qquad
S+n(n-1)+4(P-1-q)+3K-2+q \quad\text{gates including }q\text{ NOTs}. \qquad (1)
```

* Compute all weight thresholds $`T_i=[|x|\ge i]`$. On adding input number $`b\ge2`$, update the first and last by one OR and one AND, respectively. Each interior update is $`T_i\lor(x_b\land T_{i-1})`$ on the previous row. This costs $`2(b-1)`$ gates, with a single wire in row one.
* Number the intervals from zero. Their internal left thresholds give the list $`C_i=[j\ge i]`$ for $`1\le i\lt K`$ at interval index $j$. Assign $j=0$ at zero weight. Append constant zeros through $`i=P-1`$.
* To invert a list of this form with $`2h`$ possible indices, negate $`C_h`$ once to get $`a=[j\lt h]`$. For $`1\le i\lt h`$ form $`D_i=C_{h+i}\lor(a\land C_i)`$. These are exactly the cuts of $`j\bmod h`$. Recursively obtain their complements, then return $`a\land\neg D_i`$ at position $i$, $a$ at $h$ and $`a\lor\neg D_i`$ at $`h+i`$. The empty list costs zero. Each level uses $`4(h-1)`$ binary gates and one NOT, giving (1) by summing the halved powers.
* AND each answer with its left threshold, including $`T_1`$ on the first. Also AND with the complemented next boundary except on the last. Combine by $`K-1`$ ORs. Exactly one answer is exposed at each positive weight, none at zero. This costs $`3K-2`$ binary gates, also when $K=1$.

The charge $q$ is necessary for the **simultaneous internal complements**. Along a maximal increasing chain, each successive NOT in topological order splits each segment of constant earlier NOT outputs into at most two, since its argument there is increasing. All output wires are increasing within each final segment. The complemented cuts fall at $`K-1`$ distinct steps, requiring at least $K$ segments. A circuit for the target alone has no such output requirement.

For an exact gate cap compare (1) with the cap on the same partition. If every certificate costs at most $`n^C`$ for one fixed $C=C(A)$, (1) is $`O(n^{\max\{C+1,2\}})`$ since $`K\le n`$ and $`P\lt2K`$. Conversely a polynomial total limits each individual size. This equivalence allows a change of fixed degree. Minimizing the interval count need not minimize size at a prescribed numerical cap.

For additive saving $s$ from $`\lceil\log_2 n\rceil`$, test $`K\le 2^{\lceil\log_2 n\rceil-s}`$ exactly. The saving differs from $`\log_2(n/K)`$ by less than one, so it diverges exactly for $`K=o(n)`$ at the specified lengths.

## Interruptions and truncated ends

Suppose $e$ designated exception intervals each take one slot, with no slot crossing a designated boundary. Within each remaining run of length $`L_i\gt0`$ any block of at most $`d_i\ge1`$ is certified. Use only these options. For $R$ runs the minimum is

```math
K=e+\sum_{i=1}^{R}\left\lceil L_i/d_i\right\rceil
 =e+\sum_{i=1}^{R}\left(\lfloor L_i/d_i\rfloor+[d_i\nmid L_i]\right). \qquad (2)
```

Each run needs that many blocks by capacity, attained by full blocks and its own residual block if needed. The $`s_i`$ in (1) must include a circuit for every residual block, even a copy of a full-width circuit. If a designated region needs further subdivision, use its own length and cap as another run. In general (2) is sublinear exactly when $e$, $R$ and $`\sum_i L_i/d_i`$ are all sublinear. When exceptions alone separate runs, $`R\le e+1`$.

For $e$ singleton exceptions and common cap $d$, let $`g=n-e`$ and $`r=\min(e+1,g)`$. Over placements at this same total ordinary width,

```math
K_{\min}=e+\lceil g/d\rceil,\qquad
K_{\max}=e+r+\lfloor(g-r)/d\rfloor. \qquad (3)
```

Cluster the exceptions at an end for the minimum. For $R$ runs count one initial weight in each. The additional slots total $`\sum_i\lfloor(L_i-1)/d\rfloor\le\lfloor(g-R)/d\rfloor`$. Concentrate the excess weights in one run for equality. The bound is nondecreasing in $R$ and $r$ runs are attainable, using one separating singleton per gap. When $g=0$ both counts are $e$.

Thus $`K_{\max}\le K_{\min}+e\lt 2K_{\min}`$ for $`g\gt0`$. For growing savings the necessary and sufficient conditions are $`e=o(n)`$ and $`d\to\infty`$. For a specific budget the placement still matters. Take $`t=2^h\ge2`$, $`n=t^2+t`$, $`e=d=t`$. One ordinary run gives $`K=2t`$. Splitting into $t$ unit runs and a last run of length $`t^2-t`$, separated by the same $t$ exceptions, gives $`K=3t-1`$. The NOT charge rises from $`h+1`$ to $`h+2`$. Conversely even a single certified block on half the weights leaves linear cost if every other weight takes a singleton slot.

## Arbitrary overlapping certificates

Fix a collection of allowed intervals closed under taking subintervals, including singletons. They may be supplied witnesses or all witnesses at one per-circuit cap. Singletons are available at a fixed polynomial degree under the source hypothesis. On weight $w$ replace each negative input literal by $`[|x_{\ne i}|\ge w]`$ for the omitted bit $`x_i`$. Compute both signs of every ordinary gate by De Morgan duality. This costs at most $`2n^A+O(n^3)`$ positive gates per layer. These fallback circuits alone give no wider promise.

The minimum $K$ equals the maximum number of weights such that no allowed interval contains two of them. Indeed, starting at the first uncovered weight, take a block reaching as far right as possible and repeat. No allowed interval contains two of the recorded starts, since it could be trimmed to the first and extend its block. This proves optimality by counting. This argument concerns existence with a given collection.

Let $G$ count weights in **some** certified interval of length at least $d$ and put $`E_d=n-G`$. For every $`1\le d\le n`$,

```math
E_d\le(d-1)K,\qquad
K\le E_d+2\left\lfloor\frac{G}{d+1}\right\rfloor+[G\bmod(d+1)=d]. \qquad (4)
```

Only blocks shorter than $d$ can contain bad weights, giving the first bound. For the second, delete the bad weights from the line and number the surviving positions from one. The $t$ surviving recorded starts $`x_1,\ldots,x_t`$ have sentinels $`x_0=0`$ and $`x_{t+1}=G+1`$. Each such start has a witness of length $d$ containing no other start. Every position of that witness survives. Thus $`x_{i+2}\ge x_i+d+1`$ for $`0\le i\lt t`$. For $`t=2b`$ start at $`x_1\ge1`$ to get $`G\ge b(d+1)`$. For $`t=2b+1`$ start at zero to get $`G\ge b(d+1)+d`$. Add at most $`E_d`$ deleted starts.

The upper bound is **sharp for every feasible pair** $`(G,d)`$ in this model. Place all bad weights as forced singletons. Write $`G=b(d+1)+u`$ with $`0\le u\le d`$. Use $b$ disjoint runs of length $`d+1`$, each capped at $d$ with no crossings between runs. If $u=d$, add one more run of length $d$. If $`0\lt u\lt d`$, lengthen one of the runs by $u$, still requiring just two blocks. In that case $`b\ge1`$ since $`0\lt G\lt d`$ is impossible. This realizes (4), including $G=0$.

Consequently $`K=o(n)`$ iff $`E_d=o(n)`$ for **every fixed** $d$ at the **same** cap. Indeed (4) gives limiting upper fraction at most $`2/(d+1)`$ for each such $d$. Equivalently one may exhibit any $`d(n)\to\infty`$ with $`E_{d(n)}=o(n)`$. For necessity choose $`d=\lfloor\sqrt{n/K}\rfloor`$ in the first bound. For example $`E_d=O(n/d)`$ at one growing width suffices for saving $`\log_2 d-O(1)`$. This counts weights equally, regardless of their binomial mass.

## Scope and checks

These extrema price the available certificates. They impose no lower bound on an increasing function under redesign. Even a projection can be supplied with a deliberately fragmented collection. The [opening argument](https://github.com/amcnamara/research-complexity/blob/66c07b7d78f646a4ed85de2b781f0c20451f8bba/programs/monotone-simulation/STRATEGY.md) already counts supplied blocks. [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) uses fixed widths with a degree depending on width. That quantifier does not supply (4) at one cap. Joint inversion is classical [Fischer](https://doi.org/10.1007/3-540-07407-4_9). Compare the [earlier selector](https://github.com/amcnamara/research-complexity/blob/66c07b7d78f646a4ed85de2b781f0c20451f8bba/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check/review.md) and [linear inversion on restricted sequences](https://www.jstage.jst.go.jp/article/transinf/E93.D/2/E93.D_2_257/_pdf#page=5). The derivation here is self-contained. Priority remains open.

[Lean 4.19.0](Profile.lean) checks the two-step spacing implication from private bands with sentinels (`goodPivots`) and the logical fold and recovery identities (`foldStep`). Both report only `propext`, `Classical.choice` and `Quot.sound`. The extraction of pivots, gate realization and asymptotic claims are hand arguments. [Python](profile.py) compares (2)–(3) with prefix minimization on 90,114 placements and caps through 12 weights. For all 6,917 downward-closed interval collections through nine weights it tests optimality and (4), including attained maxima across 59,279 collection/width pairs. It evaluates every selector on every word for all 1,023 partitions through ten bits, checking the masks and counts on 699,050 pairs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-profile
python3 -B "$dir/profile.py"
(cd lean && ~/.elan/bin/lean "../$dir/Profile.lean")
node graph/github_math.cjs "$dir/profile.md"
```

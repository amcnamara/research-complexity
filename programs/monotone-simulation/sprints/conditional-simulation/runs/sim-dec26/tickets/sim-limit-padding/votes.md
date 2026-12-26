# Which randomized statements give an exact positive answer?

A law below is a finite input-independent distribution over one-output circuits in the [benchmark model](layers.md). The law is external, with no free coin inputs to the eventual exact circuit. Signed advantage $`\gamma\gt0`$ requires success at least $`(1+\gamma)/2`$ at **each** promised word. All size exponents and constants are independent of the length. Logs are binary.

## Positive draws

On any common promise at length $N$, polynomial mean size and inverse-polynomial signed advantage suffice for a polynomial **exact positive** circuit there when every draw is positive. Sample $`J=\lceil 8(N+1)/\gamma^2\rceil`$ independent circuits. The probability that some promised word fails strict majority is at most $`2^N\exp(-J\gamma^2/2)\lt1/4`$ by Hoeffding. With probability at least $3/4$ total size is at most four times the mean total by Markov. Fix one successful list for all words, then take strict majority by positive counting. Cost for mean size $S$ is at most $`4JS+2J^2`$. No efficient choice of list is asserted.

Two controls on **native HC** exhibit the missing hypotheses.

* **Layer average.** At every weight $`w\in I_N`$ the uniform word contains a given clique of size $k$ with probability at most $`(w/N)^{\binom{k}{2}}`$, by sampling without replacement. Here $`k=\lceil v/2\rceil`$ and $`N=\binom v2`$. A union bound over at most $`2^v`$ vertex sets gives probability $`2^{-\Omega(N)}`$ of any such clique. Constant zero is exponentially accurate on each of these layers. Yet every layer contains yes words because $`\binom k2\le w`$, and [equation (6)](caps.md#putting-the-control-inside-both-targets) excludes every polynomial positive answer on the entire middle third under the sparse input. Most words in each layer give no pointwise guarantee.
* **Strict success with no lower bound on the gap.** Let $`R=\binom vk`$. Choose constant one with probability $`(R-1)/(2R-1)`$, otherwise a uniformly chosen positive clique term (the conjunction for one vertex set). Each draw costs at most $N$ gates. The signed advantage is at least $`1/(2R-1)`$ on the whole cube. Conversely (6) on the entire middle third and the sampling bound imply $`2^{\Omega(\sqrt N)}\le N^{O(1)}\gamma^{-4}`$ for any positive law of polynomial mean size. Thus the best achievable whole-cube advantage on native HC has scale $`2^{-\Theta(\sqrt N)}`$ under the sparse input. This concerns external laws. It assigns no tape length.

If draws contain internal NOTs, majority generally pays for all the sampled negations. A success probability alone does not establish preservation of the NOT budget by this step.

## The literal criterion on a single fixed target

For either benchmark $T$, consider the following claim at all sufficiently large allowed $N$. There is a law computing $`T_N`$ on the full cube with polynomial mean size, constant mean number of **distinct complemented inputs** and signed advantage at least $`c\log N/N`$ for some fixed $`c\gt0`$. Only raw input NOTs are allowed, with arbitrary fan-out.

**Claim.** This single-family law implies the [universal logarithmic band statement](layers.md#consequences-with-one-size-degree). Conversely that statement implies the law under the ordinary polynomial size assumption for $T$ itself. The equivalence under that assumption needs no matching hardness. The proof adapts [the earlier universal criterion](https://github.com/amcnamara/research-complexity/blob/7fec979b68a6567eeaf8709ab3add8646a9ea0b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-092058-literals.md). There is no premise here about a law on an auxiliary target with shift controls.

**First reduce to native HC.** For K3 at $`N=8v^2`$ use the opposite-child restriction, fixing all ignored variables. Constant inputs, including their complements, become constants. The remaining law is for every native HC length $`n=\binom v2=\Theta(N)`$. Thus size is still polynomial, the complement count cannot increase and advantage is at least a positive constant times $`\log n/n`$. For native HC take $n=N$ directly.

**Average over labels.** Independently of each draw, relabel the vertices by a uniform random permutation. HC is invariant. Let $T'$ be the set of distinct positions used negatively by this relabelled draw, $`b=\mathbb E|T'|`$, $`u=\sum_{i\in T'}x_i`$, and $y$ its output bit. Each fixed edge sees every edge with equal probability, since exactly $`2(v-2)!`$ permutations carry one unordered pair to another. Thus

```math
\mathbb E[u+y\mid x]=b|x|/n+\Pr(y=1\mid x). \qquad (8)
```

Only edge transitivity is used. The labelled graphs of a given weight can belong to many orbits. The original circuit can be asymmetric, and there is no independence assumption on $u$ and $y$.

**Positive cuts.** For each draw and each $`0\le j\le |T'|`$, let $`D_j`$ be the draw with each $`\neg x_i`$ replaced by the positive test for at least $j$ ones among $`T'\setminus\{i\}`$. This replacement is exact when $u=j$. Consequently

```math
[u+y\ge j+1]=[u\ge j+1]\lor([u\ge j]\land D_j).
```

These cuts sum to $u+y$ and cost a polynomial in $n$ times the draw size plus a polynomial in $n$. For example use a shared counting table for each omitted index and at most $n+1$ copies of the positive part. This includes $`T'=\varnothing`$.

On an interval of $d$ weights with $`b(d-1)\le\gamma n/2`$, each yes word exceeds each no word in expected score by at least $`\gamma/2`$. At a constant upper bound on $b$ this allows $`d=\lfloor c'\log n\rfloor`$ for some $`c'\gt0`$. Sample $`J=\lceil128(n+1)^3/\gamma^2\rceil`$ draws with relabellings. Each score is in $[0,n+1]$. Hoeffding and a union bound give probability at most

```math
2^{n+1}\exp\!\left(-\frac{J\gamma^2}{32(n+1)^2}\right)\lt1/4
```

of any empirical mean error above $`\gamma/8`$. By Markov on total size, one polynomial list works everywhere. A single integer threshold of the resulting positive cuts separates every yes word from every no word in the band. Use a constant for a one-sided band. Taking a band beginning at $`\lceil n/2\rceil`$ and applying the [fixed-family transfer](layers.md) proves the claim in this direction. In particular the exact circuit here is required only on the band. Extending to the whole cube by the partition method costs selectors.

More generally, under (6), polynomial mean size and $`\gamma\ge n^{-O(1)}`$ force $`\gamma n=O(b\log n)`$ on native HC. Indeed choose the largest permissible $d$ up to $`\lfloor n/8\rfloor`$. The circuit above has a common polynomial exponent, so $`d=O(\log n)`$. In particular $b=0$ is impossible here. The same bound holds on K3 at every sufficiently large length with $N$ replacing $n$, by the restriction at its actual $`v=\lfloor\sqrt{N/8}\rfloor`$. This uses no assumption of a small exact ordinary circuit. The constant in this comparison may depend on the mean size and inverse gap exponents.

**Converse.** With the stated ordinary size hypothesis for $T$, padding in the universal assertion supplies one common degree for every interval of at most $`d=\lfloor c'\log N\rfloor`$ source weights. For each $`i=0,\ldots,N+d-1`$, take such a positive answer on $`[i-d+1,i]\cap[0,N]`$ clipped to zero below and one above by positive thresholds. Append the $N$ individual negative literals. On a word of weight $w$ the resulting list has

```math
w+d\,T_N(x)+(N-w)=N+d\,T_N(x)
```

ones. Choosing uniformly among the $2N+d$ entries gives advantage $`d/(2N+d)`$ and at most one negative literal per draw. Thus the two existence statements are equivalent under the stated ordinary-size premise. Their truth remains open.

## Why averaging the internal guard can fail even on HC

Take $v=2k$ with $`k\ge3`$ and equal weight $`w=k^2`$. A balanced complete bipartite graph is a no word with no isolated vertex. A yes word can contain a clique of size $k$ and still have an isolated vertex because $`\binom k2\le w\le\binom{2k-1}2`$. Let $g$ test whether a uniformly chosen vertex has a neighbor. Its mean on the yes word is smaller by at least $1/v$. Transitivity makes the mean of an edge literal linear in the weight, but does not do so for this guard.

To see an actual reversal, assume native HC has polynomial ordinary size. The sliding vote above is available at $d=1$ without any logarithmic hypothesis. On one layer of weight $j$, complementary inputs equal the positive thresholds for $j$ ones among the other inputs. Compute both polarities of every ordinary gate by De Morgan duality on those literals and clip the answer. This gives the required positive single-layer answers with one polynomial size degree.

With probability $1/2$ use that sliding law with advantage $`\gamma=1/(2N+1)`$. With probability $1/4$ each use $g$ or its complement. Success remains pointwise with advantage $`\gamma/2`$, with at most one NOT per draw. Try the natural correction of adding the input to the NOT when present. For a switch between two positive branches this gives positive score cuts since the frozen branch at negated value one dominates the other. But on the two words above the difference in expected corrected score, yes minus no, is at most

```math
\gamma/2-1/(4v)\lt0.
```

Even a vertex-symmetric law can therefore defeat this scoring step. The same dilution works with $`d=\Theta(\log N)`$ if such sliding votes become available. Cancelling the balanced pair by redesign removes this particular failure. No impossibility for general internal-NOT laws follows.

## Verification

[Votes.lean](Votes.lean) proves `averaging` under a finite permutation hypothesis, the local identities `literal` and `scoreCut`, and the gap sign `reversed`. Use the [same Lean environment](layers.md#checks-and-provenance) with `Votes.lean`. All four declarations printed only `propext`, `Classical.choice` and `Quot.sound`. Run `python3 -B votes.py` for the [finite controls](votes.py) on 812 edge pairs, 15,366 cut cases, 29,818 sliding vote cases and 998 guard and strict-advantage calculations. Concentration, circuit semantics, graph realizations and asymptotics are hand arguments. Compare the [prior strict tape analysis](https://github.com/amcnamara/research-complexity/blob/dab3055f048090b2f44b79aaf80ba29b4f49f4b7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-085058-strict.md) on other families. Neither the universal nor the fixed-target existence hypothesis is proved here.

# Sharp counts of edges available for a native projection

Use the one-use projection, promise, gate counts and notation of [the placement proof](placement.md). A data bit can use any link of $U$, the complement of the negative support $R$. Write $`M=|E(U)|`$. The support results quantify over graphs, independently of whether any efficient signed circuit has a given support.

**Consequence for the sprint.** It suffices to omit negative literals on **any polynomial number** of edges at the larger lengths, in the precise sense $`M\ge c V^\delta`$ for fixed $`c,\delta\gt0`$. This allows almost every input to be read negatively. One fixed degree and one signed circuit per length correct throughout a growing central band are still required. In fact the existence question with this extra representation hypothesis is equivalent to the positive central band question at some fixed degree. Below we quantify the length change, including a version for irregular lengths.

## How many eligible edges can still fail?

For given $v,V$ let $`b(v,V)`$ be the most edges in a graph $U$ on $V$ sites that admits **no** injection of the $`n=\binom v2`$ labels satisfying the incidence rule

```math
L(p)\cup L(q)=e\quad\text{on each link }\phi(e)=\{p,q\},
```

where $L$ denotes intersection of incident data labels. Then

```math
\begin{aligned}
b(v,V)&=(2/27+o(1))v^3 &&\text{if }V\ge512v^2,\\[0pt]
b(v,V)&=(1+o(1))vV &&\text{if } v(\ln v)^2=o(V),\quad V=o(v^2).
\end{aligned} \qquad (5)
```

The lower examples prohibit **any** one-use, constant-completed HC projection correct on two adjacent central weights. The upper bounds with any fixed positive slack on the leading coefficients give projections into **every** allowed central interval of adequate width, with the full padding included. In the first range even an arbitrary placement passing the incidence test has enough room since $`h\le2n`$ and $`64(37v+6n)\le512v^2`$ eventually. In the second range the proof constructs placements with $`h=o(V)`$. No sharp interpolation at $`V\sim\lambda v^2`$ for small constant $`\lambda\gt0`$ is needed here.

### The bipartite obstruction

Take $`U=K_{s,t}`$ with any extra sites isolated. Color each used site of the first side by one common old endpoint, arbitrarily if it has none. At most $s$ colors occur. Each label avoiding all those colors has empty intersection at its first site. By the incidence rule its second site must supply both endpoints and therefore is private to this link. Consequently

```math
t\ge \binom{v-s}{2}\qquad(0\le s\le v). \qquad (6)
```

For the first range take $`s=\lfloor v/3\rfloor`$ and $`t=\binom{v-s}{2}-1`$. This violates (6) with $`st=(2/27+o(1))v^3`$. For the second range take $`s=v-\lceil\sqrt{2V}\rceil-2`$ and $`t=V-s`$. Now $`s=(1-o(1))v`$, $`t=(1-o(1))V`$ and (6) again fails.

### A common reduction for the upper bounds

If there are at least $`2n`$ nonisolated sites, two-color a spanning forest on them with no isolates. Choose $n$ vertices from its larger color class. Give each one link to any neighbor in the opposite class along the forest. These are distinct links with private endpoints. They carry arbitrary labels. This settles that case in the first range.

Hence in the two ranges respectively we can take $`W=v^2`$ or $`W=V`$ as an upper bound on the number of nonisolated sites. Choose an integer $T$ with

```math
v\ln v=o(T),\qquad T^2=o(vW).
```

Use $`T=\lceil v^{4/3}\rceil`$ in the first range. The rounded geometric mean of $`v\ln v`$ and $`\sqrt{vW}`$ works in the second. Call vertices of degree at least $T$ high and all others low.

We first seek $v$ disjoint groups of sites, one per old vertex, with at least $T-v$ distinct neighbors per group in a common pool disjoint from all groups. Assume that the groups together use $`o(W)`$ sites. Such groups suffice. Independently retain each nonisolated pool vertex with probability $`p=\sqrt{v\ln v/T}`$ and color retained vertices uniformly and independently in $v$ colors. The probability that a group misses a color is at most $`\exp(-p(T-v)/v)`$. The union bound over $`v^2`$ tests tends to zero. With probability tending to one, at most $`\sqrt p\,W=o(W)`$ sites were retained by Markov's inequality. For each old pair use one edge from the first color's group to a neighbor of the second color. Each chosen physical edge determines its old pair, hence the links are distinct. Every site has its own color in its common labels. This passes the rule with $`h=o(W)`$.

* If there are at least $v$ high sites, take $v$ as singleton groups and all other nonisolated sites as the pool.
* If there are at least $`\eta vW`$ low-low edges for any fixed $`\eta\gt0`$, split low vertices into two sides with at least $`\eta vW/2`$ crossing edges by averaging. The right side is the pool. Build groups successively on the left. While a group's right neighborhood has size less than $T$, add an unused left vertex contributing at least $`\eta v/4`$ new right neighbors.

For the latter step each group uses at most $`\lceil4T/(\eta v)\rceil`$ vertices. Throughout, the previously used left vertices, including the current group, exclude at most $`v\lceil4T/(\eta v)\rceil T`$ crossing edges. The current neighborhood excludes at most $`T^2`$ more. Both bounds together are $`o(vW)`$. The remaining at least $`\eta vW/4`$ edges have at most $W$ nonisolated left endpoints, justifying the step. All groups together have size $`O_\eta(T)=o(W)`$.

Thus on any sequence of failures we may assume fewer than $v$ high sites and $`o(vW)`$ low-low edges. Otherwise pass to the relevant subsequence and apply the construction. In the second range, at most $`vV`$ edges meet a high site. This proves the second upper bound with any fixed slack, including the required room.

### The cubic bound

Suppose in the first range that $`M\ge(2/27+\varepsilon)v^3`$ along a failing sequence for fixed $`\varepsilon\gt0`$. Let $a$ be the number of high sites, so $`a\lt v`$. Call a low vertex good if it has at least $`v^{2/3}`$ high neighbors. Write $g$ for the number of good vertices. Edges between high sites contribute $`O(v^2)`$ and edges from high to other low sites at most $`v^{8/3}`$. By the reduction,

```math
ag\ge(2/27+\varepsilon/2)v^3,\qquad
g\ge\binom{v-a}{2}+(\varepsilon/2)v^2 . \qquad (7)
```

Indeed $`a\binom{v-a}2\le(2/27)v^3`$ by maximizing $`x(1-x)^2/2`$ on the unit interval, with maximum at $`x=1/3`$. We have $`0\lt a\le v`$.

Reserve a set of $`o(v^2)`$ nonisolated low sites and color them so every high site sees every color there. The same sampling proof works with probability of retention $`v^{-1/6}`$ and $`T-v`$ available neighbors, so the union bound is at most $`v^2\exp(-(T-v)v^{-7/6})=o(1)`$. The probability the size exceeds $`v^{23/12}`$ is $`O(v^{-1/12})`$.

Set aside $`o(v)`$ high sites so that every good site has a neighbor among them. Sample high sites independently with probability $`v^{-1/3}`$. The probability any good site is missed is at most $`v^2\exp(-v^{1/3})`$, and the probability of more than $`v^{5/6}`$ sampled sites is $`O(v^{-1/6})`$.

Give the other high sites distinct old colors. For every pair involving such a color choose a link from its high representative to a reserved low neighbor of the partner's color. If both have high representatives choose just one orientation. These links are distinct and each endpoint supplies its color. There remain at most

```math
\binom{v-a}{2}+o(v^2)
```

pairs. By (7) there are enough good vertices **outside** the reserved low set to give each remaining pair its own private site. Link it to any of its neighbors among the high sites set aside. These links are disjoint in sites from the earlier ones, and their private ends supply both labels. This contradicts failure and proves (5).

## Fixed powers and tight length changes

Assume $`M(V)\ge c V^\delta`$ eventually for fixed $`c\gt0`$ and $`0\lt\delta\lt2`$. For each sufficiently large $v$ it suffices to choose

```math
V=\lceil A_0 v^\alpha\rceil,\qquad
\alpha=
\begin{cases}
3/\delta & 0\lt\delta\le3/2,\\[0pt]
1/(\delta-1) & 3/2\lt\delta\lt2.
\end{cases} \qquad (8)
```

Take $`A_0`$ sufficiently large depending only on $`c,\delta`$. In the first case $`V\ge512v^2`$ and $`cV^\delta\ge v^3`$. In the second case $`1\lt\alpha\lt2`$ and $`cV^\delta\ge 2vV`$. Apply (5). The larger bit length is $`O(n^\alpha)`$ and the bound (4) in [the placement proof](placement.md) is $`O(n^{\alpha B+1}+n^2)`$ for the complete interval construction.

These orders of $V$ are necessary in the worst case for the stated projection class. A **single family** witnesses each lower bound over all large lengths. In the first case choose bipartite sides of sizes $`\lceil4cV^{\delta/3}\rceil`$ and $`\lfloor V^{2\delta/3}/2\rfloor`$. In the second take $`\lceil4cV^{\delta-1}\rceil`$ and $`\lfloor V/2\rfloor`$. Both choices fit and have at least $`cV^\delta`$ links eventually. By (6) one needs $`v\le s+1+\sqrt{2t}`$ (also true if $`s\gt v`$), hence $`v=O(V^{1/\alpha})`$. Choosing different larger lengths within a smaller order does not avoid this example.

## Dense eligible graphs and a sparse negative support

There are two additional tight orders for worst-case $V$.

* If $`M(V)\ge cV^2`$ for fixed $`0\lt c\lt1/2`$, the order is $`v\sqrt{\ln v}`$.
* If $`|E(R)|\le C_0 V^2/(\ln V)^2`$ for fixed $`C_0\gt0`$, the order is $`v\sqrt{\ln v/\ln\ln v}`$.

In particular the distributed obstruction in [the placement proof](placement.md#support-tests-at-linear-blowup) has a matching upper scale. Both enlargements keep $`N=O(n\ln n)`$ and cost at most $`O(n^{B+1}(\ln n)^B+n^2)`$ with (4).

**Upper bounds.** In $U$ find two disjoint sets of sites $A_1,A_2$ each of size $`\Omega(V)`$, with each site in $`A_2`$ missing at most a fraction $f$ of $`A_1`$.

1. For the first hypothesis take a bipartition with at least $`cV^2/2`$ crossing links. Keep the left side and keep on the right those sites with at least $`cV/4`$ neighbors on the left. These give the required sets with $`f=1-c/4`$, since at least $`cV^2/4`$ crossing links remain.
2. For the second split as evenly as possible, keeping the left side. At most $`V/8`$ right sites miss more than $`8C_0 V/(\ln V)^2`$ links to the left. Discard them and take $`f=24C_0/(\ln V)^2`$ eventually.

Put $`r=\lceil\sqrt{8\ln V/\ln(1/f)}\rceil`$. Choose $V$ at a sufficiently large constant times the proposed upper scale, rounded up. In the respective cases $`r=O(\sqrt{\ln v})`$ and $`r=O(\sqrt{\ln v/\ln\ln v})`$. We can ensure $`2vr\le|A_1|`$, $`vr\le|A_2|`$ and $`64(37v+6rv)\le V`$.

Take $`2v`$ disjoint uniform groups of $r$ left sites by a random permutation. For any group the expected fraction of the right set it misses entirely is at most $`f^r`$ by sampling without replacement. Thus the chance it misses more than $`f^{r/2}`$ is at most $`f^{r/2}=o(1)`$. By averaging one can retain $v$ good groups. Now take $v$ disjoint uniform groups of $r$ right sites. For each retained left and proposed right group the chance of no adjacency is at most $`f^{r^2/2}\le V^{-4}`$. A union bound gives all adjacencies simultaneously. Color the groups on each side by the same $v$ old vertices and use one link from the first color's left group to the second color's right group for each pair. This passes the incidence test and uses at most $`2rv`$ sites.

**Lower bounds.** Use independent negatives with probability $`\rho`$, respectively a fixed number in $`(0,1-2c)`$ or $`C_0/(4(\ln V)^2)`$. In each case the edge count meets the hypothesis with probability tending to one by the binomial variance bound. In the sparse case the earlier degree bound gives maximum negative degree $`O(V/(\ln V)^2)`$. Repeat the missing-pair argument from [the placement proof](placement.md) with

```math
b=\frac14\sqrt{\frac{\ln V}{\ln(1/\rho)}}.
```

For every $`v\in[V/b,V]`$ at least half the colors have size at most $`2b`$. Thus $`\rho^{4b^2}=V^{-1/4}`$, the mean number of missing pairs is $`\Omega(V^{7/4}/\ln V)`$, and the bound for at most $V$ exceptions still beats $`V(V+1)^V`$. Choose one such support per large $V$. Any successful one-use projection must then have $`V\gt b v`$. Since $`V\ge v`$ and both scale factors are eventually increasing, this yields the two asserted lower orders.

## What if only some lengths work?

Fix the signed source degree $B$ throughout. Permit a collection of eligible signed HC band circuits with different supports, widths and larger lengths. The following conditions are equivalent for the raw rule, allowing the fixed polynomial degree of enlargement to change.

1. For every large $v$ a single selected source at $`V(v)\le v^{C_1}`$ supplies positive restrictions by the projection rule on every old interval up to some width tending to infinity. The wiring and constants may depend on the interval.
2. For every large integer $t$ there is a source at some $`V_t\le t^{C_2}`$ with width $`D_t\to\infty`$ along these choices and at least $`\binom t2`$ eligible links. The constants $`C_1,C_2`$ are independent of length.

The first condition implies the second by testing adjacent central layers at $`v=t`$. Every bit is pivotal somewhere, so even repeated positive data must use at least this many positions. Under the one-use rule the weight also rises by exactly one per bit. More generally along a chain of the promised width through central layers, repetitions can only increase the width needed. Take central intervals of length truncated at $`\lfloor n/4\rfloor`$ if necessary.

For a short proof in reverse take $`t=512v^2`$. At least $t$ sites are nonisolated, since fewer cannot hold $`\binom t2`$ links. The spanning forest argument supplies the private sites, and $`V_t\ge t`$ leaves room. To improve the exponent, instead take

```math
t=\lceil4096v^{3/2}\rceil.
```

A uniform subset of $`\lfloor V_t/512\rfloor`$ vertices retains in expectation at least $`\binom t2/1024^2\gt v^3`$ links eventually, by the probability of keeping both endpoints. Fix such a subset. Apply the first upper bound of (5) on that graph, adding isolated sites on paper if needed to reach $`512v^2`$. None of the isolated sites can occur on a chosen link. Thus in the actual larger graph $`h\le V_t/512`$, and $`V_t\ge t`$ gives $`64(37v+3h)\le V_t`$ eventually. The actual construction only uses the original $`V_t`$ sites. The bound is now $`V_t=O(v^{3C_2/2})`$, with full transfer of the width up to the number of available old weights. This accounts for the order of quantifiers even if no width bound is monotone. Infinitely many good lengths alone need not pass condition 2.

**Consequence.** The resulting restriction on an old central interval gives a single positive circuit there. Conversely such positive circuits already satisfy condition 2, taking $`V_t=t`$ and using all links, with the degree of these circuits. This proves equivalence at the level of existence with *some* fixed polynomial degree on either side. It also works with a fixed positive logarithmic width coefficient up to changes in constants. For a given degree (8) and the selector in [the placement proof](placement.md#charging-every-output-and-selector) quantify the loss. One cannot use the converse to claim a positive circuit at an arbitrarily prescribed smaller degree.

### Bounded cofactor depth

Even in the [cofactor variant](placement.md#the-cofactor-variant) one can use condition 2 for sufficiency with at most $J$ forgotten edges in a set $T$ of size $`j\le J`$ for a fixed $J$, counting all eligible links **before** discarding endpoints. Here the selected source supplies the intermediate wire and the width is measured at the root. Use the short forest proof with $`t=1024(J+1)v^2`$. At least $t$ sites meet eligible links. Discard links internal to the set $H$ of at most $`2j`$ endpoints of $T$. If the graph left on sites outside $H$ has at least $`2n`$ nonisolated sites, use the forest there. Otherwise at least $`t-2j-2n`$ outside sites have an eligible neighbor in $H$. If $H$ is empty this case is impossible. Some one site of $H$ then has at least $`(t-2j-2n)/(2j)`$ such neighbors. This is at least $n$ by the choice of $t$. This gives a star. In both cases at most one site of $H$ is used. Isolate every other site of $H$ among the spares. Every edge of $T$ now meets a previously isolated vertex, so restoring those edges cannot create a $K$-clique since the previously isolated vertices still have degree at most $j$. The same optional capacity margin works. Use only the root width less $j$. This handles an arbitrary concentration of eligible links at a forgotten endpoint.

## Decision boundary

The [earlier whole-cube restriction](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/support.md) limits negative omissions to links on logarithmically many vertices under its sparse matching premise. The present hypothesis is about agreement restricted to a growing central band and can require a different signed circuit. A signed band with access as in condition 2 would give [LIMIT's positive band premise](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#consequences-with-one-size-degree). In the other direction an ordinary small source has no demonstrated implication to condition 2. In particular an omission guarantee on logarithmically many vertices yields only $`O(\log^2 v)`$ links at polynomially related lengths. No new conditional budget from ordinary size alone follows. No obstruction here applies to general positive preprocessing, input-dependent choices or arbitrary circuit redesign.

## Evidence and prior comparison

[The exact bipartite criterion](bipartite.md) refines (6) for that support class. [Bipartite.lean](Bipartite.lean) imports [Incidence.lean](Incidence.lean) and proves `private_sites`, inequality (6) from coverage and the complete family of distinct old pairs. The Lean and Mathlib pins in [the placement proof](placement.md#checks-and-attribution) give only `propext`, `Classical.choice`, `Quot.sound`. [sides.py](sides.py) checks finite constructions, an alternative color count and arithmetic through $`v=10{,}000`$. The extremal upper estimates, sampling, schedules and cofactor conversion are hand arguments. From this directory with `mathlib_project` the built project at that pin, replay with

```sh
python3 -B sides.py
ticket=$PWD
(cd "$mathlib_project" && lake env python3 -B - "$ticket" <<'PY'
import os, subprocess, sys, tempfile
from pathlib import Path
ticket = Path(sys.argv[1])
with tempfile.TemporaryDirectory() as tmp:
    flags = ["lean", "--trust=0", "-DwarningAsError=true"]
    subprocess.run([*flags, "--root=" + str(ticket), "-o", tmp + "/Incidence.olean",
                    ticket / "Incidence.lean"], check=True)
    env = dict(os.environ, LEAN_PATH=tmp + os.pathsep + os.environ["LEAN_PATH"])
    subprocess.run([*flags, ticket / "Bipartite.lean"], env=env, check=True)
PY
)
```

For the first dense upper order, the classical Kostochka–Thomason theorem already suffices. See [Alon, Krivelevich and Sudakov, v2, Theorem 1](https://arxiv.org/pdf/2202.08530v2#page=1) ([journal](https://doi.org/10.1002/jgt.22937)). An induced subset of $`\lfloor V/512\rfloor`$ sites retains constant density by averaging. A clique minor there supplies one group per color by its disjoint branch sets and leaves room for padding. Connectivity is unnecessary in the incidence proof. The direct grouping argument above also tracks the vanishing fraction of negative links. In the sparse eligible regimes a private endpoint may supply both labels, which is why a clique minor or even a pseudocomplete coloring is too restrictive. See the [coloring comparison and local index coverage](placement.md#checks-and-attribution).

The additional academic graph lookups used arXiv 2202.08530 and the journal DOI separately, plus [Thomason's extremal result](https://doi.org/10.1006/jctb.2000.2013). Only the journal identifier for the short proof resolved to local citing and referenced items. Neither a negative search nor the comparison gives priority. Independent review, including the optimality claims for this projection class, remains open.

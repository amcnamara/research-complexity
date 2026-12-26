# Why rank filters followed by parity isolation can fail

**Decision for middle.** The [initial-interval circuit](https://github.com/amcnamara/research-complexity/blob/a9042377fa3345a31092e041a0a60c1460a49680/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/bottom.md) for EVEN cannot be shifted to arbitrary starts at polynomial cost by the following method. Use positive tests of graphic nullity to decide which edges to retain, apply the parity isolation checks on the retained subgraphs and combine their answers positively. This fails for **every diverging width**, even allowing all subgraph rank thresholds and arbitrary sharing. The proof gives an actual false acceptance or false rejection. It does not just show that a bound on the number of free classes was lost.

EVEN asks if all components of a bipartite graph of side $n$ have even order, including isolated vertices in the test. Equivalently there is an edge subset giving odd degree at every vertex. Necessity follows by summing degrees in a component. For sufficiency, pair vertices within each component and sum the paths joining pairs modulo two. The statistic is $`d(G)=|E(G)|-2n+c(G)`$ with isolates counted in $c$. The result is specific to the interface below. It leaves open unrestricted positive DAGs, and does not give a matching lower bound.

## Interface

Take a Boolean DAG with binary AND and OR, constants, no NOTs, arbitrary depth and fan-out. Only its final bit is read. We even give free access to all signals

```math
[d(G\cap R)\ge t]
```

for arbitrary fixed edge sets $R$ and integers $t$. This includes deletion and prefix thresholds. More generally allow any positive function of the list of present simple cycles. Every rank signal above is of this form. Delete the edges outside cycles of $`G\cap R`$ without changing its nullity, and the union of the remaining cycles determines that nullity. Conversely a cycle is present exactly when the graph restricted to its edges has positive nullity. In particular this allows all greedy skip bits in all orders and arbitrary positive computation on them.

A site $j$ receives one filtered graph $`F_j`$, retaining edge $e$ when $`x_e\land b_{j,e}`$ holds, where $`x_e`$ is raw presence and $`b_{j,e}`$ is a positive function of the cycle data. Different sites can have different filters. The site returns the single acceptance bit described below. The final logic can use the cycle data and all site bits positively. In the basic model raw edge variables enter only through the cycle data and the indicated filters. The masks $`b_{j,e}`$ themselves do not read raw edges. We give a tradeoff for extra information below.

**Parity test at one site.** Start with a Boolean variable for each edge position. Zero is permitted everywhere and one is permitted on $`F_j`$. Always impose odd parity at every vertex. A support round keeps a value only if each incident check has a permitted tuple using that value. Use the greatest supported subdomains, rejecting if any domain or check is empty. Iterating intersections to stability works because every supported subdomain survives, and every strict round removes a permission. As in the initial-interval proof, the two possible parities of a segment are propagated by AND and OR on permission wires. No XOR of input wires is used.

A schedule adds at most $k$ checks, each prescribing the parity on a subset of positions. Branch on both right hand sides. A later subset may depend on the preceding guesses, and the length bound is per path. Keep the union of the surviving domains over passing branches, counting a failed branch as empty. Intersect over as many schedules as desired and require success in every schedule. The basic test can stop here. We allow even the following stronger use of the same rule. Feed the intersection of domains back into new tests and the vertex checks any finite number of times. Extra parity checks are local to each branch. If carried forward, they count toward that path's $k$. The proof also works if a site just returns the AND of the individual schedule successes without returning domains.

One shared site counts once regardless of the number of consumers. The proof does not charge for the masks or for enumerating the words. It allows all schedules of the stated length, even if their internal computations could be shared for free.

## Bound

Let $`m\ge w\ge1`$, let $`L\ge4`$ be even and take $`k\ge0`$. Assume

```math
n\ge 1+2m(L-1)-2w.
```

Suppose correctness is required at the two nullities

```math
a=2m-2w,\qquad b=2m.
```

If $q$ is the number of sites, then

```math
q\left(\frac{k}{m}+\frac{1}{L-2}\right)^w\ge1. \qquad (1)
```

In particular take $L$ even of order $`n^{1/3}`$ and $`m=\lfloor n/(2L)\rfloor`$. For any diverging number $`W(n)`$ of consecutive nullities choose $`w=\min(\lfloor(W-1)/2\rfloor,\lfloor\log_2 n\rfloor)`$. These two nullities lie in some legal interval of $W$ levels, for every large $n$ with $`W\le(n-1)^2+1`$. For $`k=O(\log n)`$ the site count is $`n^{\Omega(w)}`$. More generally if $`k\le n^{1-\delta}`$ with any fixed $`0\lt\delta\le1`$, use $L$ of order $`n^{\delta/2}`$ and the same formula for $m$. The parenthesis in (1) is $`O(n^{-\delta/2})`$. The starts used here have polynomially growing nullity, far outside a logarithmic cap.

A positive DAG of size $s$ has at most $`s+n^2+2`$ distinct bit outputs including inputs and constants. Repeated sites returning the same Boolean function can use the earliest output. Thus (1) rules out polynomial size in this interface without expanding a DAG into a formula. The quantitative result still has content if an explicit list of all words of length $k$ is avoided.

## A paired experiment

Use two disjoint copies of a bouquet of $m$ cycles of length $L$. Each cycle is a petal meeting the others only at the common hub. The second copy swaps the shores, so the hubs can be joined by one edge. Select a uniform $w$-subset of the petal indices. At each selected index designate one of the $`L-2`$ cycle edges not incident with the hub, uniformly and independently. Use the same indices and positions in the two copies.

Attach one new leaf to **every nonhub core vertex** except the two endpoints of each designated edge. Use fixed names for the core and any deterministic allocation of leaf labels compatible with the shores. A copy has $`1+2m(L-1)-2w`$ vertices, odd. Mirroring gives this many vertices per shore. Add isolated matched pairs to reach $n$.

* On $H$ remove the designated edges and include the edge joining the two hubs. Each opened petal is still connected through its hub. The main component has even order and every padding pair is even. Each copy has $`m-w`$ cycles left, so $`d(H)=a`$.
* On $T$ restore the designated edges and omit the edge joining the hubs. The two odd components give a no answer at $`d(T)=b`$. Both inputs have the same leaves and padding in this trial. To check the stated ranks, deleting one edge in each remaining cycle leaves a forest without changing the component count.

The simple cycles of $H$ are a subset of those of $T$, as the hub edge is a bridge. Also **the list of cycles of $T$ is the same in every trial**, although its pendant edges vary. This is why positive rank preprocessing alone cannot tell one upper attachment pattern from another. The raw inputs are incomparable.

### What a passing test forces on the lower graph

Every passing site on $H$ must retain the pendant edges, padding edges and every surviving edge of both paths of each opened petal. Indeed absence of a pendant edge isolates a leaf. Its required one forces equal values on the two path edges at each internal nonhub vertex with a leaf. At each end next to the deleted edge the only remaining edge must be one. Both paths are therefore forced all the way to the hub. This holds at any nonempty supported domains, regardless of the guesses and of what happens in the other petals.

All these edges are present on $T$ too and their filter bits can only increase. On the upper filtered graph mark the following word $z$. Put one on these forced edges and zero elsewhere. Each nonhub vertex has odd parity. A leaf contributes one. A core vertex with a leaf sees either two or zero additional ones. The endpoints without a leaf see one. Each hub sees $2w$ ones and violates its check.

### Why many intact petals defeat the parity tests

Suppose the upper filtered graph has more than $k$ fully retained petals at **each** hub. Form domains allowing both values on every edge of these petals and only $z$ elsewhere. They lie within the initial permissions. They have vertex support because each erroneous hub has at least two free positions and every other vertex has either zero or at least two. A parity equation with two free positions supports either choice at each free position.

Consider any adaptive schedule. Choose a word $`z^{\prime}`$ by flipping any collection of the fully retained petals in $z$. This changes no vertex parity. Follow the branch giving the actual parities of $`z^{\prime}`$ on successive masks. At its end start with all the fully retained petals free. Whenever a mask hits the remaining free edges in exactly one position, fix that entire petal to $`z^{\prime}`$. Such a mask now has no free positions and can never be used again. At most $k$ petals are fixed. Thus at least one petal at each hub remains free.

At termination all vertex checks and all mask checks have zero or at least two free positions. Every check with none is satisfied by $`z^{\prime}`$ since the hubs still have free positions. With the fixed positions set to $`z^{\prime}`$ these are nonempty supported subdomains, so this branch passes. The argument also covers earlier propagation along this path since the same subdomains satisfy every prefix.

Varying $`z^{\prime}`$ realizes each of the original two values at every free position, possibly on different branches. The union over branches contains the full starting domains just described. This works for **each schedule**. Hence their intersection contains the same domains, which survive every further repetition. This is a stopping set argument in the sense of [Richardson and Urbanke, Definition 3.138](https://www.karlin.mff.cuni.cz/~holub/soubory/ModernCodingTheory.pdf#page=150), with two unsatisfied vertex checks kept incident to free positions. The words $`z^{\prime}`$ are not global witnesses.

## Counting the first drop

If the full output drops from one at $H$ to zero at $T$, some site must drop. Positive final logic and rank signals cannot make the drop by themselves. At that site at least one copy has at most $k$ fully retained petals. For a fixed filter its upper core mask is fixed across trials. Fix one such copy, breaking ties deterministically, and let $I$ be its set of fully retained indices.

Every selected index outside $I$ must have **exactly** the designated edge missing from the filtered cycle. Two omissions are impossible by the forced paths below. With just one omission, the chance of designating that edge is at most $`p=1/(L-2)`$. There is no restriction to charge on indices in $I$. To bound the average, expose the $w$ sampled indices in random order. Expand the product of the upper bounds $`p+\mathbf1_{i\in I}`$ over the sample. For any $h$ specified draws the probability all are in $I$ is at most $`(|I|/m)^h`$ by sampling without replacement. Independence of designated positions conditional on the indices gives

```math
\Pr[\text{this site drops}]\le
\sum_{h=0}^w\binom wh p^{w-h}(|I|/m)^h
\le (p+k/m)^w.
```

If neither copy has few intact petals the probability is zero. A union bound proves (1). No independence between sites is assumed.

## Extra information, feedback and error

Now also allow arbitrary positive functions of earlier site answers when wiring a filter. More generally the filter logic and final combiner may use extra signals that are ordered from $H$ to $T$ on every trial. For site $j$ let $`M_j`$ bound the number of different masks on the **core cycle edges** at $T$ over the whole experiment, with all prior answers computed. Allow a finite input-independent distribution of such DAGs, using the same bound $k$ on each path and pointwise error at most $`\epsilon\lt 1/2`$ on the tested levels. Then

```math
\mathbb E\!\left[\sum_j M_j\right]
\left(\frac{k}{m}+\frac{1}{L-2}\right)^w
\ge 1-2\epsilon. \qquad (2)
```

For a fixed draw take the **first** site to drop, so its lower filter bits are bounded by its upper bits. This justifies the same forced-edge transfer. Union bound over all possible upper core masks at that site, applying the counting argument to each *fixed* mask under the original unconditioned experiment. Conditioning the experiment on the chosen mask would invalidate the uniformity argument. For any paired trial the same draw is correct on both inputs with probability at least $`1-2\epsilon`$. Average to get (2). In particular $h$ incoming Boolean answers per filter beyond the constant upper cycle data give $`M_j\le 2^h`$ even when those answers share logic. The obstruction survives $`h=O(\log n)`$.

A gate-by-gate simulator that exposes arbitrary bridge-dependent data, sends forest domains into a different decoder, or has a large range of masks after feedback need not obey the basic estimate (1). In particular a bare test of the hub edge drops on every trial. This is a restriction on a way to combine ranks and isolation. The graph pairs alone do not give a lower bound for general monotone circuits.

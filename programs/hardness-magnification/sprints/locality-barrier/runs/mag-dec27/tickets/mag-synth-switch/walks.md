# A common set of edges for many deletions

**Candidate graph lemma.** This is the part of the switching argument where different lists can damage different paths. Excess means edge count minus the number of incident vertices. Use undirected multigraphs, two inverse darts for every edge including loops, and count a loop twice in a degree.

Fix positive constants $`\gamma,\Delta,C`$. Write $`N=2^n=LB`$, $`B=\Theta(n^4\log n)`$ and $`t=\lfloor n^2/32\rfloor`$. Let $G$ have $`m\le N`$ edges, excess at least $`\gamma N`$, and degrees between two and $`\Delta`$. An edge can carry up to $C$ labels, with repetitions. There are $L$ possible labels, each occurring at most $`CB`$ times over all edges. Let each of at most $`2^a`$ specified sets delete at most $`b=o(N)`$ edges.

For some constants $`c,A>0`$ depending only on the fixed bounds, put

```math
J=c\frac{tL}{\log n}\,n^{-A b/N}.
\qquad (1)
```

If $`a\le J`$, for all sufficiently large $n$ there is **one** edge set $F$ using each label at most $t$ times. For every specified deletion set $Z$, **some subset** of $`F\setminus Z`$ has excess at least $`2J`$. The subset can depend on $Z$. Keeping extra edges indiscriminately could erase this excess. Logs are base two unless indicated otherwise.

The idea is to use short walks even in a graph of large girth. If many walks have the same endpoints, take triples. If the endpoints are spread out, sample a small set of vertices and draw walks between them. Each such walk with one fresh edge pays one unit toward the excess, after counting those sampled vertices once. All deletions are fixed before these random choices.

## Walks surviving a deletion

Choose a uniform central dart $`X_0\to X_1`$. Extend by $H$ steps on either side, independently given the dart. On each side use the incoming dart, reversed for the backward extension, and choose uniformly among the continuations other than the inverse. Every dart stays uniform since a dart leaving a vertex of degree $q$ has $`q-1`$ legal predecessors and each transitions to it with probability $`1/(q-1)`$. Reversing the two-sided sequence preserves this rule. We use the stationary process also for windows longer than the sampled walk.

Take

```math
k=\lceil 12\log n\rceil,\qquad H=\lceil 32k/\gamma\rceil .
```

There are constants $`0\lt c_0\le1/16`$ and $`A_0>0`$ for which, writing $`\rho=c_0 n^{-A_0 b/N}=n^{-o(1)}`$, for every $Z$ the following event has probability at least $`4\rho`$ in the **original** walk law.

* All edges used, including the central edge, avoid $Z$.
* Each of the two extensions has conditional probability at most $`n^{-12}`$ as an individual dart sequence given the central dart, in that same original law.

To see this, delete $Z$ and peel vertices of degree at most one until the remaining graph $`G'`$ has minimum degree two. Peeling cannot decrease excess, so $`G'`$ has excess at least $`\gamma N/2`$ and $`m'\ge\gamma N/2`$ edges for large $n$. The total drop in degrees **on surviving vertices** is at most $`2b`$. Indeed $`\sum_v(\deg(v)-2)`$ is twice the excess and the removed vertices had nonnegative original summands.

In the stationary walk on $`G'`$, call a position marked if its vertex has degree at least three there. The probability of a mark at position zero is at least $`\gamma/2`$ by summing the degrees there and dividing by $`2m'`$. The probability of a mark at zero with fewer than $k$ marks among the previous $`H-1`$ positions is at most $`k/H`$. In any window of $H$ consecutive positions at most its first $k$ marks can satisfy this event, so take expectations and use stationarity. The same holds looking ahead. Thus with probability bounded below by a positive constant, both halves encounter at least $k$ marked choice points, among $`X_0,\ldots,X_{1-H}`$ on the left and $`X_1,\ldots,X_H`$ on the right. Each such choice still has at least two options in $G$.

The expected number of choice points at which the degree changed is $`O(Hb/N)`$, since at most $`2b`$ surviving vertices changed degree and the maximum degree is bounded. By Markov's inequality, on a constant fraction of the walks both halves have the required marks and there are at most $`C_0 Hb/N`$ changed choices in total for a sufficiently large constant $`C_0`$. At $`b=0`$ there are none. On each such sequence its probability in $G$ is at least

```math
(m'/m)\Delta^{-C_0 Hb/N}
```

times its probability in $`G'`$, by multiplying the transition probabilities. This proves the event bound, uniformly over the deletions. No independence of repeated visits is used.

## Two types of trials

All sampling below uses $G$ and is independent of which $Z$ will be tested. Set

```math
M=\left\lfloor\frac{\eta tL}{H}\right\rfloor,\qquad
p=\frac{M\rho^3}{1000N}=n^{-2-o(1)} ,
\qquad (2)
```

with $`\eta>0`$ a sufficiently small fixed constant. We shall allow $`a\le c_1 M\rho^4`$ with $`c_1>0`$ sufficiently small. Call an extension **good** for $Z$ when it has the small individual probability above and both it and the central edge avoid $Z$. For each central dart and each side separately, group extensions by final vertex. A group is heavy when its total conditional mass exceeds $`n^{-6}`$, computed before testing goodness. Otherwise call the group light.

### Triples from heavy groups

For each side run $M$ independent trials. Choose a uniform central dart and sample one extension endpoint from its ordinary marginal given the dart. Draw three independent extensions conditional on both dart and endpoint. Keep their edges for $F$, whether or not they will be useful. Each individual extension still has its original marginal.

For a particular deletion, if the probability of a good extension in a heavy group on that side is at least $`\rho`$, a trial gives three good, distinct extensions in a heavy group with probability at least

```math
\rho^3-3n^{-6}\ge \rho^3/2 .
\qquad (3)
```

Indeed the mean of the cube of the conditional good fraction, taken as zero off heavy groups, is at least the cube of its mean. Within a heavy group each good extension has conditional mass at most $`n^{-6}`$, bounding each pair collision with a good extension.

These three walks of length $H$ have identical start and end vertices. Their union has excess at least one by [Zhang v1, Lemma 4.3](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=9), following [Hsieh, McKenzie, Mohanty and Paredes, Appendix A](https://arxiv.org/pdf/2302.01212v2#page=37). In a tree only the simple path is possible. In a connected unicyclic graph a walk using the cycle must follow its two unique tree portions and one of two cycle orientations for the remaining length. A path avoiding the cycle edges, if possible, is shorter than either. This includes a loop or a parallel pair as cycle and permits equal endpoints.

### Walks between sampled vertices

For every remaining $Z$, the joint event that both extensions are good and in light groups has probability at least $`2\rho`$ by the $`4\rho`$ estimate. We want both endpoints in a small common set while keeping the probability of hitting each label under control.

Independently for each side $`s\in\{-,+\}`$, include each vertex with probability $p$ in a set $`R_s`$. For a central dart $u$, write $`w_s(u,v)`$ for the conditional mass of extensions in light groups ending at $v$, with $`w_s^Z(u,v)`$ the good part. Write $`w_s(u,R_s)`$ for the sum over $`v\in R_s`$ and omit the second argument for the unrestricted sum. The columns obey

```math
\sum_u w_s^Z(u,v)\le\sum_u w_s(u,v)\le\deg(v)\le\Delta
\qquad (4)
```

by stationarity, since the sum over central darts is unnormalized. We can fix $`R_-,R_+`$ with all the following properties.

1. Their combined size is at most $`4pN`$ and $`w_s(u,R_s)\le2p`$ for every dart and side.
2. For each remaining $Z$,

```math
\sum_u w_-^Z(u,R_-)w_+^Z(u,R_+)\ge (2m)\rho p^2/2 .
\qquad (5)
```

3. For each label $i$ and side $s$, let $`b_{s,i}(u,v)`$ be the expected number of its occurrences along an extension given the central dart, counted with multiplicity and set to zero unless the extension is in a light group ending at $v$. Then

```math
\sum_u\sum_{v\in R_s} b_{s,i}(u,v)\le 4pCBH .
\qquad (6)
```

**Justification.** For independent Bernoulli selectors of rate $p$ and nonnegative weights bounded by $D$ of sum $U$, the probability of sampling less than $`pU/2`$ or more than $`2pU`$ is at most $`2\exp(-c_2 pU/D)`$ for an absolute $`c_2>0`$. The upper tail works also with an upper bound on $U$. This follows by scaling weights to $`[0,1]`$, bounding the exponential on that interval by its chord and multiplying expectations, using exponents $`\pm\ln 2`$.

The vertex count uses at most $N$ vertices per side. For the first property's mass bound, use $`U\le1`$ and $`D=n^{-6}`$. The exponent is of order $`pn^6\gg n`$, enough for all darts. For (6) the unrestricted sum over $`u,v`$ is at most $`2CBH`$ by stationarity at each step. Each column is at most $`\Delta CH`$ by (4). Hence the upper-tail exponent is $`\Omega(pB)\gg n`$, enough for all labels.

For (5), before sampling the sum of products is at least $`(2m)2\rho`$ by conditional independence. Sample $`R_-`$ first. The product sum with the right endpoint still unrestricted is linear in the left selectors, with coefficients at most $`\Delta`$ by (4). It retains at least $`p/2`$ of its initial value except with probability $`\exp(-\Omega(p m\rho))`$. Impose the left upper bounds too. Now sample $`R_+`$. Each coefficient is at most $`2p\Delta`$ by the left upper bound and (4), and the coefficient sum is at least $`(2m)p\rho`$. Thus we retain another factor of at least $`p/2`$ with the same tail estimate. The two union bounds over deletions work since $`pm\rho\ge\gamma M\rho^4/1000`$ and $`c_1`$ is sufficiently small. This proves simultaneous existence.

With these sets fixed, run $M$ independent trials. Choose a uniform central dart $u$. Independently on each side, draw at most one extension, giving each light extension ending in $`R_s`$ its original conditional mass divided by $`2p`$, assigning all remaining probability to failure. If either side fails take no edges. Otherwise include the whole walk of length $`2H+1`$, including the central edge. By (5), the probability that such a trial returns a walk avoiding $Z$ is at least $`\rho/8`$ for each remaining $Z$.

## Counting the excess and the labels

In each of the two series of triples count successes in (3) only if no edge from the three extensions was used earlier in that series. Given the history, the probability of such interference is at most $`9MH^2/m`$ by the uniform dart marginals. In the third series count successes only if the central edge was unused earlier in that series. Interference there has probability at most $`M(2H+1)/m`$. Both costs are $`o(\rho^3)`$ since $`MH^2/m=O(tH/B)`$. For each $Z$ choose one applicable series. The conditional success probability there is at least $`\rho^3/4`$ for all large $n$. The chance of fewer than $`M\rho^3/8`$ successes is $`\exp(-\Omega(M\rho^3))`$, by the same exponential bound using conditional expectations successively. This suffices simultaneously for all $Z$.

For triples, take just the successful unions. They are edge-disjoint and any vertex coincidences only help. For the third series, start with all vertices of $`R_-\cup R_+`$ and add each successful walk in order. It joins old vertices and contains a new edge. Such an addition increases edges minus vertices by at least one. To check this, identify all old vertices to one root while retaining each new edge with its identity. The new edges and root form a connected multigraph. A nonempty run of new edges between visits to old vertices gives a closed walk there without immediate reversal in its interior. A tree cannot contain this walk, by looking at a visit at maximum distance from the root. Thus the number of new edges is at least the number of new vertices plus one. Removing isolated vertices at the end can only improve the excess. This gives, in either case, excess at least

```math
M\rho^3/8-4pN\ge M\rho^3/10 .
\qquad (7)
```

Let $F$ be the union of **all** trials in all three series. For a given label, each triple contributes in expectation at most $`3CBH/m`$, by stationarity. In the third series, each side contributes at most $`CBH/m`$ by (6) after dividing by $`2m`$ and $`2p`$ and bounding the other side's success probability by one. The center adds at most $`CB/m`$. The total expectation is at most $`9MCBH/m\le t/4`$ for small enough $`\eta`$. Each trial costs at most $`3CH`$ label occurrences. The independent upper-tail estimate for bounded variables gives probability $`\exp(-\Omega(t/H))`$ of exceeding $t$, even counting duplicates. The estimate follows from the same chord bound with each scaled variable's own mean. Since $`t/H\gg n`$, all $L$ labels fit simultaneously with the excess guarantees. We apply this bound to the full independent trials, before any history-dependent thinning.

Finally $`M\rho^4`$ is bounded below by a positive constant times $`(tL/\log n)n^{-4A_0 b/N}`$. Choose $`A=4A_0`$ and $c$ sufficiently small to have $`J\le c_1M\rho^4`$ and $`2J\le M\rho^3/10`$. This proves (1). The graph lemma is a hand argument. The choice of $F$ can depend on the family of deletion sets. No single $F$ is claimed against all later deletions.

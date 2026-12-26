# Light edges need only be shared within one certificate

**Claim.** For fixed arity, a fixed number of nonnegative comparisons per certificate, and any fixed positive density of jointly bounded-occurrence edges in that certificate, directional raw covers of native HALF-CLIQUE require linearly many ranks. The high-occurrence coordinates may differ in every comparison. The proof even uses one predetermined pair of weights per rank. The weight schedule changes from [the parent slices](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/slices.md).

## Model

Use $`n=\binom v2`$ labelled edges and ask for a clique on $`h=\lceil v/2\rceil`$ vertices. Write $`W=\binom h2`$. The rank $`R(x)\in\{0,\ldots,K-1\}`$ is nondecreasing in all edge bits. At the actual rank $i$, an entry $`(i,T,j)`$ enables name $`j\in\{0,\ldots,n\}`$ if all raw edges of $T$ are present. A yes needs some enabled name at most its weight. A no requires every enabled name to be at least its weight. No priority, unique name or behavior on other ranks is imposed. The list is polynomial in $n$ and the terms can have any length.

Fix positive integers $`r,b,D`$ and a real $`0\lt\beta\le1`$. Take one polynomial pool of comparisons on the original bits, chosen together with the rank and entries. Each is

```math
\left[\sum_j w_j g_j(x|_{A_j})\ge t\right],\qquad
w_j\ge0,\qquad |A_j|\le r ,
```

with increasing Boolean features $`g_j`$. Count occurrences with multiplicity, after discarding constants and zero coefficients. An edge is **light** for this comparison if it is in at most $D$ supports $`A_j`$. This is a bound on the occurrences of the remaining edges even in features that also read a high-occurrence edge. High-occurrence edges are called hubs. They may have arbitrarily many occurrences.

On each promised yes at its rank $i$ assume there are at most $`b-1`$ true comparisons which jointly imply $`R\ge i`$ on every input and have at least $`\beta n`$ edges light in **all of them**. These edges can depend on the certificate. Add its witnessing raw conjunction as a comparison with one singleton feature per required edge, unit weights and threshold $`|T|`$. This preserves every light edge and uses the last slot in $b$. Include all possible guards in the pool. No certificate is required on a no. No uniform method of choosing a certificate is required.

**Theorem.** For all sufficiently large $v$ under each fixed polynomial pool and list bound, the hypotheses imply $`K\gt \kappa n`$, for some $`\kappa=\kappa(r,b,D,\beta)\gt0`$. It suffices, when testing $`K\le\kappa n`$, to impose the yes and no promises only at the respective weights

```math
a_i=W_0+Li,\qquad c_i=a_i+L-1,\qquad
W_0=W+\lfloor(n-W)/3\rfloor,\qquad L=bD+2 . \qquad (1)
```

The theorem grants every comparison, certificate choice and rank cut for free in the lower bound. It therefore also holds when all cuts must be supplied by a single polynomial positive circuit. The usual hypothesis of eventual ordinary size $`n^A`$ for a fixed $A$ is unnecessary here. No assertion about arbitrary positive rank circuits follows without the certificate premise.

## A random graph with room for cross edges

Independently put each vertex in $C$ with probability one half. Mark each edge independently and uniformly as **permanent zero, permanent one, or optional**, independently of vertex choices. Inside $C$ override all marks by one. Let $B$ be the edges of $C$, $X$ the initial graph with only the forced ones and $P$ the remaining optional edges. We require $`|C|=h`$ and $`|X|=W_0`$. The probability of these two conditions together is at least $`1/((v+1)(n+1))`$, by the modes of the two binomial distributions. In particular $`\lfloor(n-W)/3\rfloor`$ is a mode, including ties.

We will choose the marks and clique once, before any swaps or choices of certificates. The following properties hold simultaneously with probability tending to one conditional on the two counts.

1. $`|P|\ge n/12`$, and $C$ is the only $h$-clique even in $`X\cup P`$. For the first statement use binomial concentration given $`|C|=h`$ before fixing the second count. For the second, a candidate using $k$ vertices outside $C$ needs at least $`k(h-1)/2`$ edges outside $B$ to avoid permanent zero. Indeed it needs $`k(h-k)+\binom k2`$. Summing $`v^{2k}(2/3)^{k(h-1)/2}`$ for $`1\le k\le h`$ gives exponentially small failure. Conditioning on the second count costs at most a factor of $`n+1`$.
2. For every subfamily of at most $b$ comparisons with $`\beta n`$ or more jointly light edges, at least $`\beta n/8`$ of these edges lie in $B$. For a fixed joint set the unconditioned mean is at least $`\beta n/4`$. Changing one vertex choice affects the count by at most $v$. The bounded differences inequality gives failure at most $`\exp(-2(\beta n/8)^2/v^3)`$. There are only polynomially many subfamilies. This estimate survives conditioning.
3. Each comparison has many possible gains at a high weight priority in the sense proved next.

A disjoint outside block would make it easy for a star of hub edges to identify the hidden clique. Here the random cross edges serve a different purpose. They allow an edge from a few heavily used vertices to an outside vertex to have any of the three marks.

## Keeping the order valid after hub changes

Fix one comparison. Ignore occurrences with no light edge for the purpose of the following count. There are at most $`Dn`$ remaining occurrences, called mixed here, including those using only light edges. Count a vertex once per mixed occurrence in which it is an endpoint. The sum is at most $`2rDn`$. Order vertices by nonincreasing count. Put

```math
p=\lfloor\beta n/(64rb)\rfloor,\quad
s_0=\lceil(\log_2 n)^2\rceil,\quad s_{j+1}=s_j^3,\quad
m=\lceil128r^2 bD/\beta\rceil .
```

For fixed parameters $`s_m=o(v)`$. Among the $m$ disjoint bands of positions $`s_j+1,\ldots,s_j^3`$ there is one of total count at most $`\beta n/(64rb)`$. Write $`s=s_j`$, let $S$ consist of the first $s$ vertices, and drop from consideration all mixed occurrences touching this band. At most $`\beta n/(64b)`$ different raw edges occur in the dropped supports. Each vertex outside the band and $S$ now occurs at most $`2rDn/s^3`$ times.

For **every** assignment $`\sigma`$ of the raw edges internal to $S$, substitute it into the surviving mixed features. Order by decreasing original weight those occurrences whose resulting function depends on at least one remaining light edge. Break ties in a fixed fashion. These orders and all choices in their definition are fixed before sampling the graph. If the order has fewer than $p$ positions we will avoid all their edges as deletions.

Otherwise take its first $p$ positions. In each such residual feature choose one light edge on which it depends as a pivot. Fix the other remaining bits to a witnessing assignment where toggling this pivot changes the feature from zero to one. Such a choice follows from dependence and monotonicity. Call the position successful when

* every endpoint of the remaining support outside $S$ is outside $C$,
* the pivot is marked optional and the other remaining edges are permanently set to their witnessing values.

There is no condition on the actual edges internal to $S$ in this event. All remaining edges have at least one endpoint outside $S$, so success protects them from the clique override. The unconditioned probability is at least $`q=2^{-2r}3^{-r}`$. Success events with disjoint sets of outside endpoints are independent, even when their supports share vertices in $S$.

Greedily take batches from the first $p$ positions, each batch disjoint on outside endpoints, of size

```math
d=\lfloor p s^3/(16r^2Dn)\rfloor ,
```

until at least half of the positions have been batched. Indeed each choice meets at most $`4r^2Dn/s^3`$ positions, so while more than half remain there is room for another batch. Only the selected positions are removed between batches. Within each batch the probability of fewer than $`qd/2`$ successes is at most $`(2^{q/2}(1-q/2))^d`$, by applying Markov to two to the power minus the number of successes. The base is strictly below one.

For this comparison there are at most $`2^{s^2}`$ assignments. Since $`d=\Omega_{r,b,D,\beta}(s^3)`$ and $`s\ge(\log_2 n)^2`$, a union bound over assignments, batches and comparisons costs less than any inverse polynomial in failure probability for large $n$. It survives both count conditions. Thus in every long enough order at least $`qp/4`$ positions in its first $p$ are successful. This proves property 3. No union over all assignments to all hubs was taken. The two counts and all three properties can now be fixed.

## Forcing the next rank

For example take

```math
\kappa=\min\left\{\frac{1}{24L},\frac{q\beta}{2048rbDL}\right\}.
```

Assume $`K\le\kappa n`$ and construct $`x_i=X\cup U_i`$, $`U_i\subseteq P`$, with $`|U_i|=Li`$ and $`R(x_i)\ge i`$. Start with $`U_0=\varnothing`$. There is room for all $K$ additions of size $L$ by property 1. At step $i$ if $`R(x_i)\gt i`$, add any $L$ fresh optional edges. Monotonicity gives the next inequality. This handles jumps over ranks.

At an exact hit choose the true comparisons and witnessing guard for this yes. Use the assignment $`\sigma`$ given by $`x_i`$ for each selected comparison separately. Begin with at least $`\beta n/8`$ jointly light core edges by property 2. In each of the at most $b$ selections exclude

* the edges incident to its set $S$, at most $`s_m v=o(n)`$,
* all edges in the dropped supports, at most $`\beta n/(64b)`$,
* all edges in the first $p$ supports of its current order, or the entire shorter order, at most $`rp\le\beta n/(64b)`$.

Some core edge $e$ remains. Consider $`x_i\setminus\{e\}`$. In each comparison at most $D$ occurrences can be lost. Every loss is in the current order, since it depends on $e$ with the internal bits fixed. In particular it is after position $p$. The orders of length at most $p$ have no losses.

Whenever losses occur, at least $`qp/4-D|U_i|`$ successful positions among the first $p$ still have an unused pivot. Indeed every pivot is light for that comparison. This count exceeds $D$ for large $n$ since $`p\ge\beta n/(128rb)`$ and $`D|U_i|\le q\beta n/(2048rb)`$. Assign each loss a distinct such position. Each assigned weight is at least the lost one. Add its pivot. At $`x_i`$ the assigned occurrence was zero. Its fixed witness edges outside $S$ are unchanged, the internal bits could only increase since $e$ avoids $S$, and the pivot is now one. Thus it contributes a new gain. Different gaining positions can share a pivot. No gain is counted twice within a comparison, and every other change beyond the deletion can only help.

Take the union of these pivots and fill with arbitrary fresh optionals to exactly $L$ edges, obtaining $Y$. At most $`bD`$ pivots were requested. At

```math
y=(x_i\setminus\{e\})\cup Y
```

every chosen comparison and guard still holds. By property 1 this is a no, and its weight is $`c_i\gt a_i`$. Its rank is at least $i$ by the threshold certificate. Equality would enable the witnessing name at most $`a_i`$, contrary to direction. Thus $`R(y)\ge i+1`$, so $`x_{i+1}=x_i\cup Y`$ has rank at least $`i+1`$. The last step contradicts $`R\lt K`$.

The iteration is an existence argument for an adverse graph, with no randomized choice exposed to the circuit. Only monotonicity and the comparison certificate on the promised yes inputs enter the iteration. The proof permits all certificate choices and all internal hub values to change at each step.

## Checks

[Pivot.lean](Pivot.lean) proves that an actual loss implies sensitivity in the current restriction, and that a pivotal gain survives arbitrary simultaneous increases. Its protection premise for a gaining support holds because every remaining edge has an endpoint outside $C$, and the deletion avoids $S$. The [parent gain lemma](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/Gains.lean) gives the summation step, and the [parent induction](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/Slices.lean) handles the skipped ranks. Counts, concentration, graph construction and applicability of the lemmas are hand arguments.

[plant.py](plant.py) tests all 168 increasing Boolean functions of four inputs, with 216,064 increases of pivotal assignments and 73,208 changes to internal contexts among them. The seeded 180-vertex test uses comparison-specific stars with conjunctions and disjunctions. It checks 36 comparison instances over twelve steps and counts 15 strict losses before compensation. A coloring with 26 outside classes, at least 16 missing core neighbors per outsider and at least 32 collectively missing per pair certify uniqueness even with all optionals present. The sample checks the swap mechanism directly at finite size. It does not estimate the eventual length in the theorem.

# What an answer forces across a cut with feedback

**Candidate hand proof for the compare obligation.** A narrow forward cut forces variation in the actual return signals, even after arbitrary redesign and sharing. This concerns the physical circuit on a single restriction. No gate has to announce a witness. The test gives a NOT lower bound for circuits that compress many individual rows before seeing their neighbors. The unrestricted minimum remains open.

Use the [fixed ordered split family](../../../../SPRINT.md) and the first core vertex as the only charged vertex. All repository sources cited here are pinned at `c060812c806717c8acbca153a2de1d39121b3dfc` unless otherwise specified. There are $v$ vertices and $P=16v$ ports, one per local address tuple. A separator accepts every superset of a coherent edge assignment and rejects every subset of a word given by common two-entry binary edge tables whose addressed bits sum at each vertex to its charge modulo two. Gap answers are free. Require zero error. Count $s$ physical gates including all $k$ unary NOTs, all producers and all binary ANDs and ORs once. Inputs, constants, wires, fan-out and depth are free. The circuit is deterministic and nonuniform. The proof below uses only connectivity, simplicity, degree four and odd total charge.

## The bound and its quantifiers

Fix **any** such separator and a positive integer $r$. There exists one partial assignment of edge addresses, pinning the stars of at most $`r(2^k-1)`$ vertices. Call a vertex clean if no edge at it was pinned. There are at least $`v-5r(2^k-1)`$ clean vertices. Use the same partial assignment in every test below.

1. Choose **any** independent set of $m$ clean vertices with $1\le m\le r$. At these centers the sender holds the $m$ rows. At every other vertex allow all tuples respecting the pins and an additional choice $`p\in(\mathbb F_2^4)^m`$ of addresses on the centers' incident edges. These other rows are the receiver's query. A shared neighbor simply enforces several bits. On a **match** each center has just its singleton $`p_i`$. Every match is positive.
2. Put the centers' ports on the left, the varying query ports and output terminal on the right. Partition all physical gates and fixed terminals arbitrarily. Count $f$ distinct left signals used on the right and $b$ distinct right signals used on the left, including direct wires and a crossing answer if present. Count one source once despite multiple uses. The gate partition is fixed across all tests for this set. It may be different for every set.
3. On uniform matched $p$ let $U$ be the tuple of **actual** right-to-left values and $`h=-\log_2\max_u\Pr[U=u]`$. Then

```math
f+50h\ge16m,\qquad h\le\log_2|\mathrm{range}(U)|\le b. \qquad (1)
```

In particular, saving a fixed fraction of the raw forward width requires exponentially many distinct replies on these positives, even if return signals can depend causally on earlier forward values. Constants and fixed data can be placed locally or deleted. With this convention $f+b\le s+P$. Wires themselves have zero gate cost. Bounds for different cuts cannot simply be added.

With no return wires, equality $f=16m$ forces the signals, up to permutation, to be the actual membership bits on **every product of nonempty affine rows** at the centers. This is achieved by the raw ports. The rigidity concerns the extracted context. With arbitrary feedback but $h=0$, the corresponding point labels still hold on matches at equality.

### A NOT consequence for individual rows

Take $r=1$. For each vertex consider any one-way encoding of its row in the physical DAG before mixing with other variable rows. All paths to the output must pass through the sent values, including bypass wires. The left subcircuit uses only that row and constants. Choose the partition separately for each vertex. Let $d$ count vertices admitting such an encoding with fewer than 16 signals, or with exactly 16 whose values on nonempty affine rows differ from every fixed permutation of the ports. Then

```math
d\le 5(2^k-1),\qquad k\ge\lceil\log_2(1+d/5)\rceil . \qquad (2)
```

In particular $d=\Omega(v)$ would give $k\ge\log_2 P-O(1)$ at **any** size. Both (1) and (2) hold at $s\le P^8$ without overhead. At $`k\le\lceil\log_2 P\rceil-16`$ we have $2^k\lt v/2048$. One may even use $r=256$ and retain over $3v/8$ clean vertices. A growing saving permits growing $r$ with $r2^k=o(v)$. No hypothesis forces the circuit to compress its row interfaces. In particular sending every port to mixed gates costs no extra gate.

## Choosing one context

Use the [ordered transcript argument](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md). Read the actual NOT inputs in topological order as an integer $T$ with the first bit most significant. At a first difference all earlier NOT outputs agree, so $T$ is nondecreasing in the ports.

Start with all tuples enabled. Pinning an edge restricts **both** endpoints to its assigned address. Every resulting saturated word is positive. While some choice of at most $r$ centers and consistent pins of their remaining incident edges strictly decreases $T$, make such a choice and keep the pins. A step loses at least one integer level and can spoil cleanliness only at the centers and their neighbors. This proves the cost above. At termination let $a$ be the transcript. Every match has transcript $a$ by the stopping rule, and every test word lies below the terminal saturated word. In particular $T\le a$ even on negatives.

Cut all NOT outputs to the complements of $a$. In this monotone DAG require the output and every cut producer whose guessed input is one. On words below the terminal word the conjunction equals $[T=a]\land C$ for original answer $C$. Indeed a first discrepancy can only be a guessed one read as zero, and its producer is still correct. This comparison costs at most $s-k+k=s$ gates including the final conjunction. We use the individual tests in the proof, adding **no** communication wires to the partition. The two sides can check their own producers. On a match all frozen gate values are actual values.

For any coordinate $i$ and affine hyperplane $H$ there, use center rows $Y$ full except for $H$ at $i$. Query $p$ with $p_i\notin H$ forces rejection. One direct common table witness takes slopes equal to the normal on that star and zero elsewhere. The affine sums of slope terms are constant on every enabled row, at the center by the hyperplane equation and at its neighbors by the pins. Their total parity is one since the query misses $H$. Adding the prescribed charges gives an even vertex demand. Realize that demand by edge offsets along a spanning tree from the leaves inward, and use each slope and offset in the shared table. This is the [affine test](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-escape/projection.md) on the original negative closure.

## Fix a frequent return value

Take a largest class of matches with the same $U=u$. Its point set has density $2^{-h}$ in the $m$-fold product. Repeatedly, if some assignment on $t\ge1$ remaining coordinates has conditional probability greater than $`(5/64)^t`$, restrict to it and discard these coordinates. Keep the uniform law on the surviving class. The ratio of its density to the previous density exceeds $`(5/4)^t`$. If $n$ coordinates survive and the final density is $2^{-D}$ then

```math
D+(m-n)\log_2(5/4)\le h. \qquad (3)
```

The remaining set $S$ has every $t$-coordinate atom of probability at most $`(5/64)^t`$. Reinsert fixed coordinates in all circuit evaluations. At each surviving coordinate every affine hyperplane contains some projected point of $S$, since the opposite eight symbols have mass at most $40/64$. If $n=0$, (3) alone gives (1) since $`5^{25}\gt2^{58}`$ implies $`50\log_2(5/4)\gt16`$.

## Why the same forward signals suffice for the count

In the frozen circuit let $M(X,w)$ be the forward vector computed locally on center rows $X$ with the return wires supplied as $w$. Write $R(p,z)$ for the return vector given the exterior query and supplied forward values $z$. Both are monotone in their supplied wires and $M$ is monotone in $X$. Denote the singleton rows of $p$ by $A_p$.

For each $p\in S$ and each surviving column $Y$ as above,

```math
M(A_p,u)\le M(Y,u)\quad\Longleftrightarrow\quad p_i\in H. \qquad (4)
```

Containment gives the easy direction. Suppose the inequality held on a miss. At $Y$ with query $p$, write $w$ for the actual return vector **in the frozen circuit**. It dominates $u$. In fact $`u=R(p,M(A_p,u))\le R(p,M(Y,u))`$. In topological order each bit of $R(p,M(Y,\cdot))$ depends only on earlier return bits. Induction therefore gives $u\le w$. All receiver tests including the output pass by comparison with the match at $p$.

Choose $q\in S$ with $q_i\in H$. Every sender test passes by comparison with the match at $q$, because $A_q\le Y$ and its return vector is also $u\le w$. This contradicts rejection by the conjunction. This second match is essential when the first wrong NOT input could occur on the sender side. The supplied values at $Y,u$ are used to prove (4) only. The class membership and all forward values at matches refer to the original DAG.

## A weighted count on the surviving class

A forward bit covers a rectangle of nonincidences in (4) where its point value is one and its column value zero. All nonincidences must be covered. For point $p$ and missed hyperplane in coordinate $i$ give the pair weight

```math
\frac{1}{15 |S|\max\{\mu_i(p_i),5/96\}},
\qquad \mu_i(x)=\Pr_{p\in S}[p_i=x].
```

Each rectangle has weight at most one. For a nonempty point side $B$, let $h_i$ be the codimension of its projected affine hull at $i$. Only the $t$ coordinates with $h_i\gt0$ can contribute, with at most $2^{h_i}-1$ opposite columns each. The normal annihilates every difference and there is one missing offset. For $t=0$ there is nothing to count. For $t=1$ sum first within each symbol. The weight is at most $`2^{4-h_i}(2^{h_i}-1)/15\le1`$.

For $t\ge2$, the projection atom bound and the sizes of those affine hulls give $`\Pr[B]\le(5/4)^t 2^{-\sum h_i}`$. The rectangle weight is at most

```math
\frac{96}{75}(5/4)^t\frac{\sum_i(2^{h_i}-1)}{2^{\sum_i h_i}}
\le \frac{96}{75}t(5/8)^t\le1.
```

The ratio in the middle calculation is maximized when every active codimension is one. Holding the others fixed gives a positive constant times $`1+(L-1)/2^{h_i}`$ with $L\ge1$ the sum of the other active terms. The last bound is tight at two and decreases thereafter.

Each symbol misses 15 hyperplanes. Summing the weights therefore gives $`\sum_{i,x}\min\{1,96\mu_i(x)/5\}`$. To bound the loss from $16n$, set $z=16\mu_i(x)$. For $0\le z\le 1$,

```math
\max(0,1-6z/5)\le(9/5)(1-z)^2\le(18/5)(z\ln z-z+1).
```

The first comparison uses the square $`(3z-2)^2/5`$. For the second, the entropy expression has second derivative $1/z\ge1$ up to one, with the endpoint interpreted by continuity. Above one the loss is zero. Summing the entropy expressions gives $`16\ln(2)\sum_i(4-H_2(\mu_i))`$ with entropy in bits. Subadditivity bounds the sum of marginal deficits by $`4n-\log_2 |S|=D`$. Hence the weight is at least $`16n-40D`$ since $`(18/5)16\ln 2\lt40`$. Each physical forward source contributed at most one. Combining $f\ge16n-40D$ with (3) proves (1).

## Equality

At $h=0$ use the full product. The multiple-coordinate bound improves to $`(16/15)t/2^t\lt1`$. Equality at $f=16m$ forces each bit to cover one whole point slice $p_i=x$ and all 15 opposite hyperplanes there. Each slice must occur once. Thus on matches the actual signals give the individual port labels. With no return wires, each nonempty product of flats contains a point, so matching the query to that point gives transcript $a$ by being between that match and the terminal word. The actual left values are independent of the query and equal the frozen ones. Every contained symbol forces its bit on by a contained point. Each missing symbol is excluded by some affine hyperplane containing that coordinate's flat. The corresponding full-except-one column forces the bit off by monotonicity and rectangle equality. This proves the rigidity used in (2).

The [Lean file](Feedback.lean) proves the stopping potential and the causal comparison in (4) under the stated monotonicity, ordering and local test hypotheses. The [finite checks](feedback.py) cover the point rectangles, arithmetic, projection pruning, weights and common tables. The graph instantiation, entropy estimates, extraction of the local maps and the physical accounting are hand arguments. This extends the [earlier monotone cut and feedback count](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-same-host/interface.md) using one simultaneous restriction, an actual common return class and marginal weights. Density restoration follows the method of [Göös, Pitassi and Watson, Section 3.3, Lemma 5](https://arxiv.org/pdf/1703.07666v1#page=6). No novelty or independent verification claim is made.

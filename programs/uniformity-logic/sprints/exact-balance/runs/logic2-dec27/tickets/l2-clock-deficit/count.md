# A quantitative ceiling for deadline predicates

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Local lemmas](First.lean) · [Finite checks](first.py)

Let $P(n)$ count the different Boolean functions of **a word and an inclusive transition deadline** represented by valid [literal tables](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) of at most $n$ bits. The value is existence of an accepting path, including possible initial acceptance. I obtain

```math
 \log_2 P(n)\le \lambda n-\Omega\left((n\log n)^{2/3}\right),
 \qquad
 B(x)=\frac{x^3(1+x)}{(1-x)^2}=1,\quad
 0\lt x\lt1,\quad \lambda=-\log_2 x .
 \qquad (1)
```

The leading rate is the one in the [earlier count](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/upper.md#counting-deadline-predicates). Restricting the words or deadlines can only lower this bound. The argument uses accepting paths over **all** words. It gives a counting representation, without requiring an algorithm for finding those paths. The proof is by hand, pending independent review.

Here is the tradeoff. With many rows, typical successors impose costly writes on stationary heads, so most of the row ordering cost survives. With many tapes, after each row the first moves have to work simultaneously on a large bank. Either there are many unusual rows to arrange this, or the first moves force many coincidences. If the heads never make these moves, one can forget part of the row instead.

## Projected weights and very long fields

Use $q,d,r$ for the state, tape and alphabet counts. Remove all rows outside accepting paths and merge duplicates, also replacing final writes by zero before merging. Final moves and legality are retained. Each of the $m$ distinct remaining instructions still lies on an accepting path. A row from $i$ to $j$ with read, write and move indices $u,v,a$ on each tape costs

```math
 i+j+3+\sum_{t=1}^d(3+u_t+v_t+a_t),
 \qquad a_t\in\{0,1,2\}
```

including one bit for the row count. The header outside these bits costs $q+d+r+4$. A move has displacement $a-1$. Redact $j$ and every write on a stay by substituting zero. A pointer to **one** actual successor recovers all of them from its source and reads. Use a separate terminal value for the final target and zero writes. Restoring one row uses only fields left visible in every other row. The [earlier recovery lemma](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/Guard.lean) applies even to a self pointer.

At variable $z$ in the open unit interval weight a record of reduced charge $w$ by $`z^w`$. Allowing unbounded nonnegative unary indices, the sums per projected triple and per projected row are

```math
 B(z)=z^3\left(\frac{1+z^2}{(1-z)^2}+\frac{z}{1-z}\right),
 \qquad A(z) B(z)^d,\qquad A(z)=\frac{z^3}{1-z}.
```

Use $A=A(x)$. We have $`0.527\lt x\lt0.528`$ and $`\mathrm e A\lt1`$ by substitution and $`\mathrm e\lt11/4`$. For an ordered record allow all $`(m+1)^m`$ lists of pointers. Each retained set has $m!$ distinct records since one can recover every row in order. Thus at $x$ the total weight at fixed header and $m$ is at most

```math
 x^{q+d+r+4}\frac{(m+1)^m}{m!}A^m
 \le \mathrm e\,x^{q+d+r+4}(\mathrm e A)^m .
 \qquad (2)
```

Each actual retained set contributes weight at least $`x^n`$. The analogous observation at $z\gt x$ handles any distribution of unary costs.

Write $`D=(n\log_2 n)^{2/3}`$ for large $n$. By (2) either $`m\ge D`$ or $`d\ge D`$ already pays the desired loss. When $m,d\lt D$ and $`md\le c_0 n`$, use a fixed $`x\lt z\lt1`$. The log count is at most

```math
 n\log_2(1/z)+md\log_2 B(z)+O(m+1)
 \le \lambda n-\Omega(n)
```

for sufficiently small fixed $`c_0\gt0`$. This includes one enormous row, a large state name and a cost concentrated on a single tape. There are only polynomially many header and count choices since each is at most $n$. The remaining range has

```math
 m,d\lt D,\qquad md\gt c_0 n,\qquad
 \min(m,d)\gt c_0 n/D\gg\log n .
 \qquad (3)
```

Normalizing the projected weights at $x$ makes rows independent. All reads are independent with mass $`(1-x)x^u`$. They are independent of the moves and remaining writes. Those pairs are independent across tapes and rows. Each move has constant positive probability, denoted $`p_-,p_0,p_+`$ for left, stay and right. Conditional on motion, the write has mass $`(1-x)x^v`$. The normalizations include all terminators. All exponential tail estimates below can use the elementary fact that the chance of fewer than $`\delta d`$ successes in independent trials of success probability at least $`p\gt\delta`$ is $`2^{-\Omega(d)}`$. Indeed weight each success by $`y\lt1`$ close to one. The bound is $`((1-p+py)y^{-\delta})^d`$, with base less than one by the derivative at one.

## Many rows

In (3) there is a loss of $`\Omega(m\log m)`$ bits. Call a read vector light if fewer than $d/4$ entries are nonzero. Each is light with probability $`2^{-\Omega(d)}`$ since $x\gt1/2$. With more than $`m^{9/10}`$ light rows we get a factor $`2^{-\Omega(dm^{9/10})}`$ in (2) by a union bound over subsets of that size. Here $`dm^{9/10}\gt c_0 n/m^{1/10}\gg m\log m`$.

Otherwise fix all reads. For each pointer, charge back the actual writes on stays implied by the indicated successor. This extra charge still keeps the total at most $n$ on real records. For a pointer to a row that is not light, the mean extra weight factor is at most

```math
 (1-p_0(1-x))^{d/4}\le 1/m .
```

The expectation factors over **pointing** rows, including self pointers and arbitrarily many incoming pointers at one successor. This holds because the reads are already fixed and the pointing rows supply independent moves. Thus the pointer sum in (2) can use $`(m^{9/10}+2)^m`$ in place of $`(m+1)^m`$. Division by $m!$ proves the claimed loss. In particular this suffices whenever $`m\ge c_1 D/\log_2 n`$, for **any** fixed $`c_1\gt0`$.

## First movements after a row

We next prove a second estimate in (3). In this part we can afford to keep the order of rows. Up to a factor $`2^{O(m\log(m+1))}`$ for ordering, pointers and auxiliary choices, we will gain a factor

```math
 2^{-\Omega(d\min(d,m))}.
 \qquad (4)
```

Fix $`\delta=1/16`$ and put $`k=\lfloor \varepsilon\min(d,m)\rfloor`$ for a sufficiently small positive constant $`\varepsilon`$. Call a row sparse when it moves on fewer than $`\delta d`$ tapes. Call a row close when some **other row index** has a read vector at Hamming distance at most $`\delta d`$, including distance zero. Count a row as repeated here only when two consecutive uses of it occur along some accepting path.

We may assume fewer than $k$ rows in each of these three categories. Each contrary case gives (4).

* A sparse row is exponentially rare in $d$ since $`p_-+p_+\gt\delta`$.
* If at least $k$ indices are close, the graph of close pairs has a forest of at least $`k/2`$ edges. Take a spanning tree of each nonsingleton component. Keep $`\lceil k/2\rceil`$ forest edges and reveal from roots to children. Against any fixed parent, independent child letters disagree with probability at least $x$. The cost of specifying the edges is at most $`m^{2\lceil k/2\rceil}`$ before the exponential gain.
* On two consecutive uses the read of the row equals its own write on every stay. Charge back those actual stay writes just on the chosen repeated rows. Per tape the expected multiplier is at most $`1-p_0 x(1-x)\lt1`$ by just the event of a stay with nonzero read. There is no need to assume the chosen pointer is a self pointer.

In the first and third cases choose $k$ indices. The factors for choosing rows or edges are absorbed since $`d\gg\log n`$. In each case the exponent gained is $`\Omega(kd)`$.

For a fixed row $R$ form a set $U$ of covered tapes, initially empty. While $`|U|\lt\delta d`$, consider all occurrences of $R$ on finite accepting paths. Look for a subsequent row $C$ **with a successor** $E$ which moves a tape outside $U$. Use the first such row along any witnessing suffix. Append $C$ to a list and add its whole move support to $U$. If none exists, stop. Different list entries may use different paths. Each entry adds a nonempty block of new tapes and cannot occur in the list twice. Before that entry every intervening row stayed on all the new tapes, since each intervening row also had a successor.

There are two possibilities. Either the final $U$ is small, or the list reaches size $`|U|\ge\delta d`$ with only sparse rows before its last entry. On each newly covered tape where $R$ moved and $C$ moves in the opposite direction, **the read of $E$ equals the write of $R$**. In fact the intervening stays were on the neighboring cell. This test requires the successor even when the return movement was legal. A last movement straight into acceptance supplies no read there.

### Small final union

If this occurs for at least $m/4$ rows, choose $`\lceil m/4\rceil`$ of them. The list for each uses only sparse rows. Record the set of sparse indices once, and for each chosen row the subset of sparse rows used. Their move supports determine $U$. This costs at most $k$ bits per chosen row besides the two index sets.

For each chosen $R$ replace its writes **on moves outside its own final $U$** by zero. Decode with the following restriction on accepting paths. After every such $R$, allow no motion outside its $U$ at any later step that has a successor. Every old accepting path obeys the restriction. On any obeying path, the forgotten writes cannot affect any later read. Each one was left behind on a move, and a return followed by a read would violate the restriction. This works simultaneously at all occurrences. Row labels are retained even if redaction makes some identical. Thus legality, terminal time and the answers in both directions are preserved. Merely changing writes to zero without the restriction could admit extra paths.

We may choose the marked rows **outside** the sparse set by reducing their number to $`\lfloor m/8\rfloor`$ since $`k\le\varepsilon m`$. Use that many in the preceding encoding. Reveal all sparse rows, hence all chosen masks, before summing over the marked rows. The projected triple sum at each erased position, including the possibility of a stay, is now

```math
 B_0=\frac{x^3(1+x+x^2)}{1-x}\lt B(x)=1.
```

This charges the blank terminator only once, with no flag for whether the old write was zero. The record need only determine the predicate. We gain $`B_0^{(1-\delta)d}`$ per marked row, overcoming $`2^k`$ subset choices for small enough $`\varepsilon`$. This gives even $`2^{-\Omega(md)}`$ apart from the allowed factor. No factorial division is used for these records.


### A large union of first movements

Otherwise more than $3m/4$ rows reach the threshold. Exclude sparse, close and repeated rows. Also exclude indices pointed to by sparse rows, at most $k$ more. At least $m/2$ rows remain for small $`\varepsilon`$.

For any remaining $R$, the last entry $L$ of its list differs from $R$. Indeed a consecutive use was excluded. If $L=R$ with intervening steps, the row $P$ immediately before $L$ on that suffix moved only inside the previous union and is sparse. The read of $R$ agrees with the read of the appointed successor of $P$ off the move support of $P$, by its fixed writes on stays. So $R$ would be close, or would be that very successor. Both were excluded.

Draw one edge from each remaining $R$ to its chosen $L$. There is an independent set $I$ of at least $m/6$ remaining rows with all their last entries outside $I$. Indeed the induced undirected graph on any subset has at most as many edges as vertices. Repeated deletion of a vertex of degree at most two and coloring in reverse gives three colors. Fix $I$, all reads, pointers, the sparse indices and all projections outside $I$. For this upper bound we sum over choices of these sets and pointers, and integrate the revealed fields under their product weights. We impose **no** conditioning on feasibility or on the moves of the rows in $I$. For fixed choices we only need necessary tests of the independent rows in $I$.

Consider one such $R$. Allow $m$ choices of last entry outside $I$ and $m$ choices of its actual successor. Fix these. For earlier entries we need two counting facts.

**First, the assignments of tapes to earlier entries take only $`\binom{d+k}{k}`$ possibilities at most.** Give each sparse index the number of tapes it newly covered, zero for an unused index. The sum is at most $d$. For fixed counts, the positive indices and the union of their supports are known. Each tape in the union is assigned to its first covering index in the order used. Two orders with the same counts give the same assignment. Score both assignments by the ranks of the indices in the first order. The first assignment minimizes the rank separately on every tape. The counts fix the sum of ranks, forcing the same minimum everywhere. An unused tape can have a common last label. This is an instance of an acyclic hypergraph heading and its indegrees, taking a tape to the set of its covering indices. Compare [Rehberg, Proposition 18 and proof, pp. 21–22](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v29i4p36/pdf/#page=21). The argument here allows repeated supports.

**Second, for one such assignment the joint choices of relevant successor reads number at most $`2^k`$.** Choose any realizing order. For early entry $`C_i`$ let $`T_i`$ be its nonempty block of newly covered tapes. Allow any successor whose read agrees with the fixed writes of $`C_i`$ on all its stays. These writes are known from the appointed pointer and reads. Let $`r_i`$ count the distinct restrictions of those possible reads to $`T_i`$. If any count is zero discard the assignment. This choice set depends only on the mask, stay writes, reads and assigned block, so using one realizing order for the bound suffices.

When $`r_i\ge2`$, all candidates are close, since they agree off the sparse move support. They agree in particular on **all later blocks**. Partition the close indices by their reads on the early blocks, refining in reverse order. At step $i$, one old class splits into at least $`r_i`$ classes when $`r_i\ge2`$. Indeed those candidates agreed on the later blocks and now differ on $`T_i`$. Hence

```math
 \sum_i(r_i-1)\le k,\qquad
 \prod_i r_i\le 2^k .
 \qquad (5)
```

With no close rows all counts are at most one. Equivalently charge new classes to their least indices except the child retaining the old minimum. An index can incur that charge only once. The bound uses the **actual joint reads** required immediately after a movement. Allowing an arbitrary successor index independently at every tape would lose this estimate.

Now fix all these choices. On each of at least $`\delta d`$ new tapes, including the final block, the mover's direction and the subsequent read are specified. Independently, $R$ has probability at least

```math
 \rho=\min(p_-,p_+)\, x\gt0
```

of moving in the opposite direction and writing a different value. Conditional on motion any one write value has probability at most $1-x$. Each such conflict prevents that first movement on that tape. Thus a necessary event for $R$ has probability at most

```math
 m^2\binom{d+k}{k}2^k(1-\rho)^{\delta d}
 \le 2^{-\Omega(d)} .
 \qquad (6)
```

Use $`\binom{d+k}{k}\le(\mathrm e(d+k)/k)^k`$, take $`\varepsilon`$ small enough and use (3). This is a union over possible certificates, with no assumption of randomness in the machine. The tests for different rows of $I$ depend on separate remaining moves and writes. Even a successor in $I$ contributes only its already fixed read. Their product yields $`2^{-\Omega(md)}`$, enough for (4). The number of choices of $I$ and the sparse set is at most $`4^m`$. Header, pointers and all other factors allowed above leave

```math
 \log_2(\text{predicate count at fixed parameters})
 \le \lambda n + O(m\log(m+1))-\Omega(d\min(d,m)).
 \qquad (7)
```

### Balancing the bounds

For $`m\lt c_1 D/\log_2 n`$ in (3), we have

```math
 d\gt\frac{c_0 n\log_2 n}{c_1 D},\qquad
 d\min(d,m)\ge\min\left((c_0/c_1)^2 D,c_0 n\right).
```

Choose $`c_1`$ sufficiently small **after** the constants in (7) are fixed. The loss absorbs the positive term and still has order at least $D$. Larger $m$ was handled by the pointer sum. Summing over the polynomially many choices proves (1).

## Checks and scope

[First.lean](First.lean) proves the return read given an undisturbed cell, the assignment from equal counts and rank minimization, and uniqueness of the charge to a least index. Lean 4.19.0 reports only `propext`, `Quot.sound` and `Classical.choice` in union. [first.py](first.py) exercises the two counting facts, the first return and erasure on fixed traces, and checks the generating functions and a fixed tilt with rational arithmetic. Neither check formalizes (1). The path selection, restricted decoding, weighted sums and asymptotic bounds are by hand.

Equation (1) counts the entire deadline behavior once, independently of how many table spellings or histories it has. It does not upper bound the raw spellings at this rate. Nor does it assert that different behaviors induce different population fractions.

# Two bounds at the requested miss probability

Use $`b=2w`$, $`m=2^w`$, $`k=\lceil\log_2 K\rceil`$ with $K$ an upper bound on the number of accepted images for each seed. The decoder sees the seed and the encoded string. Its answer is NO on every distinct list and it misses each colliding list with probability at most $`\varepsilon`$. These arguments do not require a length bound.

## Arbitrary affine parities

Let $`\mu`$ be uniform on all lists, $D$ the event of distinctness and $`\nu`$ the mixture obtained by taking a uniform unordered pair and planting equality there. Under $`\nu`$ other repetitions are allowed. Suppose $`\varepsilon\le1/8`$. Then
```math
 2^d(k+1)=\Omega(m).
```
This adapts the [FIBER partition idea](https://github.com/amcnamara/research-complexity/blob/6834c6d366f40fe5f3cc71faa2977f30c83aca84/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-fiber/fiber.md) to the opposite polarity. A low-codimension cell can already force a collision, so the upper bound on distinctness inside cells goes the wrong way. We instead build a single truncated algorithm for all possible target images and compare it to planting.

**Uniform cost.** Fix the seed. Start with the entire affine cube. In the current cell, if all outputs are constant, run the decoder on that image and stop. Otherwise pick a nonconstant output and a fair bit. Choose a point of the cell giving this bit and take its path in that output's tree. Intersecting the cell with the path imposes $a$ independent affine equations for $`1\le a\le d`$. Ask them in order, stopping this round at the first violation or when all hold. Update the current cell with the answers obtained, including any violation, then repeat.

Under $`\mu`$, given the transcript and past coins, the input is uniform on the current cell. Consequently each round costs less than two queries in expectation. For any **fixed** potential accepted image $y$, in a live cell there is probability at least $`2^{-d-1}`$ that the random bit disagrees with $y$ and all the equations hold. Then $y$ is impossible thereafter. A stopped computation no longer counts as live. By conditioning one round at a time, the probability of remaining live with $y$ possible after $h$ rounds is at most $`(1-2^{-d-1})^h`$.

Set $`h=2^{d+1}(k+10)`$ and $`r=8192h`$. Reject on either timeout, allowing a decision at the end of the final round. Under $`\mu`$, by a union bound over the at most $K$ accepted images and Markov's inequality on total cost, the probability of losing an acceptance is at most
```math
 K e^{-(k+10)}+2h/r\lt 1/1024 .
```
The truncated algorithm cannot add acceptances.

**Changing the law.** Under $`\mu`$ let $Z$ be the number of equal pairs and $`\lambda=\mathbb E Z=\binom m2/m^2\ge1/4`$. Then $`\nu`$ has density $`Z/\lambda`$. Pair indicators are pairwise independent even when sharing one endpoint, by conditioning on its word. Hence $`\mathbb E (Z/\lambda)^2\le1+1/\lambda\le5`$. Cauchy–Schwarz bounds the lost acceptance under $`\nu`$ by $`\sqrt{5/1024}\lt1/8`$. Thus after averaging in the seed and extra coins, acceptance under $`\nu`$ is at least $`3/4`$. Under $`\mu`$ it is at most $`\lambda\lt1/2`$.

**Cost of planting.** For each fixed choice of coins, the truncated depth-$r$ affine tree has leaves of codimension at most $r$. A leaf can change mass when planting pair $e$ only if its row space contains a nonzero row supported on $e$ with the same mask at both ends. Indeed otherwise the word difference on the leaf is uniform. For fixed $e$, the union of all marked leaves has the same mass under both laws by subtracting all unmarked leaves. The difference in acceptance probabilities is at most that marked mass. At each leaf the graph of marked pairs has a spanning forest with at most $r$ edges, since one row per forest edge is independent by removing leaves. Hence it has at most $`\binom{r+1}2`$ edges. This is the [earlier pair comparison](https://github.com/amcnamara/research-complexity/blob/8d2c5199d2bb239e643176c0c4353a743c1bcb76/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-length/result.md#planting-a-pair-without-a-leaf-count-factor).

Averaging over pairs and coins gives $`\binom{r+1}2/\binom m2\ge1/4`$. This proves the stated estimate. The cost here is for an auxiliary algorithm whose existence follows from the proposed encoding.

## Bounded parity supports

Suppose the union of raw input positions in the queries along each output path has size at most $s$. At $`\varepsilon\le1/32`$ and $`m\ge4(k+2)`$ we obtain
```math
 s=\Omega(m/(k+1)).
```
In particular, if each parity has at most $a$ inputs, then $`ad=\Omega(m/(k+1))`$. This preserves exponent one for individual-bit queries, even adaptive ones, and also for $`a=m^{o(1)}`$ and polynomial $k$ in $w$.

Use $`M'=m/2`$ disjoint pairs with different prefixes, first word ending in zero and second word ending in $`1-x_i`$. The list is distinct exactly at switch vector zero. For a fixed seed and each accepted singleton switch setting $i$, choose an output position distinguishing it from zero. Record all switches occurring on the two paths for that output. At most $2s$ switches are recorded.

Draw a uniform set $T$ of $`t=2(k+2)`$ switches independently of the seed. Call $`i\in T`$ private if its singleton is accepted and its record meets no other element of $T$. Let $P$ count private switches. By a union bound
```math
 \mathbb E P\ge t\left(1-\varepsilon-\frac{2s(t-1)}{M'-1}\right).
```
On every subset of $T$ the output chosen for a private switch reveals its value. Indeed it follows exactly the zero or singleton path because the other switches in $T$ are absent from the corresponding queries. Thus for a uniform subset of $T$, conditional on $T$ and seed, each image has probability at most $`2^{-P}`$. If $`P\gt k`$ the miss or rejection rate is at least $`1/2`$. Unconditionally the rejection rate is at most $`\varepsilon+2^{-t}`$, allowing the empty subset. Hence
```math
 \mathbb E P\le k+2t(\varepsilon+2^{-t}).
```
Combining gives $`2s(t-1)/(M'-1)\ge 1-k/t-3\varepsilon-2^{1-t}\ge1/4`$. This method charges the **union of supports**, which may already contain every input after a single dense parity.

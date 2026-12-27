# One circuit for all bypass contexts

Write $`b=B+1`$, $`D=b(w+1)^3`$. Use the [context conventions](contexts.md) with one shared choice of type per gate. A row node has row children. At a column AND with two column children each prime column must be a union of products of prime child columns except for **one** such query, at $`V=L\land R`$. Write $K$ for that query and fix one representative with exterior support $T$. This note treats $`w\ge\log_2 b`$. The complementary range permits a different direct construction.

A *request* names a physical column node $v$ and one of its old primes. Use any list of $`M=O(bw)`$ requests each realized by an initial context whose path to $v$ does not pass through $V$. A complete sibling on the path can have arbitrarily many occurrences of $V$. Representatives of the same column need not have the same outside labels.

**Claim.** There is a nonuniform Boolean circuit of $`O(D)`$ gates reading the request in one-hot form and a word of $`n=O(bw)`$ bits. For each request exactly one word passes. On that word the circuit also supplies the exterior support of an actual representative of the requested column. If the list is empty the entire construction can be omitted.

This is a statement about Boolean gates with both signs available. In the final lift both rails come from raw inputs on a proof and we use positive gates only. The construction consists of a verifier that allows many valid words, followed by isolation. Routing choices are part of the word **before** isolation.

## Profiles and local transitions

Use the [mixed table rules](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#two-kinds-of-table) on single proofs. A profile has at most $w$ bits, padded with zeros.

* At a column node mark exactly the primes containing the proof.
* At a row node give any decomposition of the proof's row into prime rows. For each local rule fix a decomposition nonuniformly when there is a choice.

Thus a fixed context can read a profile by an OR of bits, using either its prime decomposition or acceptance of the row representatives. At a leaf hardwire the profile. At an OR use the corresponding linear map for the tag, with Boolean OR as addition. At an AND the output profile has the form

```math
z_k=\bigvee_{i,j}\big(T_{ijk}\land x_i\land y_j\big) \qquad (3)
```

for fixed Boolean coefficients and the two child profiles, except for the single coordinate $K$ at $V$.

For a row AND, each pair of marked representatives contributes a decomposition of its composite row. Equality of the resulting union with the required row follows by substituting in each context one child at a time, first against an actual sibling then against a representative. For a column AND with one row child, fix a representative there and extend each parent prime by it to obtain a fixed query on the opposite side. With two row children just use the representative pairs. For two column children use the hypothesized products. The OR rule follows by tagging the representatives or extending the context. These rules do not require unique decompositions.

### Reading a compressed word

Read the [slots and path](contexts.md#encoding), checking the syntax. There is a unique marked path from the root to the requested node. Check unit flow on the acyclic graph, no use of $V$ on the path, and a unique complete sibling request at each marked AND. For a zero-length path mark the root as terminal. For the complete part check live counts, requests to existing slots, the slot rules, and no live zero leaves. Require each live slot to have an incoming use from a complete slot or from the path. This ensures reachability. Also require the linear bound (2) on the number of first pairs, which can equivalently be enforced by the available routing capacity below.

Use prefix counts on the masks to find the selected indices by rank. For example a unary count table of $`O(w^2)`$ entries per arc supplies a Boolean matrix from requested ranks to child slots. Offset the right ranks of an OR by the left count and repeat rank one after the end of a shorter AND list. A fixed-size Boolean selection circuit for each ordered index pair suffices given the ranks, or one can OR over the $`O(w)`$ possible offsets. Applying these maps to vectors of length $w$ costs $`O(w^3)`$ per gate. Across large fan-out collect incoming uses by OR, charging work to arcs. The used raw leaf slots give the actual outside support.

For each of the $`O(w)`$ slots of $V$, recover its own support separately. Start one reachability bit there and propagate down the slot maps to the input leaves. There are $`O(bw^2)`$ possible slot links per traversal, including reuse. The exceptional bit is the complement of $`G(T\cup s)`$ on the resulting support $s$. Together the traversals and copies of this one guard cost $`O(D)`$.

Once complete profiles are available, propagate the empty-context query from the root along the marked path. All its nodes are columns since the terminal is a column and row children are mandatory at row nodes. Represent each query by a union of primes. At an OR extend every marked parent prime by the chosen tag and use its old decomposition. At an AND apply the products of each marked parent prime to the fixed sibling profile to get the union on the path child. For a row sibling, substitute its marked representatives instead, using the decompositions of the resulting child contexts. The bypass avoids the exceptional product. This is $`O(w^3)`$ per physical gate. The resulting union must include the requested prime as a summand and use only primes contained in it. This is necessary by primeness and sufficient by inclusion. All comparisons are with fixed sets, so the inclusion bits for this test are constants.

## Sharing the combinations in (3)

A full use of (3) costs $`O(w^3)`$. If one side is fixed for many uses at the same gate, first form all coefficients in the other side by taking the partial ORs once for $`O(w^3)`$. Applying the resulting map to each of $`O(w)`$ other profiles costs $`O(w^2)`$ each. Compute both choices of fixed first slot. By (2) all but $`O(b)`$ pairs in total are handled. The remaining pairs are the first $`d_v=\min(a_v,b_v)`$ at each AND $v$. Set the exceptional output coordinate to zero throughout (3) and patch it by the support test above.

We detail why a **single** circuit can handle these varying demands. Merely summing running times for different requests would not prove the gate bound. The checks below implement routing with certificate bits. Their existence uses no uniform algorithm.

### Packing records with bounded total traffic

For any sufficiently large even $N$, take a bipartite graph from $N$ places to $`N/2`$ places with a constant number of edges out of each left vertex. Every subset of size at most $`N/4`$ can be matched into the right side. Indeed choose 12 neighbors independently and uniformly with replacement. A failure of Hall's condition for a set of size $s$ puts all its neighbors in some set of size $s$. The union bound for this size is at most

```math
\binom Ns\binom{N/2}s(2s/N)^{12}
\le \left(2e^2(2s/N)^{10}\right)^s .
```

The sum for $`1\le s\le N/4`$ is less than one. Fix the edges. A bit per edge specifies a route. Require one selected edge from each active place, none from unused places and at most one incoming selected edge per destination. Check with linear prefix counts truncated at two. Copying an $l$-bit record costs $`O(N(l+1))`$ binary gates over all edges, even with large right degrees. The same certified matching can transmit replies in reverse. Successive halvings to an array at least four times the active bound cost a geometric sum.

Choose a power of two $`H=\Theta(b)`$ large enough for the number of gates, every valid total $`\sum d_v`$ from (2), and the small-size padding. Set $`N_0=4H`$.

1. Pack the active first pairs from $`O(bw)`$ places down to $`N_0`$ places, padding to a power of two as needed. If there are fewer places just pad. Guess a reply of $w$ bits per packed place and transmit it back. These replies let all the local gates run in topological order even though the requests to be verified carry **computed** child profiles. Send the actual pair of child profiles, the physical gate name and the claimed reply forward along the same matching. The paths are fixed by the word, independent of these data. Small records use $`O(w+\log b)=O(w)`$ bits. Their routes and guesses need $`O(bw)`$ bits and their gates cost $`O(bw^2)`$.
2. Make exactly $`d_v`$ copies of the coefficient table for each gate in a second array of size $`N_0`$, in any order. A payload contains the gate name, coefficients and demand, at cost $`O((w+1)^3)`$ bits. Compute the binary digits of the unary demands locally. At level $j$ with $`N_j=4H/2^j`$ places retain one payload per gate with $`d_v\ge2^j`$. Start at level zero. Filter for the next threshold and halve by the preceding matching rule. At most $`H/2^{j+1}`$ survive. Stop at $`j=\log_2 H`$.
3. Come back down. At level $j$ take two copies of every returned payload from level $`j+1`$ and one copy of each retained payload at level $j$ with digit $j$ set. Begin with an empty higher return. For gate $v$ the total now is $`\lfloor d_v/2^j\rfloor`$. Pack these $`2N_j`$ possible places into $`N_j`$ places. At most $`N_j/4`$ are active. Thus the replication uses $`O(b)`$ possible payload moves in all, costing $`O(D)`$ with $`O(b)`$ route bits.
4. Permute only the small records to match this second array. Use the recursive [Beneš network](https://www.cse.iitb.ac.in/~ranade/606/benes.pdf#page=1). Pair the inputs and pair the outputs. Any desired permutation defines a degree-two bipartite multigraph on the pairs, hence the edges can be alternately colored around even cycles. One color goes through each half-size network by input and output switches. This recursion costs $`O(b\log(2b))`$ switch bits and $`O(bw\log(2b))`$ gates. Require equal active flags and matching gate names. Check every active (3) against its reply using its payload. This costs $`O(D)`$.

For a malformed word any failed check rejects. For a valid context all matching and permutation choices exist and true replies work. Conversely the local equations force every used reply to be correct by induction over the original acyclic circuit. The guesses break the wiring dependency, with no assumption that the guessed profiles are correct.

This gives an $`O(D)`$ verifier with $`n=O(bw)`$ certificate bits. The empty and zero-support cases need no special advice. For every allowed request the [compressed representative](contexts.md) and the routing argument give at least one valid word.

## Isolating one successful word per request

For a finite list of $M$ nonempty sets of $n$-bit words, there is a common family of $`O(\log(2M))`$ tests, each with a selectable prefix length, such that picking a test and length for each set leaves exactly one word there. We need low gate cost for the tests, since a dense parity matrix may exceed our budget. Assume $`M,n\ge1`$, padding if necessary.

First fix a binary linear encoding of $n$ bits whose different words disagree at a constant fraction of positions. Here is an elementary version with $`O(n\log(2n))`$ gates. For $`t=4\lceil\log_2(2n)\rceil`$ independent uniform permutations concatenate the $n$ running prefix parities in each order.

Put $`\delta=2^{-20}`$. For a fixed nonzero difference of weight $s$, its ones occupy uniform positions $`i_1\lt\cdots\lt i_s`$ in one order. The prefix word has weight the sum of the lengths from each odd-indexed position to just before the next one, ending at $n$ if necessary. If this weight is below $`\delta n`$, at least $`k=\lceil s/4\rceil`$ of the lengths are at most $`4\delta n/s`$. For any $k$ specified lengths, prescribing their exact values has probability at most

```math
\binom{n-k}{s-k}\big/\binom ns \le (s/n)^k .
```

Indeed the $`n-s`$ zeros are uniformly distributed among all weak compositions into $`s+1`$ gaps and each prescribed length fixes one gap. Thus the bad probability per permutation is at most $`2^s(4\delta)^k\le 2^{-3s}`$. The probability of at least half bad is at most $`2^t2^{-3st/2}\le2^{-st/2}`$. Summing over weights with at most $`n^s`$ differences of weight $s$ gives less than one. Fix orders giving relative distance at least $`\delta/2`$.

For each test form $`n+3`$ independent output bits. Each uses the parity of a random sample of $`O(\log(2n))`$ encoded positions with replacement, including each sampled bit independently with probability one half, plus a uniform independent offset bit. All positions, inclusions and offsets will be fixed in the circuit. For two different words the probability their outputs agree at one bit is at most $`(1+\epsilon)/2`$ where $`\epsilon=1/(4(n+3))`$. Choose the sample size so missing every separating position has probability at most $`\epsilon`$. If any such position is sampled, one coin makes the difference fair. The offset makes the first word's bit fair independently of the difference.

For a set of size $q$ use length $`l=\lceil\log_2 q\rceil+3`$ and require this prefix to vanish. Each word survives with probability $`2^{-l}`$ and each distinct pair with probability at most $`2\cdot 2^{-2l}`$ since $`(1+\epsilon)^l\le e^{1/4}\lt2`$. Writing $Z$ for the number surviving and $`\lambda=q2^{-l}`$, we get

```math
\Pr[Z=1]\ge\mathbb E[Z-Z(Z-1)]
\ge \lambda-2\lambda^2\ge 3/64,\qquad
1/16\le\lambda\le1/8. \qquad (4)
```

A union bound after $`O(\log(2M))`$ independent tests gives a fixed family working for every set. Each request checks just one designated prefix of one designated test. Compute all zero-prefix flags by chains and wire the appropriate flag to each request. No enumeration of the words occurs in the circuit. This uses the isolation principle of [Valiant and Vazirani, Section 2](https://ics.uci.edu/~vazirani/ValVaz.pdf#page=5) for a nonuniform list, with the sparse implementation proved above.

The total extra cost is

```math
O(n\log(2n)\log(2M)+M)=O(b(w+1)^3),
```

since $`n,M=O(bw)`$ and $`w\ge\log_2 b`$. Apply this to the successful words of the verifier, including every guessed bit and all routing information. The resulting circuit has the claimed uniqueness and cost. Randomness has only been used to prove existence of fixed wiring. All evaluations on actual inputs are exact.

## Verification boundaries

[Profiles.lean](Profiles.lean) checks the partial evaluation of (3), its use on a path, the private-point test for equality with a prime, the integer identity in the return pass and the pointwise inequality for (4). In order, the first three print no axioms. The last two print `propext` and `Quot.sound`. The existence and sizing of the verifier, matching graphs and isolating family are hand proofs.

[profiles.py](profiles.py) takes the actual reconstructed contexts from [contexts.py](contexts.py). It compares all complete profiles it visits with the original guard and every partial path query with the original column. Paths passing through $V$ are counted separately and left to the top probes. The repeated-squaring control omits depth three here because it has multiple misses. In the last column the verifier must evaluate the exceptional bit in a complete sibling even though the path itself avoids $V$.

| Family | Bypass queries | Through product | Complete profiles | Exceptional bit evaluations |
|---|---:|---:|---:|---:|
| Exterior controls | 77 | 16 | 62 | 1 |
| Separate | 605 | 875 | 1,674 | 89 |
| Same child twice | 1,184 | 1,497 | 2,956 | 189 |
| Nested | 1,282 | 2,339 | 3,745 | 231 |
| Repeated squaring | 236 | 0 | 9,150 | 0 |

[routing.py](routing.py) checks matching, replication and permutation of tagged records on all 3,125 demand vectors of length five with entries zero through four and 100 further 128-gate cases. It also tests isolation on every nonempty set of words through length four. For length four the fixed sample of 48 encoded positions has minimum distance 14 and 78 tests suffice on these 65,535 sets. The code checks finite choices and local computations. It does not simulate a large universal circuit gate for gate or rely on a finite success rate to prove the asymptotic result.

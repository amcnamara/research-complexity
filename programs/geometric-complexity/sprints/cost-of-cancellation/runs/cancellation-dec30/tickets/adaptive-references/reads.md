# Reading many selected cells with one mixed hinge per entry to leading order

This is a component of the signed control for [the paired projection](../consistent-lengths/collisions.md#1-one-objective-space). Each physical binary maximum costs one. Arbitrary signed affine gates and fan-out are free. All graphs below are acyclic and fixed before the prices. The construction is nonuniform and uses no random choices during evaluation.

## 1. Interface

Write $`\ell=\lceil\log_2 n\rceil`$. One table has $`N=p^2`$ independent entries $`C_v`$. Its $q$ requests may be in arbitrary order, including repetitions, and

```math
 q=O_A(N/\ell^{11}),\qquad N=\Theta_A(n^2/\ell^{10}).                 \qquad (1)
```

The scale $`H\ge0`$ and request addresses are computed without the mixed tables. On the region where the read is required, $`H\gt0`$, $`|C_v|\lt H`$ and each address is an integer in $`[N]`$ times $H$. Outside this region all formulas still define continuous piecewise-linear functions. They need not retrieve anything there.

**Claim.** All requested values in their original order cost $`O_A(N\ell^2)`$ maxima. Of these, at most

```math
                          N+O_A(N/\ell)                              \qquad (2)
```

can have a nonzero gap derivative in the table coordinates at **any** reference, including ones outside the region. The first $N$ such gates have gaps $`C_v+4b_v-2H`$, where $`b_v`$ is the private request flag. Thus at a valid query they each have a fixed strict branch for the entire open table box, conditional on the addresses. This count includes the circuitry producing and decoding the signals.

## 2. Operations on lists

Flags are zero or $H$ on valid inputs. A key comparison returning $H$ just for $`a\gt b`$ on integer multiples of $H$ is $`[a-b]_+-[a-b-H]_+`$. Use complement, minimum and maximum on flags. To carry a payload $z$ bounded by $`P H`$ in absolute value conditional on flag $h$, use

```math
                       T_h(z)=\max(-Ph,\min(Ph,z)).
```

This gives zero or $z$ on the required inputs and uses two maxima. A fixed large polynomial $P$ in the list and key sizes suffices here. Every field below is a scaled index, a constant number of flags, or a sum or difference of polynomially many bounded terms. Constant-width records can therefore be conditionally exchanged at constant cost. Sorting keys can include an original position as the last digit by a fixed affine weighting. This gives deterministic behavior for repeated primary keys. Never use a discontinuous sort of arbitrary real payloads at a comparison tie.

A length $m$ list can be sorted in $`O(m\log^2(2+m))`$ comparisons. For instance use [Batcher's odd-even merge](https://doi.org/10.1145/1468075.1468121). Pad to a power of two with distinct large keys. Recursively merge odd and even positions of two sorted halves, interlace and compare positions $`(2,3),(4,5),\ldots`$. To see this suffices, threshold at any key. The number of small keys from the odd lists exceeds that from the even lists by zero, one or two. After interlacing, at most the indicated neighboring exchange is needed at the end of the small keys. This gives $`O(m\log(2+m))`$ for a merge and the stated sorting bound. Return payloads by reversing saved exchanges or sorting on original indices.

The following fixed operations use a constant number of sorts and linear scans per list.

* Sort requests with one record per possible key, placing the directory record first within its group. Neighbor tests identify requested keys. Copy fixed directory data by a left-to-right scan, resetting on a directory record. The first request in a group represents all its copies. Restore the requested order as needed.
* To sum data by key, sort with a directory record **last** per key and reset the running sum on key changes. Read the sum at each directory record. To broadcast it, do a reverse scan. Special flags can exclude inactive records from sums. Use scaled counters (add flags) to count active records.

The scans can use the same conditional operation $`T_h`$. Their depth is immaterial. Address preparation in the next section takes no mixed input. The only directory actions of size $N$ use private data, including **fixed** incidence information. Sorting the mixed values themselves in that directory would spoil (2).

## 3. A fixed incidence matrix

Put $`m=\lceil N/\ell^4\rceil`$. For sufficiently large $n$ choose 16 buckets in $`[m]`$ per key, allowing repeated incidences. Every set of $`s\le q`$ distinct keys must meet more than $`12s`$ different buckets. To see existence take independent uniform choices. For $`1\le s\le q`$, the probability of failure at size $s$ is at most

```math
 \binom Ns\binom m{12s}(12s/m)^{16s}
 \le \left[e^{13}(N/s)(12s/m)^4\right]^s .
```

Here $`12q\lt m`$ eventually. The bracket increases with $s$ and is $`O_A(\ell^{-17})`$ at the allowed upper size by (1). The sum is below one. This argument fixes a graph for **all** requests, with no distributional assumption on prices.

Count multiplicities even on one key. Among the $`16s`$ incidences from such a set, more than $`8s`$ occupy singleton buckets, since each nonsingleton bucket takes at least two. More than half the keys therefore have a singleton. Deleting all such keys and repeating uses at most $`1+\lceil\log_2(1+q)\rceil`$ rounds. This is the elementary expansion argument used here. For related incidence and collision estimates see [Berinde et al., Definition 5 and Lemma 9](https://arxiv.org/pdf/0804.4666v1). For comparison, [Asharov, Lin and Shi, Proposition 4.11](https://arxiv.org/pdf/2010.09884v2) use expander-based compaction in a Boolean circuit model. Here the list of requested positions is known from the private prices. The graph recovers actual real values using signed **sums**, with multiplicity, at the buckets.

## 4. One mask and a smaller decoding calculation

Use the private operations of Section 2 to prepare $`b_v=H`$ for every requested key and zero otherwise, and to attach the 16 bucket names to its first request. This costs $`O((N+q)\ell^2)`$. The names are hardwired multiples of $H$. All 16 incidences of a representative can be kept in the same record or expanded into 16 records. There is no input-indexed wire.

Use **one** mixed hinge per cell,

```math
              V_v=[C_v+4b_v-2H]_+ .
```

Unrequested cells contribute zero. Requested cells supply $`C_v+2H`$. Form one affine sum per bucket of all incoming $`V_v`$ with their multiplicities. These sums are the only mixed data needed for the following computation.

In each round use the list of at most $`16q`$ incidence records and the $m$ bucket records. Count live incidences by bucket, mark singleton incidences, and for each live representative with a singleton take the first such incidence in a fixed order. Copy the bucket value there to recover $`V_v`$. Simultaneously subtract that recovered value at **every** incidence of every newly recovered key. This uses broadcasting and summing by key as in Section 2, with the recovered values sent to the 16 records of their own representative. Remove the recovered representatives from the live flags. The invariant is that each bucket contains the sum over precisely the remaining live incidences. This proves the read even when a key sends several copies to the same nonsingleton bucket. After the fixed number of rounds, restore repeated requests by their representatives and subtract $`2H`$ at each output.

These rounds use $`O((m+q)\ell^3)=O_A(N/\ell)`$ physical maxima in total, including data movement and final distribution. Count all of them as potentially mixed. The private directory, no matter how many gates it uses, has identically zero mixed derivative in every formal branch. This proves (2). The common incidence matrix and the free sums are used within the stated signed affine model. A bit-operation, positive-circuit or bounded-fan-in arithmetic cost would require a different accounting.

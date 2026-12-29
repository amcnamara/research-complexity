# Linear certificates in the actual bit length

**WIDTH · sharing · candidate.** In the [varying-order family](redesign.md#the-fully-printed-family) keep the first path canonical. There are promised prints on which **every** certificate for the decision must inspect $`\Omega(N)`$ distinct wiring bits. This applies to arbitrary functions correct on the two promise sides, regardless of mixed answers. A certificate here fixes physical print positions, enough to force the answer among the promised prints of the family. Auxiliary proofs in other models are outside this certificate measure.

For a literal-labelled NBP with $`S\ge2`$ vertices, including one accepting sink, some one promised input of the accepting polarity requires all of the following on **every** accepting path.

* $`\Omega(N)`$ distinct name bits.
* $`\Omega(n)`$ distinct data bits.
* At least $`1+(\lfloor n/16\rfloor-1)/\log_2 S`$ alternating phases of data and wiring, after ignoring fixed positions.

Thus [the common deterministic program](redesign.md#the-fully-printed-family) has optimal worst-case path length up to constants. Its physical size is quadratic in $n$. Here $`N=\Theta(n\log n)`$, and the argument gives only a linear lower bound in $N$ for physical size. These costs are compatible with polynomial time.

## Suffix of sensitive names

Use sufficiently large multiples of 24. Number sites from one, so the printed coordinate of site $i$ is $`i+2`$. Use the first $`8t`$ sites for the [equality blocks](redesign.md#a-necessary-alternation-bound), now with $`t=\lfloor n/16\rfloor`$. Their final site is empty in both orders. Take the largest power $`L=2^d`$ at most $`n/16`$. Define

```math
 A=2L\left(\left\lfloor\frac{n+2}{2L}\right\rfloor-1\right),\qquad
 h_j=8t+4j+1,\quad u_j=h_j+1,\quad c_j=A+2j-2
 \quad(0\le j\lt L).
```

The helpers lie in disjoint intervals $`[h_j,h_j+3]`$ ending by $`8t+4L\le 3n/4`$. The bank sites $`c_j`$ are even and strictly later, since $`A-2\gt n-4L\ge 3n/4`$. They fit since $`A+2L\le n+2`$. Their printed names are $`A+2j`$ with common high bits and a trailing zero.

Use the increasing order on the whole suffix in the first path. In the second suffix start with that order and exchange $`u_j`$ with $`c_j`$ for every $j$. This is a permutation on the even sites. Set the occupancy at $`c_j`$ to the parity of the $d$ bits of $j$. Give $`h_j`$ the opposite value. All other suffix sites are empty. In the first path every helper odd site has empty neighbours and every bank site has empty neighbours. In the second path the only possible occupied pairs in the suffix are $`h_j,c_j`$, whose bits are complementary. In particular the whole print still has $`I=[X=Y]`$ for the two independent words of length $t$ in the prefix.

Fix $`X=Y`$. For each unordered hypercube edge $`\{j,j'\}`$ with $`j'=j\mathbin{\mathrm{xor}}2^i`$, $`0\le i\lt d`$, exchange the **locations** of $`c_j,c_{j'}`$ in the second order, keeping the data fixed. Alternation and the Hamiltonian property survive. One previously empty bank site now has its place taken by an occupied site next to an occupied helper. This makes $`I=0`$.

At the location for $`c_j`$ both neighbours $`h_j,h_j+2`$ are strictly smaller than every bank site. Both incident records therefore have the bank name second even after sorting. The changed bits in the entire binary description are exactly bit $`i+1`$ from the low end (bit zero is least significant) of those two second names at each of the two locations. No other field changes. Each of these four bit positions identifies its bank location and its dimension. For fixed location and dimension there is exactly one incident cube edge. Thus all $`dL/2`$ blocks of four positions are pairwise disjoint.

## Consequences

Take either of the [colour pins](redesign.md#a-necessary-alternation-bound) with $`a=c\ne b`$. Each exchange changes the promised answer. A certificate missing a block would give the same decision on these two prints. It needs at least $`dL/2=\Omega(N)`$ different name bits. Also, in each prefix block changing just the data choice while keeping the wiring fixed flips the answer. These $t$ disjoint pairs of data bits force at least $t$ data queries. Both estimates apply at **every** diagonal print. For a separator required on the full promise there is a stronger local observation. For each cube edge, just change the one name bit next to the occupied helper, replacing the empty site by the occupied one. The list can now repeat a site, which is permitted by the [two-edge calculation for arbitrary pair lists](https://github.com/amcnamara/research-complexity/blob/ea3c0f8e56da0dfd10b51af12104b95e97b1bda4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-partitions/face.md#fields). The single change keeps two distinct increasing names in the record and gives a valid opposite promised answer. All these individual positions are essential for **any** completion on the full promise.

On an accepting NBP path, the tested positions form a certificate since the same path would succeed on any input agreeing there. Choose the polarity pin making the diagonal accept. On the unexchanged suffix, the equality argument from (2) in [the phase bound](redesign.md#a-necessary-alternation-bound) still applies, with $t$ replacing $`n/8`$. Take the maximum over diagonal inputs of the minimum number of phases on an accepting path. It is at least $`1+(t-1)/\log_2 S`$. On an input attaining this maximum all three claims hold simultaneously. Treating suffix positions as fixed for this phase argument only weakens the bound on the number of phases in the actual tests.

For a deterministic decision tree the same certificate requirement holds on the unique path to its answer. Even for a randomized bit-query procedure with pointwise error $`\epsilon\lt1/2`$, coupling the coins on a diagonal input and each exchanged input gives probability at least $`1-2\epsilon`$ of touching that exchange's block on the diagonal input. The outputs can differ only after such a query. Summing gives expected name queries at least $`(1-2\epsilon)dL/2`$. The phase claim above is for exact acceptance by existence of a path. No random alternative is assumed in that claim.

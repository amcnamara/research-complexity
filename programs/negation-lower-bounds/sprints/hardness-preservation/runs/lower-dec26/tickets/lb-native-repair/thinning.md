# Removing cross-block requests by retaining a linear subfamily

We can sometimes obtain the [interval criterion](intervals.md) even when it fails on the whole projection. The following gives a necessary incidence condition for a counterexample. It concerns how many **different sets of other owners** can use the same physical wire. The number of cliques making the request can be arbitrarily large.

Use any linear subfamily of size $`B=\Theta(v)`$ and any permissible assignment of terms to owners as there. Retain also the same exponential hardness constant $c$. We may discard $`o(v)`$ owners first so there are designated sets of size $`o(v)`$ per owner and the outside traces have logarithm $`o(v)`$ per owner. The isolated witnesses survive. Nothing in the repair rule requires the final vertex sets to be designated beforehand.

For a physical occurrence $e$ of owner $b$ form the family $`\mathcal L_e`$ as follows. For every term using $e$ assigned to a different owner, take the set of all blocks whose variables occur physically in the term, with $b$ removed. Keep only the distinct inclusion-minimal sets. Each is nonempty since every designated owner must supply a positive certificate and rejects zero. For $`0\lt p\le1`$ put

```math
q_e(p)=\min\left(1,\sum_{A\in\mathcal L_e}p^{|A|}\right).
```

**Sufficient condition.** If for some fixed $`p\gt0`$ and all sufficiently large lengths
```math
\sum_e q_e(p)\le cvB/8,
\qquad (3)
```
a joint repair exists. For this sum one can ignore edges outside the designated sets, since they are already included in the outside trace estimate. One can also ignore edges whose readings in chosen isolated witnesses are determined by the outside trace and $`o(v)`$ extra bits per owner, provided the **whole list** ignored this way is jointly determined.

Independently retain each owner with probability $p$, setting all variables of the other owners to zero. Given that $b$ survives, $e$ is still used in a term assigned elsewhere only if some set in $`\mathcal L_e`$ survives completely. Its probability is at most $`q_e(p)`$. The expected number of surviving owners with more than $`cv/2`$ remaining charged occurrences is at most $`2p\sum_e q_e(p)/(cv)\le pB/4`$. Hence one choice leaves at least $`3pB/4`$ good owners. Delete the rest. A term meeting a deleted owner disappears, so these deletions cannot increase the charge.

For each good owner, the logarithm of the number of marked traces is now at most $`cv/2+o(v)`$. Use all the retained isolated witnesses from before thinning. The interval theorem gives monotone cost at least $`2^{cv/2-o(v)}`$ per group. This counts actual circuits after the final pinning. The random experiment is an existence argument for a fixed projection, with exact correctness on the whole cube.

The proof works unchanged with the actual conditional probabilities or any upper bounds on them in place of the displayed union bound. This gives the following examples.

* If at most $K$ different owners use each incident variable as a foreign request, the probability is at most $`Kp`$ by union over those owners. This remains true with unboundedly many terms per pair and regardless of how many other owners simultaneously contribute to a term.
* If a bounded set of other blocks meets every set in $`\mathcal L_e`$, use that set in the same union bound. The set may depend on $e$. No bound on the number of assigned owners making requests is needed.
* If at most $`C^j`$ distinct minimal requester sets have size $j$ at each charged occurrence, for a common constant $C$, then $`q_e(p)\le Cp/(1-Cp)`$ for $`Cp\lt1`$. This goes to zero uniformly. An exceptional $`o(v^2)`$ occurrences is harmless in all three examples since each contributes at most one.

## A stronger necessary condition

The probability bound can be used together with the number of possible **distinct patterns**, even if the raw incidence sum is large. Put $`B\ge\gamma v`$ and fix any $`0\lt p\le 1`$. For any fixed $`\varepsilon\lt c\gamma/8`$, call an incident read heavy here when the actual probability of some set in $`\mathcal L_e`$ surviving under the above conditioning exceeds $`\varepsilon`$. For the other incident reads we charge their actual conditional probabilities.

Take any fixed $`0\lt\theta\le1`$ and $`\varepsilon\lt c\theta\gamma/8`$. If at least $`\theta B`$ owners have heavy trace logarithm at most $`cv/4`$, retain them before sampling. Classify the edges using the original subfamily. Retaining fewer owners can only decrease the conditional probability at a light edge. Their total contribution is at most $`\varepsilon n\lt cv(\theta B)/8`$. The interval proof applies with at most $`3cv/4+o(v)`$ bits of trace information per good owner. Equivalently on any sequence of lengths defeating every fixed linear, exponential repair, for every such $p$ and $`\theta`$ fewer than $`\theta B`$ owners can have these small heavy traces eventually. This statement is uniform in the term assignment and choice of isolated representatives.

In particular take $`\theta=1/4`$. At least half the owners have $`O_\gamma(v)`$ total physical occurrences, by counting edges. On a positive fraction of the owners a failure of repair forces **linearly many simultaneously shattered heavy positions**. Indeed for at most $`Kv`$ positions a family with no shattered set of size $`\lfloor\eta v\rfloor`$ has at most $`\sum_{j\le\eta v}\binom{\lceil Kv\rceil}{j}`$ distinct traces. Its logarithm is below $`cv/4`$ for sufficiently small fixed $`\eta\gt0`$. For completeness the cardinality bound follows by deleting one position, taking the union of the two sections and their intersection, and inducting on the remaining positions. The union keeps the dimension bound and the intersection lowers it by one since a set shattered in both sections extends by the deleted position. Empty families start the induction.

Thus a proposed obstruction needs many independently variable request patterns on positions that can still be borrowed under arbitrarily sparse **constant-density** retention. This is a necessary condition. A shattering count gives no monotone lower bound for the resulting components.

# Two cheap regional problems on an expander

**Adverse family.** Join two disjoint paths of $`n\ge2`$ vertices by a perfect matching in an arbitrary permutation. The graph has order $`v=2n`$, $`3n-2`$ edges and maximum degree three. Its four endpoints have degree two, so $`P=16n-16`$. Any odd public charge is allowed. We will use the partition into the two paths, without assuming a circuit must respect it.

## Some matchings give constant expansion

Use a uniform permutation. Fix $`1\le s\le n`$. A shore of size $s$ and edge boundary at most $`\delta s`$ has at most that many path transitions. There are at most

```math
4\sum_{i\le\delta s}\binom{2n}i\ \le\ 4(2\mathrm e n/(\delta s))^{\delta s}
```

possible membership strings, by choosing the two starting bits and transition positions. We use the binomial sum estimate $`\sum_{i\le q}\binom Ni\le(\mathrm e N/q)^q`$ for $`0\lt q\le N`$, obtained by inserting weights $`(q/N)^i`$ into the binomial expansion.

If the shore has $a$ vertices of the first path and $`s-a`$ of the second, the cut needs $`|2a-s|\le\delta s`$. The matched image of the first set is a uniform $a$-subset, and it must differ from the second set in at most $`\delta s`$ positions. Since $`\binom na\ge(n/a)^a`$ by multiplying the factors, the probability for this fixed shore is at most $`(\mathrm e n/(\delta s))^{\delta s}(a/n)^a`$. Use the upper bound on $a$ in the base and the lower bound in the exponent. The union bound at size $s$ becomes

```math
4\left[
(2\mathrm e^2/\delta^2)^\delta
\left(\frac{1+\delta}{2}\right)^{(1-\delta)/2}
(s/n)^{(1-\delta)/2-2\delta}
\right]^s .
```

At $`\delta=1/4096`$ the exponent of $`s/n`$ is positive and the constant in brackets is below $`3/4`$ (even replacing $`\mathrm e`$ by three). For fixed $s$ the bound tends to zero and the geometric majorant has summable tail. With probability tending to one no bad shore exists. Thus there are such simple expanders for every sufficiently large $n$.

## Gate count for every answer

On any one path with given boundary labels, use a two-state monotone circuit. At a prefix retain one bit for each possible outgoing internal address, recording if the prefix has a compatible assignment. For each outgoing address OR over the incoming addresses the AND of the preceding bit and the corresponding tuple bit. Ends omit the missing address. All local tuple bits may first be replaced by their affine-hull bits as in [the interface proof](interface.md). This costs a constant per vertex at degree three, once for all uses. The recurrence is exact by induction on prefix length.

* Each isolated path problem costs $`O(n)`$ gates, as does a single pinned query. The essential-port lower bound gives $`\Theta(n)`$ on the path. On the expanding members, under the external premises of [GLOBAL](../l2-global/evidence.md) at `467830140a56f863779f8974894887f7a23b3aee`, even $`N(G)\ge 2^{\Omega(n/\log n)}`$. These particular two disjoint restrictions therefore fail to retain any fixed power of $`M(G)`$. This last comparison uses the external premises.
* For **all** boundary labels at once, each path uses $`O(2^n)`$ gates. At prefix length $j$ compute the two bits for each of $`2^j`$ prefix assignments, reusing the shorter prefix. The sum over $j$ is below $`2^{n+1}`$. Align the matching by wires. For each complete assignment AND the two final bits and OR these $`2^n`$ results with binary gates. This tests global feasibility of the hulls, hence both entire closures, independently of the charge. The sending path uses exactly $`2^n`$ trace signals. Any monotone assembly invariant on its point inputs uses at least $`2^n-P`$ physical gates by the interface bound, so the total price in this model is $`\Theta(2^n)`$ for **every** matching. This price is unconditional.
* Observe $t$ fixed path edges, splitting the sending path into intervals of lengths $`n_1,\ldots,n_{t+1}`$. Send interval tables for every assignment to the interval's crossing labels and to its at most two incident observed edges. The prefix construction costs $`O(\sum_j 2^{n_j})`$ gates and uses at most $`4\sum_j 2^{n_j}`$ signals. On a point word the table marks exactly the local crossing labels and endpoint addresses. Thus the zero-observation hypothesis holds, and the weighted lower bound is within a factor four in **width**. The receiver can join intervals by the same two-state recurrence using the common observed addresses. For every crossing prefix ending at an interval boundary, compute the two endpoint bits once. Summing over those strictly increasing prefix lengths costs $`O(2^n)`$ gates. The other path and final conjunctions and disjunctions cost $`O(2^n)`$ as before. A narrow message by itself does not bound this receiver cost by the same narrower expression.

As a control, take the identity permutation, a ladder outside the expander family. An unrestricted circuit sweeps both paths together in $`O(n)`$ gates with four states for the pair of outgoing addresses. At each step OR over the previous pair and the common rung label the AND of the previous state and the two tuple bits. With the specified interval interface on one path, build matching interval tables on the opposite path too. For each fixed pair of entrance and exit states, OR over the local common crossing string the AND of the two table entries. The number of state pairs is bounded, and the interval steps join by the four-state recurrence. The total cost is $`O(\sum_j 2^{n_j})`$, matching the width lower bound up to constants in gates as well, since $`P=O(n)`$ and all ports are essential. Thus a single fixed decomposition can be exponentially more expensive than unrestricted redesign.

## Limits of the test

The expander conclusion concerns the two path restrictions and the cost of recombining by the specified messages. Other connected subgraphs may retain fixed powers. Even at this cut a circuit may use internal tuple information immediately, or an exponential variety of feedback patterns. The estimates distinguish these options from a generic conversion through a small bank of regional answers. They prove no separation of unrestricted $`C_0`$ and $`C_1`$.

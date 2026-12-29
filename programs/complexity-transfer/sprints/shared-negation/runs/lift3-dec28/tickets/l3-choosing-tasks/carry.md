# A carry defeats both converse tests

**Adverse test on the reviewed endpoint itself.** On one hard installation the [reviewed binary selector](../l3-review-middle/review.md#a-single-selector) at `adc74c64a55af2b82e0eced3c945867b1d66b938`, checked at `b91f575a9a92cafe56fc8489b8dded7c359bb4f5`, has the **same list of actual words** for every order and all minimizing ties. Nevertheless at **every corner for every task** its marginal has block sensitivity $\Omega(P/\ell^2)$ and its integer label on the donor cube has real degree $(1-o(1))m$ for $m=\Theta(P/\ell)$ tasks. Both are larger than the lower certificates obtained from [the negative example](disjoint.md#test-on-a-full-decision). Thus neither large quantity suffices for evasion.

Keep the [fixed model](middle.md#experiment), including the original lower premises. Use the reviewed decision with $g=\lfloor\ell/128\rfloor$ and $p(x)=\lfloor x/g\rfloor$ at raw weight $x$. The same argument uses any fixed positive width coefficient giving the reviewed scale. Take the common direct placement with zero-star exterior padding and the hard successes consisting of top and coherent donors. Every donor of task $i$ loses the same number $d_i=O(\ell)$ of raw bits from top, since exactly one tuple is selected per socket.

Choose a common $D=ug+1\ge\max_i d_i$ with $D=O(\ell)$ and $u\ge1$. For task $i$ add $D-d_i$ private logical bits, each going to an otherwise unused exterior port, all one at top and all zero at each donor and failure. Keep the zero star at each such vertex. This is a valid positive wire map. A positive separator would restrict at these zero bits to one for the original donors against failures. Both signs and the regional disagreement persist even with arbitrary extra padding by [the original stem calculation](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means). After choosing $D$ we may keep a small enough constant fraction of the pieces to leave ample exterior sites for all the private bits and at least $g$ more. Add constant exterior ones so the total initial raw weight $x_0$ is divisible by $g$.

After moving any $t$ tasks the label is

```math
                        p_t=x_0/g-ut-\lceil t/g\rceil .
```

Every step to a donor strictly drops, and all choices of donors minimize. There is one common sequence of $m+1=\Omega(2^k)$ labels. Apply [single-family erasure](../l3-common-contacts/orders.md#a-common-ordered-subset) once for bounded common exceptions.

Yet the marginal of any given task at $t$ other moved tasks is $u+[g\mid t]$. To change it at any corner, take the larger side of the other tasks, moved or unmoved. Flipping some number $j$ between one and $g$ in that direction toggles divisibility, by cycling through all residues. There are at least $\lfloor(m-1)/(2g)\rfloor$ disjoint blocks of this size. At top even all singletons work. The [probe and approximation tests](disjoint.md#proof-by-disjoint-changes) therefore also have growing costs.

For the degree statement subtract $u$ from this marginal. An exact multilinear representation of the original integer label of degree $d$ gives degree at most $d-1$ for that difference on $m-1$ bits. Average over permutations of those bits. A monomial on $j$ distinct variables averages at weight $t$ to $\binom{t}{j}/\binom{m-1}{j}$, so there is a univariate polynomial of degree at most $d-1$ representing the divisibility indicator at $0,\ldots,m-1$. It has value one at zero and $m-\lceil m/g\rceil$ distinct roots. This proves the asserted lower bound. The binary selector itself needs no changes for the test.

The first failed converse is precise. The disjoint flips change the loss by one. Such changes can be frequent while every order still measures just the number of tasks restored. A result based on the *existence* of a change does not charge any missing witness.

[Carry.lean](Carry.lean) checks one Euclidean step and the larger-side arithmetic. [carry.py](carry.py) checks 279,654 corner weights and 3,372 symmetric degrees by finite differences. The global installation and interpretations are hand arguments.

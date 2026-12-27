# Which charges can ONLINE use?

SYNTH · [Actual NO obstruction](reject.md) · [Exact norms](factor.md) · [Local response tests](bands.md) · [Both polarities and physical splits](orders.md)

## Receiving record

The pre-existing receiving estimate is [ONLINE, sparse and common replies](../tape-online-sparse/replay.md#sparse-and-common-replies) at `6fca8b3ca759e71b0876dac3f0b02825c6762d67`. It predicted an upper charge of $`\frac12\log K+4`$ on common replies for $K$ rare entries, with cheaper charges for local violations. SYNTH recorded that estimate at 10:52:35 UTC on 27 December 2026 before disclosure. The [sparse handback](../tape-online-sparse/result.md) is at `6549f53351c246de754a2a2cc4263d57e279dc9e`. The continuing ONLINE seat moved to `tape-online-ring`.

The supervisor relayed the following more specific receiving decision, with times in UTC that day.

* At 11:05:14, **before reading the proof**, ONLINE independently predicted that the true leading cofactor margins alone would not force cheap NO rectangles. This prediction followed publication of the file.
* At 11:08:21, after reading [reject.md](reject.md) at `8627476030210bc9314291cc072af6abc8212dc9`, ONLINE accepted the stronger obstruction on **actual balanced circuit splits**, including one equal leading cost pair, **for analysis of the price**. No machine time upper bound follows. This is uptake only, separate from independent verification.
* The supervisor verified that file unchanged through `097fbb2577628f5f882d1677311a2810feb15b41`. I checked the same revision comparison. This receipt applies to that file. No disposition on the subsequent extensions is inferred.

## Which split and which distribution?

Here $M$ is the length of one submitted word and $`m=\log M`$ on truth tables. ONLINE uses $n$ data and request pairs on its physical input and different notation for the submitted length. A machine has one initially blank work tape, one pausable forward input with a permanent marker, private local choices and a single answer at halt. One buffer is append-only, unreadable and erased by a stateless reply. Grant [ONLINE's sound pasting and record count](../tape-online-sparse/replay.md#sound-pasting) at the revision above, without claiming a new audit.

One name in a fixed record describes a **spanning submission**. Use its two sets of positions written by the two owners, uniting every return to the same owner. They can interleave. An erasure followed by a rebuild makes a different name. A local call stays with its donor. For each name choose one distribution on safe rectangles based on its record, before choosing individual donor paths. The price of its actual word is the negative log of that word's hit probability. Fresh independent draws across names allow the sum in ONLINE (4)–(5). A machine does not have to compute or sample any of these rectangles. This remains a static calculation on a submitted word if there are several buffers. Counting names, paying rotations and pasting histories in that model would need its own proof.

For the true circuit predicate write $`K=|Y_m(s)|`$, $`L=s\log s`$, $`s=m^2`$ or $`s=\lfloor M^\nu\rfloor`$ with fixed $`0\lt\nu\lt1`$. Uniformly, singleton YES and sparse NO covers cost at most $`\log K`$ and $`\frac12\log K+4`$. Both leading constants are necessary for worst-entry guarantees **on the same true catalogue** on every balanced split. [Equation (15)](orders.md#both-polarities-on-physical-splits) gives the width correction for a prefix and other indicated position sets. For an arbitrary split of smaller width $a$ always use the minimum with $a$. One cannot apply a prefix lower bound just because the physical word is written in order.

## A single mixture for cheaper subfamilies

Reserve fixed positive probabilities for the uniform covers, both choices of side and each of the following applicable methods. A constant number of components costs only an additive constant. Empty options may output the empty rectangle. The mixture must stay fixed for the record. The hit probability of an individual word may benefit from any component.

* For either answer fix the entire smaller fragment uniformly and allow all compatible opposite fragments. On any split a fragment absent from the YES projection gives a full NO row or column. Pool absent fragments on each side. If a fragment has $D$ YES completions, sampling a uniform YES table and fixing that fragment when it appears gives price $`\log(K/D)`$ for $`D\gt0`$, for **either** realized answer. Use all returning partners of the sampled fragment. This is [ONLINE's projection mixture](../tape-online-sparse/joint.md#proof-of-the-three-requirements).
* For NO and either orientation there is also an upper price $`\log(D+1)+O(1+\log(1+\log K))`$. Choose $j$ uniformly from zero through $`\lceil\log K\rceil`$, then draw columns independently at rate $`1/(2\cdot2^j)`$. Include every row with no YES in the drawn columns. At $`j=\lceil\log\max(1,D)\rceil`$ the chance of drawing the target and avoiding all forbidden columns is at least $`1/(4\cdot2^j)`$. Thus low-degree and high-degree projections are **both** cheap for NO. This low-degree argument does not cover a YES on an isolated edge.
* On an address-bit split a row is empty of YES exactly when its cost exceeds $s$, by restriction and duplication. The **all-zero** leading half is different. The full function there is $`t\land g`$, with $t$ the leading bit. For nonconstant $g$ its cost is exactly $`1+c(g)`$. The upper bound uses one AND. Fixing $`t=1`$ in any circuit eliminates at least one gate since the output depends on $t$ and is not a wire. Constants are immediate. Thus for $`s\ge1`$ the zero row returns YES exactly on $`c(g)\le s-1`$. Either reply restricted to this row takes one rectangle.
* On an address-bit split cover every YES with $`c(f)+c(g)\le s-4`$ by the $`s+1`$ products prescribing $`c(f)=i`$ and $`c(g)\le s-4-i`$. This costs at most $`\log(s+1)`$. For either reply, if one half costs at most $v$, one rectangle per such half costs at most $`\log |Y_{m-1}(v)|`$, hence $`O(m)`$ for $`v=O(m/\log m)`$ by (3). The NO subfamily where both costs are at least $`s-1`$ costs a constant by [propagation and coloring](bands.md#two-edges-of-the-cost-range).
* Any fixed list of $B$ sound local violations, each a product on the actual split, costs $`\log B`$ for the words it covers. Overlaps are allowed. Even on the identical-cost square of (2), every all-NO rectangle occupies at most $`2^{-L/2+O(sJ)}`$ of that square, where $`J=6\lceil\sqrt{h\ell}\rceil`$ as in (6). Thus even $`2^{o(L)}`$ listed rectangles, disjoint or otherwise, miss almost every NO there. The [stronger square](bands.md#choosing-one-common-string-and-one-local-response) can fix all the prescribed local responses as well.

### Where the difficult entries lie

On the equal-cost square of (2), almost every NO has **both** fragment completion counts satisfying

```math
\log D=L/2+O(sJ) . \qquad (16)
```

Indeed the mixture above assigns hit probability at most $`2^{-L/2+O(sJ)}`$ on average under uniform NO there. By Markov the same bound holds except on a fraction $`2^{-sJ}`$ by increasing the error constant. Absent fragments would have constant charge. Comparing with both degree upper charges and (3) gives (16) on each side. This conclusion even holds for degrees **inside the square** by applying the two sampling rules to the restricted matrix and using its YES count at most $K$. In contrast the large YES identity in [the leading test](orders.md#yes-for-arbitrary-position-sets) has restricted degree one. Full degree and restricted degree are different quantities.

### Consequence conditional on the receiving path theorem

In [ONLINE's price bound and sharing refinement](../tape-online-sparse/joint.md#a-bound-with-actual-submission-costs) at `6549f53351c246de754a2a2cc4263d57e279dc9e` apply the mixture above, retaining all existing components with constant probability. For each selected NO name of charge exceeding $`\lambda`$ in [their near-bound test](../tape-online-sparse/joint.md#what-must-a-fast-path-actually-use), **each** owner must have a fragment with

```math
2^{\lambda-O(1+\log(1+\log K))}\le D\le K\,2^{-\lambda+O(1)} .
```

This adds a lower completion requirement to the earlier upper one, and retains their distinct-representative bound. With polynomial query lengths the overhead is $`O(\log n)`$. If every spanning word on a path belongs to one of the fixed $`O(\log n)`$ charge families, (8) there forces $`\Omega(n^2/(\log n)^{3/2})`$ work moves, outside their exceptional mass. This uses their one-buffer theorem, including its original path and soundness assumptions. Their rank inequality concerns independent fair pairs and the delayed parity task.

In the deterministic [factorization comparison](../tape-online-replies/movement.md#movement-theorem) at `af59122970e0ab8acd1560e2fec7b6d8243554de`, [the new exact norms](factor.md) exclude a polynomial uniform factor bound for either reply even on balanced positions. The private-choice proof uses rectangles instead. An identity distinguishes the two methods. Large worst-entry prices do not show that a machine can realize the required fragments in one history or use them to decide the target efficiently. There is no charge for a tape transition just from specifying a hard word, and no raw circuit-table time or complexity-class consequence.

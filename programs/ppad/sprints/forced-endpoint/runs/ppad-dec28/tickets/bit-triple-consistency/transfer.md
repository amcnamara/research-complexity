# Triple consistency suffices

**Theorem.** Fix any shared oracle $O$, including the case with no oracle gates. Suppose a uniform deterministic polynomial time test returns a bit at a proposed member of a printed predicate. For every accepting set of size three exactly one of its members has bit one, and all descriptions of that set at the same arity have the same picked member. We use no conditions on the bits at any other size. Then a uniform polynomial time computation with the same oracle assigns a score in $`\{-1,0,1\}`$ to each actual member. The scores sum to one both at size one and at size three.

On the complete list of genuine common pairs this gives **at most three passing tags per pair on every input**, with one distinguished old copy. The claim is a conditional transfer on ordinary circuits as well as a statement for every shared oracle with the stated test. In particular, the [separation with independent choices across codes](https://github.com/amcnamara/research-complexity/blob/71b65a854ff34f9147bac7cc334655149b933218/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-small-tags/separation.md) cannot be maintained by allowing independent choices only off triples.

## Replacing the off-size bits

Use the discoveries in [the two-probe construction](probes.md). These depend only on the input and a given word. In particular if a neighbour is found we can run its experiments on the original input. For a triple $`W=\{x,y,z\}`$ the symbols $`a_x,p_{xy},q_{xy}`$ always refer to exact triples of words of width $m+1$. The conclusions we use are

```math
\begin{aligned}
a_x+a_y+a_z&=1,\\[0pt]
p_{xy}+q_{yx}&=1\quad\text{for every ordered pair of distinct members},\\[0pt]
x\text{ discovers nobody}&\ \Longrightarrow\ p_{xy}=p_{xz}=a_x,\quad q_{xy}=q_{xz}.
\end{aligned}
```

A directed edge $`x\to z`$ means a direct discovery. A word discovering nobody will be called silent. The last line applies only to a silent word. In particular a single discovery does not automatically identify which of the three comparisons changed.

Assign two auxiliary bits $`b_x,d_x`$ as follows for the proof. If some other member $y$ was **not** directly discovered, take $`b_x=p_{xy}`$ and $`d_x=q_{xy}`$. When neither was discovered these values are independent of the choice. If both were discovered, either companion's values suffice. Put $`h_x=b_x+d_x`$. This gives the two conditions

```math
\begin{aligned}
x\text{ silent}&\ \Longrightarrow\ b_x=a_x,\\[0pt]
x,y\text{ have no direct edge either way}&\ \Longrightarrow\ b_x+d_y=b_y+d_x=1.
\end{aligned}
\qquad (2)
```

These are exactly the conditions for the [previous signed calculation](https://github.com/amcnamara/research-complexity/blob/63a628c70a2191dfb0e2fe5401892b8008969d59/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extensional-tags/transfer.md). The meanings of the auxiliary bits have changed. No answer from a singleton or doubleton supplies a reference value.

### Computing only the bits that are used

For a given word $x$, take $`R_x`$ to be $x$ together with all words reached by one or two edges. At size three this is the whole reachable set. A word with three reachable words is called full. Give each word a preliminary score.

* If silent, give it one. No auxiliary bit is requested.
* If full, give it zero for now.
* If $`R_x=\{x,z\}`$ with both directions present, give it zero.
* In the remaining two-word case $x$ discovers $z$ and $z$ is silent. Use the table below.

| Bits $`(b_z,d_z)`$ | Preliminary score at $x$ |
|---|---:|
| $(0,0)$ | $`h_x-1`$ |
| $(0,1)$ | $`1-2a_x`$ |
| $(1,0)$ | $0$ |
| $(1,1)$ | $`1-h_x`$ |

In the last case the third word $y$ may be completely unknown to $x$. This is the important implementation issue. To obtain $`p_{xy}`$ include $`x_0`$ and both copies of every original member other than the two known words $x,z$. Read at $`x_0`$. For $`q_{xy}`$ include both copies of $x$ and the zero copy of every member other than $x,z$. Read the OR at the two copies of $x$. Both predicates have exactly three members at the promised triple. Their responses supply $`h_x`$. For the silent $z$ take $`b_z=a_z`$ and $`d_z=q_{zx}=1-p_{xz}`$ using the **known** companion $x$. The last query is on the explicit set $`\{z_0,z_1,x_0\}`$. The ordinary predicate with all zero copies supplies $`a_z`$ and $`a_x`$. These computations use genuine projections throughout. The extra copies in these test predicates are input wires and Boolean tests, never passing tags.

[Apply.lean](Apply.lean) imports the [pinned balance proof](https://github.com/amcnamara/research-complexity/blob/63a628c70a2191dfb0e2fe5401892b8008969d59/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extensional-tags/Balance.lean). It verifies the assignment from undiscovered sides, both identities in (2), the substitution of a known companion at a silent word, and the final sum. The two possible companions at each vertex are locally numbered in word order. The proof chooses the first if undiscovered, otherwise the second. No step requires computing the position of the unknown word.

## Why the sum is one

On a singleton every address other than the given member fails the original predicate. It therefore receives one.

On a triple without a full observer the graph is especially small. Outdegree cannot exceed one and no directed path can visit three different vertices. Three silent words are impossible. Indeed (2) would force all three $b$ bits equal by comparison with the third $d$ bit, hence all three $a$ bits equal. Two opposite edges give two zeroes and a separate one. The remaining possibilities are as follows.

* If $x,y$ both point just to $z$, then $`h_x+h_y=2`$ and $`a_x+a_y=1-b_z`$. Each row of the table now gives opposite scores or two zeroes at $x,y$. The silent target contributes one.
* If just $x$ points to $z$, then $y$ has no edges to either word. Equation (2) gives $`b_x=b_z`$, $`d_x=d_z`$ and $`b_y=1-d_z`$. Thus $`a_x=d_z-b_z`$. Row $(1,0)$ is impossible and each other row gives $-1$. The two silent words contribute a total of two.

If any observer is full, it can evaluate the same direct experiments at all three vertices. The least full observer in word order takes one minus the sum of the preliminary scores, while every other observer keeps its preliminary score. This adjustment is local to a word that knows the entire triple. The preliminary sum lies between zero and two. Only partial observers contribute, and a partial observer cannot reach a full one. A single partial observer must therefore be silent. Two partial observers can be silent, form a mutual pair or have just one edge and thus one table entry in addition to one. With three full observers the preliminary sum is zero. The adjusted score is always in $[-1,1]$.

## All input sizes and the uniform cost

Use fixed tie breaking, keep only rechecked discoveries and retain at most two direct neighbours at each word. Compute the starting word's row and those of its neighbours. If the reachable set has more than three words, return zero. If it has size three, observe any remaining member and check closure under the retained edges. On failure return zero. Otherwise use the full-observer calculation inside those three and clamp the residual to $[-1,1]$. Smaller views use the preliminary rule. At most three direct observations are made. All responses to arbitrary auxiliary descriptions can affect the result off promise, but every reported score remains bounded. There is no recursive call to the final tag test and no need to decide the promise.

With $`m\ge1`$, the elementary procedure uses at most

```math
3\big(8m(2m-1)+6\big)
```

pick-bit calls per tag. For each observed member allow one ordinary pick and, when computing its table entry, two probes for $q$, one for $p$ and one for the explicit comparison at its silent neighbour. The displayed bound has room for a further call. It also makes at most $18m$ proposed-neighbour checks in addition to the given-word test. At $m=0$ the only potential member is handled without probes. The [batched version](batch.md) reduces pick-bit calls to $O(m+1)$ with polynomial preprocessing and a larger constant.

In the [printed graph model](https://github.com/amcnamara/research-complexity/blob/83a856aaffdab7ce7c8d88ea47cf025d5470f572/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-free-tags/printed.md) evaluate the two nonzero vertex tests, both mutuality tests on each side and label equality on the concatenated assignment. Accept just the genuine common pairs, keeping the original sign and label as data. This costs a constant number of copies of the maps and linearly many additional gates in the port widths. If the original cost in gates, port bits and references including all oracle wires is $G$, allow $`O(G\log(G+2))`$ bits for the new predicate. Internal wires are evaluated deterministically. Let $L$ include the lengths of the original description and the newly printed predicate, together with the assignment arity. One initial deterministic pass with direct copying, renumbering gates and scanning the description for references costs at most $`O(L^2)`$ bit steps. The verifier can repeat this setup on every invocation. Testing the proposed pair and obtaining its sign and label by circuit evaluation also fits this bound, including writing the input wires of each oracle gate.

With indexed wires, the elementary predicates fit in $`B=K(L+m+1)\lceil\log_2(L+m+2)\rceil`$ bits with a fixed sufficiently large $K$. This includes the proposed word, masks, copy logic, exclusions and any renumbering. For a nondecreasing uniform pick-test clock $T$ including setup and every oracle read and write, a conservative time bound per tag after the initial printing is

```math
O\big((m+1)^2(B^2+T(B))\big).
```

This allows straightforward copying, circuit evaluation, prefix bookkeeping and rechecking the decoded words. All calls, including failed trials and auxiliary predicates, use the same $O$. For the [square-padded implementation](https://github.com/amcnamara/research-complexity/blob/71b65a854ff34f9147bac7cc334655149b933218/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-small-tags/coupling.md), a code length $d$ including unary evaluation clock polynomial in $B$ gives a single pick address of length $`(d+2)^2`$. Writing it is charged to $T$. Agreement is a property of the answers, with no test of logical equality.

Use two bits to name a slot, rejecting the unused code and any noncanonical length. Above an invalid pair accept no tag. For a genuine pair of sign $u$ with score $s$, retain $u$ in slot zero. Use $`\lvert s-u\rvert`$ additional slots with the sign of the difference, none for zero difference. All report that pair's verified common label. This uses just three canonical slots, including the retained copy, **before cancellation**, even on dense predicates with both labels. A negative unique pair needs three with retention and unit signs. The [earlier explicit examples](https://github.com/amcnamara/research-complexity/blob/83a856aaffdab7ce7c8d88ea47cf025d5470f572/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-free-tags/three.md) realize it on either label. On disjoint inputs there is no pair to tag and on mixed inputs the net is unconstrained. No claim of routing these slots as graph endpoints is needed.

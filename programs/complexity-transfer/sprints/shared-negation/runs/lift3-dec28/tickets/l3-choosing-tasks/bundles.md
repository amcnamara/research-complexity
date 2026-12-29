# A task may combine many pieces

**Candidate for reuse.** A common period can lose all information in one step. Replacing it by different periods and adding a fourth count extends [the single circuit obstruction](diffuse.md) to the following regroupings. The new circuit is fixed before any of the choices below. It uses $k=\ell-L+O(1)$ NOTs, has size $o(P^8)$ and works on both full closures.

Use the [same experiment](middle.md#experiment), with $m=\Omega(P/\ell)$ fresh tasks. Allow a partition of any available direct pieces into disjoint nonempty bundles. One fresh task can operate the pieces of its bundle jointly. Require simultaneous top, every successful setting successful in every piece, and one simultaneous single-choice success in that bundle. For example a conjunction of direct tasks is hard by fixing all but one at top. It suffices to keep just all joint successes and failures in one piece with others successful. Such trials still use positive wires and the [common stem](../../reports/2026-12-29-003129-core.md). Other pieces may be frozen at arbitrary successes.

For every fixed $\delta\gt0$, allow all but at most $P^{1-\delta}$ tasks to contain up to $\lfloor\ell^{1/4}\rfloor$ pieces each, with no bound on the individual size or total mass of the exceptions beyond fitting in the host. The intersection over restoration orders misses a matching of size $\Omega(\sqrt\ell)$ even under adaptive ties. The same circuit works for every such fixed $\delta$. A more general criterion below only counts different types of medium moves.

## Why change the circuit

Take equal standard pieces with their chosen roots in the [period-eight groups](steer.md). Within each group bundle the pieces eight at a time. Fix at most seven leftovers per group at a single-choice success. This still leaves $\Theta(P/\ell)$ tasks. All marker counts are constant modulo eight along every minimizing traversal, including with exterior padding.

To get common witnesses use the freedom of exterior assignments. Use the original stem, pin unused sockets to zero, and have no marked exterior owner. Then all three counts are zero on the traversals. Each allowed guess is within $W$ of zero, so a single fixed index is active, and the six inserted bits are constants or copies of that bit of the prefix. For equal-order standard pieces, raw scores change by $O(\ell)$ per bundle, including the broadcasts. Thus $a$ in [the physical implementation](diffuse.md#the-word) has bounded jumps and linear span in its own binary range. Apply [the bucket argument](../l3-common-contacts/move.md#a-sufficient-condition-with-sharp-local-density) on those digits. In the free cube discard the copied position as well as the six extra gates. The witnesses can keep the copied bit fixed if free, and otherwise that bit is already constant within the chosen cube on each order. This leaves all but a bounded number of gates with common witnesses for the original period-eight circuit. It explains the need to test bundling separately.

## Four counts on the same markers

Replace the [three measurements](steer.md#fixed-measurements) as follows. Put

```math
 D=\lceil 2^{\sqrt\ell}\rceil,\quad K=\lfloor\ell^{1/4}\rfloor,\quad
 S=\lceil D^{1/3}\rceil,\quad s=\lfloor(\log_2 D)/6\rfloor.
```

Distribute the owners in fixed order among $D$ groups as evenly as possible. For each group choose a distinct prime $p$ in $[D,D^2]$. There are enough for large $D$. Indeed every prime dividing the central binomial coefficient of order $2n$ occurs with exponent at most $\lfloor\log_p(2n)\rfloor$ by counting carries in the factorial formula. Thus $(2n)^{\pi(2n)}\ge 4^n/(2n+1)$. Take $n=\lfloor D^2/2\rfloor$ and discard primes below $D$.

Map each residue modulo its prime to four bits, mapping zero to zero. Choose the table so that for **every** shift $d$ and **every** bit vector $c$ some residue $r$ gives $c$ at both $r$ and $r+d$. To see existence, label nonzero residues independently uniformly. For $d\ne0$ successive steps by $d$ give a cycle, so take $\lfloor(p-1)/2\rfloor$ disjoint adjacent pairs avoiding zero. Failure on one vector has probability at most $(1-1/256)^{\lfloor(p-1)/2\rfloor}$. Sum over all vectors and nonzero shifts. Shift zero follows as well. Fix good tables once for the host, with no randomness in the decision.

The four sums $F_j$ are the sums of the respective bits on the current group counts reduced at their primes. Keep [the same score and marker tests](diffuse.md#a-marker-that-has-to-change). Replace six by ten inserted digits, using five classes on the same $I$. Set

```math
 g=\lfloor\ell/2048\rfloor,\qquad w=1536g,\qquad
 k=\lceil\log_2(1+\lfloor P/g\rfloor)\rceil,\qquad W=w2^s.
```

Now $w\lt\ell$ and $1+\lfloor N/w\rfloor\le2^{k-10}$. Test all four sums with the same $\pm$ tests as in [the word construction](diffuse.md#the-word). Use the same code and bitwise OR. For each guess select the first index supported by at least two coordinates within $4W$ of their centres, or none if there is no such index. The order among indices is fixed in advance.

The same monotonicity holds because each table bit starts at zero and changes by at most one per unit step. The same binary tree and identity block work with ten inserted inputs and ten actual outputs everywhere, prefix length $N-wa+\sum_{j=1}^{10}\overline H_j$ and total enabled weight $N+10+(R\bmod w)$. The number of prefix and guess combinations is $O(2^k(D+1)^4)=P^{1+o(1)}$ at most. The same price $P^4 2^{2w+O(\sqrt\ell)}+O(P^3)$ suffices. For any fixed degree $\alpha\gt4$ reduce the coefficient of $\ell$ in $g$ to any positive constant at most $1/2048$ and strictly below $(\alpha-4)/3072$.

Every minimizer again gives a single choice everywhere in the fresh bundle. The alternative multiple choice costs more than $w$ in the score. All additional marker bits are one-sided relative to simultaneous single choices. Thus all four pairs of signed scores are nondecreasing in that comparison. Every tie yields the same marker changes and score. An entire bundle decreases the counts by its fixed vector of root multiplicities, called its **type**.

## Control by repeated types

Allow a list of at most $P^{1-\delta}$ stages for the moves other than controls. Each stage can be either an arbitrary single move or an arbitrarily long sequence of a single type supported on at most $W$ groups. We may adjust $\delta$ to a smaller positive constant in counting stages. The initial claim implies this criterion since types with total multiplicity at most $K$ number at most $(D+1)^K=P^{o(1)}$. Removing controls from a stage preserves its eligibility.

First find $S$ types of total multiplicity at most $K$, with pairwise disjoint group supports, each occurring at least $P^{1-\eta}$ times on moves of score decrease at most $P^{1/3}$, where $0\lt\eta\lt\min(1,\delta)/2$. Indeed the total multiplicity is at most $P/\ell$ by disjoint owner sets, and total score decrease at most $N$. So only $o(m)$ moves fail either smallness test. Infrequent small types cost at most $(D+1)^K P^{1-\eta}=o(m)$ moves. Greedy selection forbids at most $SK\lceil P/D\rceil=o(m)$ moves by meeting the groups already selected. Reserve all the qualifying occurrences of the selected types as controls.

Let $B$ be the number of groups on the reserve supports. Then $S\le B\le KS$. For a fixed sum $h$ over groups outside the reserve, the four coordinates can vary independently in $h+[0,B]^4$. Indeed any prescribed residue vector on the support of a control type can be set with fewer than

```math
                 (D^2)^K=P^{o(1)}
```

repetitions of that type, in either direction. Each multiplicity there is positive and less than the respective prime. Solve the required change modulo each prime and use the Chinese remainder theorem. Any intermediate count deviates in each coordinate sum by at most $K$ from the start of that update, as only those groups move.

Consequently a single axis can be reset to any value in its range, preserving the other three at completed updates. Choose prescribed bits to vary it monotonically at completed updates if required. One full sweep uses at most one update per type. A sweep may also set exact residues compatible with the four present bit patterns.

## Centres avoiding a translated conflict

Let $`r=2|I|`$. Place two centres per index in any fixed order on the following periodic list with $0\le j\lt r$ and $Q=32W$.

```math
           C_j=Q(2r^2 j+j^2),\qquad T=8Qr^3 .
```

Use all translates by $T$. The spacing is at least $Q$. All ordered differences of distinct positions are distinct modulo $T$. Positive differences are smaller than $T/2$. Their quotients on division by $2r^2Q$ recover the difference of indices, then the remainder recovers their sum. Negatives fill the other half. In particular the differences are spaced by at least $Q$ on that circle.

For any translation $d$, and any target $i$, one of its two centres stays farther than $8W$ from every **other index** after translation by $d$. Otherwise two different ordered differences are within $8W$ of $d$ modulo $T$. We have $T=o(S)$, so either kind of centre is available in any coordinate interval of length $B$.

At each endpoint record all indices having two coordinates within $8W$. There are at most two such indices at an endpoint. For a fixed target use the [entry and reverse exit procedure](steer.md#reserve-and-routes) on four axes. Silence one axis at a time by moving to distance $9W$ from its nearest centre when initially within $8W$, choosing the side with room. The variation at completed updates is monotone on that axis. Transient error is at most $K\le W$ and the guess error at most $W$. No different centre enters range and no initially distant axis can produce activity while held. Then move the silent axes one at a time to target centres. Only the target can be supported now, since the moving axis alone cannot select an index. At entry or exit only the target and the corresponding recorded indices can be selected. Each end requires $P^{o(1)}$ small moves.

## Passing an unrestricted move

Start each stage with four coordinates exactly at target centres. For a repeated type of support at most $W$, every point of the stage stays within $W$ of these centres. Recenter one axis at a time afterwards. The other three stay within $W+K$ before the guess error. Thus throughout, with any allowed error, at least two support the target and at most one can support a different index.

For an unrestricted single move let $d$ denote the vector of shifts of the **nonreserve** sums. It is known independently of the control moves. The shifts of the individual reserve residues are also prescribed.

1. Set coordinates one and two to target centres that avoid translated conflicts under their shifts $d_j$. Coordinates three and four remain centred up to the transient error.
2. Set coordinates three and four to values that become target centres under $d_j$ and avoid other indices **before** translation. Apply the difference property backwards from the translated box. The first two are now the protected pair.
3. Keeping the achieved labels, set the exact residue on each reserve group so its label will be unchanged by the prescribed shift on that group. This uses the table property. Do one type at a time.
4. Execute the single move. The measured shift is exactly $d$. Coordinates three and four now support the target. The first two avoid all wrong indices.
5. Recenter first one and two, then three and four.

During any single-axis adjustment two held axes are at target centres and the remaining held axis stays clear of wrong centres. This applies also to the sweep in step three with the first two protected. The slack $8W$ covers $K$ of temporary motion and $W$ of measurement error. Thus no wrong index can gather two supporters and the target is always selected throughout this stage, even with arbitrary movement outside the reserve.

## Closing the permutation

After all stages the nonreserve sums are final. Recenter to the target centres prescribed by the reverse route, then set the exact patterns and residues it needs. All these operations preserve activation by holding at least two centred axes. Every control type has spent at most a constant number of updates per stage plus a constant at the ends. Its total cost including the reverse route is $O((1+P^{1-\delta})(D^2)^K)$, below the supply. By agreement of residues, leftover moves of each control type have count divisible by the product of its primes. Spend them by type in complete turns. Intermediate deviations are at most $K$. Follow the reverse route backwards. This consumes every move exactly once. The planning can be done in residues before assigning the available copies of the controls.

Remove the at most four classes of recorded endpoint indices. Target any index of a remaining class. Each end interval has score length $P^{1/3+o(1)}$. Thus the same [carry and opposite-end exclusions](diffuse.md#orders-eliminating-a-rectangle) remove at most two further indices. Every remaining target excludes every pair from it to a suffix bit on its own order, even pooling ties. This gives $\Omega(\ell)$ rows and $s=\Theta(\sqrt\ell)$ columns in a missing rectangle. In particular thinning the pieces followed by **any bounded regrouping** cannot restore the common set. The stated stage budget still matters. Arbitrary disjoint wire maps need not provide either these types or this budget.

## Checks

[Bundles.lean](Bundles.lean) proves existence of the simultaneous update with the product bound, cancellation for leftover moves at each modulus and the error estimate. [bundles.py](bundles.py) checks 11,650 settings of two-group types, 196,624 colour and shift pairs, 1,664 translations and 400 unrestricted crossings with 3,200 protected changes. It uses a smaller explicit difference set for the test of the four-axis rule. The existence, counting, asymptotic and physical implementation arguments are by hand.

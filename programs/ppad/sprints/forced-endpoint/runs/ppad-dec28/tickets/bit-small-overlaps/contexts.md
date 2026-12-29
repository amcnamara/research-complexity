# What the shared gates must remember under conditioning

Use the [pinned independent-set test](proof.md#lower-bound-after-any-redesign) and [conditioning conventions](conversion.md#circuit-and-states). A residual is compared by its value on **every** assignment of the $n$ named data positions. In particular it ignores which states were ever reached on accepting inputs. The conclusions concern exact conditioning of the circuit. A raw gate in the original circuit outputs just one bit and need not materialize any table of residuals.

## Where the exponential number occurs

For any allowed choices in the expansion let $`R_g`$ be the number of different functions on entry to physical gate $g$, over all ways of reaching it. For some absolute $`\gamma\gt0`$, [the semantic lower bound](proof.md#lower-bound-after-any-redesign) and [the two mergings](conversion.md#counting-the-actual-residual-functions) imply

```math
 2^{\gamma n}\le 5 M,\qquad
 2^{\gamma n}\le 5(2^{h+1}-1)R
 \le 5(2^{h+1}-1)L\max_g R_g.
 \qquad (5)
```

Thus charging once per physical gate is valid for the original circuit and generally insufficient for this conversion. The first inequality allows merging across **all** states by exact functional equivalence. In the second one pays for at most $`2^{h+1}-1`$ local states after each representative entry. The two bounds are separate applications of the conversion. They do not require a relation between the quantities $M$ and $`2^h R`$ for an arbitrary expansion.

With $`h=o(n)`$ and $`L=2^{o(n)}`$, a single physical gate has $`2^{\Omega(n)}`$ different entry functions. If each gate had only $`2^{o(n)}`$ possible sets of pinned positions, some gate would already require exponentially many values of its context at **one fixed set**. Without that hypothesis the bound counts changes of set as well as changes of value. For example pinning arbitrary subsets of the variables of an AND to one gives different conjunctions on all remaining subsets, even though at a fixed subset there are at most two residual functions.

## Many consecutive physical gates

For binary fan-in the cost occurs at many gates along one physical path. Let $`T\ge1`$. Mark a physical gate if $`R_g\le T`$. The root is marked and every literal is marked for $`T\ge3`$. Let $r$ be the largest number of consecutive unmarked physical gates on a path in the expansion, ignoring steps that stay at the same physical gate to add a pin. Then

```math
 2^{\gamma n}\le 5LT\,2^{(h+1)(r+1)+1}.
 \qquad (6)
```

For each marked gate and each **different entry function** there, select one occurrence realizing it. Starting at the representative, unfold exactly its local choices and continue through unmarked gates until the next marked entries or termination. Redirect each stopped entry to its representative. These links descend in the original acyclic graph. Every replacement preserves the full function, including the essential sets used in all surrounding disjoint products. There are at most $`LT`$ starts. Each resulting piece passes through at most $`r+1`$ original gates before a stop, counting its start and excluding the next marked entry. At each it has at most $h$ binary splits and one binary descent. A tree of that depth has fewer than $`2^{(h+1)(r+1)+1}`$ state occurrences, each costing at most five nodes. Apply the semantic lower bound to the resulting zero-overlap circuit. Occurrences here give an **upper** estimate of the price of expanding a bounded piece. No lower bound is obtained by assuming a charge per route through the original circuit.

In particular set $`T=2^{\gamma n/4}`$ and assume $`h=o(n)`$, $`L=2^{o(n)}`$. There is one path with $`\Omega(n/(h+1))`$ consecutive distinct gates each having more than $T$ different entry functions. This works even if pins are dropped whenever allowed. The count at each gate ranges over *all* its incoming contexts. The path itself visits each gate only once. With unrestricted OR fan-in, (6) applies after binarization and counts the added OR gates too. For the next estimate there is no need to binarize.

## When no sites are forgotten

Suppose all previously set bits are retained throughout every descendant state. Keep the same marking rule. Let $b$ be the largest number of **new** positions pinned on a segment starting at a marked entry and ending just before the next marked entry or at termination. Even with unrestricted OR fan-in,

```math
 2^{\gamma n}\le 5L^2T V(n,b).
 \qquad (7)
```

Use the same representative pieces as in (6). Inside a piece the starting assignment is fixed. Every further state is specified for purposes of computing its function by the physical gate and at most $b$ additions to that fixed assignment. For any gate and same assignment the meanings agree. Keeping one local instruction per such pair is sound, for instance by choosing minimum remaining height within the piece as in the [conversion](conversion.md#counting-the-actual-residual-functions). The leaves at stopped entries reference the next pieces. Descent along physical wires precludes a cycle between pieces, and locally each split increases the number of pins. There are at most $`L V(n,b)`$ states per start. This proves (7).

At the same exponential threshold $T$ and subexponential size, $`b=\Omega(n)`$. If $`h=o(n)`$, after subtracting the at most $h$ new sites set at the starting gate, the intervening unmarked ANDs together introduce linearly many fresh sites. In particular there are $`\Omega(n/h)`$ such ANDs on one segment for $`h\ge1`$. If a policy forgets inherited bits, a small count of additions alone no longer describes the state within a piece. Equation (6) does not use that assumption.

## Projection and extra physical inputs

The arguments apply after any constants are pinned in the original circuit. They also test conditioning started **before** the print restriction. In that case project the whole expansion to the promised slice. At a split on a constant keep only its prescribed child. All reachable assignments to the fixed positions are then consistent with the restriction. Each remaining state is the projected original gate with its retained data pins, since overriding a fixed position with the same value has no effect. A previously disjoint product stays disjoint. A surviving data split may be redundant after projection, but remains a valid Shannon split and its number per gate is bounded by the original $h$. Equations (5) and (6) still follow for the projected functions. The bound in (7) counts only new data pins, under its retention hypothesis. Conversely, a fresh conditioning run after restriction can exploit all the smaller essential sets as in (2) of [the main proof](proof.md#lower-bound-after-any-redesign).

If extra copies of $d$ different data bits are supplied as **separate positions**, pin those sites and their copies consistently in all $`2^d`$ ways. For each assignment the conditioned circuit on the remaining sites has no larger $h$, $A$ or $W$. Apply the conversion to it and combine the results using disjoint conjunction with each pin pattern on the original $d$ positions and an OR. Thus for $`B_*`$ the largest simultaneous number of pins in those conversions,

```math
 2^{\gamma n}\le O\!\left(2^d(L V(n,B_*)+d+1)\right).
```

At $`d=o(n)`$ the same linear tradeoff survives. The count $d$ prices distinct duplicated sites irrespective of how many times each was copied, also for complemented copies. For a duplicate record only the varying positions contribute to $d$. In the other direction a second bank of all data positions permits two path tests on separate copies with a disjoint final AND, as in the [parent's duplication test](https://github.com/amcnamara/research-complexity/blob/ea3c0f8e56da0dfd10b51af12104b95e97b1bda4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-partitions/proof.md#exactly-what-overlap-buys). No printed copies are present on the original face.

## A small shared-gate control

Take $`Q=\bigwedge_{j=1}^k(\neg u_j\lor\neg v_j)`$ on disjoint pairs. Add a succession of $k$ wrappers, each replacing the previous output $F$ by

```math
 (u_j\land F)\lor(\neg u_j\land F)
```

with two references to that same $F$. All wrappers are identities. Expanding them literally by (1) of the [conversion](conversion.md#circuit-and-states), following consistent branches and descending even under the identity, gives all $`2^k`$ settings at the **same physical** $Q$. Before the next split its site is still essential, since its untouched pair can become the sole violation. The resulting functions are the distinct conjunctions of $`\neg v_j`$ over the chosen ones of $u$. All these visits are consistent with taking the $v$ bits zero. Yet deleting the wrappers leaves a linear circuit of zero overlap. This shows why the illustrative circuit alone proves no price under redesign. Equations (5) to (7) use the independent lower bound on the **function** in addition to the conversion.

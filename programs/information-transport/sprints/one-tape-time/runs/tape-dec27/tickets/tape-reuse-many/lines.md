# Repeated motion from affine lines

**Candidate for the reuse obligation.** With the [packing, exact decision and machine model](base.md#model-and-shared-packing), let

```math
q=2^{\lfloor(\log m)/2\rfloor},\qquad r=q^2,\qquad b+rm\le N.
```

Here $`q^2=m`$ or $`m/2`$. The length condition holds eventually, for example for $`S=n^2`$ or $`S=\lfloor N^\mu\rfloor`$ with any fixed $`0\lt\mu\lt1/2`$. Use the following $`r`$ orders. For every fixed $`X`$ and every valid free preparation before reading any of the $`r`$ slots, except on at most $`2^{-\lfloor m/64\rfloor}`$ of the uniform seeds, **one accepted run** requires

```math
T=\Omega_M(m^{5/2}/\log m),\qquad
\frac{T}{m^2+rm}=\Omega_M(\sqrt m/\log m).
\qquad (7)
```

This counts only work-head moves from the suffix cut through the final answer. The ratio diverges even when the prefix contains almost all the input positions. No later cut has a common entry requirement.

## One inexpensive address map

Use any fixed polynomial basis for the field of $`q`$ elements. The standard existence of a finite field of each prime-power size suffices. Pair the two components in high then low bits. Slot $`j=(a,s)`$ reads at physical offset $`(v,y)`$ the seed coordinate

```math
(v+s+ay,y)
```

on the first $`q^2`$ offsets, with field arithmetic. Copy any remaining tail in place. This is an involution in characteristic two. The first slot is identity. Images of $`(0,0)`$ and $`(0,1)`$ distinguish all orders. The high slot bits can be read directly since $`r`$ is a power of two and the final $`rm`$ positions are aligned. Polynomial multiplication followed by reduction modulo a fixed irreducible polynomial uses $`O((\log m)^2)`$ Boolean gates, by summing coefficient products and applying a fixed binary linear reduction. Include the tail test and selection. With [the two banks](base.md#model-and-shared-packing), this keeps all samples inside $`Y`$ using one routed lookup at the very same $`S`$.

In each slot take the $`q`$ consecutive chunks with $`v`$ fixed and $`y`$ varying in address order. There are $`B=q^3`$ chunks. Each line

```math
L_{a,z}=\{(z+ay,y):y\in\mathbb F_q\}
```

occurs as a whole ordered chunk exactly $`q`$ times, once for every $`s`$ with $`v=z+s`$. Thus even the joint entropy of some **pairs** of chunks is only the entropy of one chunk.

## Every sufficiently large selection covers many seed bits

For any set $`A`$ of $`d\le q^2/4`$ grid points write $`f_{a,z}=|A\cap L_{a,z}|`$. There are $`q^2`$ line types. Each point occurs on $`q`$ of them. Two distinct points determine at most one such line, by subtraction when their second components are different. Therefore

```math
\sum_{a,z} f_{a,z}=qd,\qquad
\sum_{a,z} f_{a,z}^2\le qd+d(d-1),\qquad
\sum_{a,z}(f_{a,z}-d/q)^2\le qd .
```

A line contained in $`A`$ contributes at least $`(3q/4)^2`$ to the last sum. At most $`4q/9`$ line types fit, hence at most $`4q^2/9`$ physical chunks fit, including all repetitions. With

```math
K=q^2/2,\qquad h=m/8\le q^2/4 ,
```

every $`K`$ chunks therefore cover at least $`h`$ coordinates. They can be selected after seeing the entire head trajectory. Since $`B/K=2q`$, the [group bound (2)](groups.md#from-chunks-to-visits-on-one-execution) yields (7). This proof charges neither a presumed representation nor an output at a slot boundary.

**Guesses.** The same post-prefix conclusion applies to every accepting continuation from one sound entry outside the seed exception. If a local nondeterministic machine can choose its entry by guessing before this cut, apply the blank-start version with all moves paid. For each fixed $`X`$ and outside the same size of exception this gives $`\Omega_M(m^{5/2}/n)`$ on **every** accepting path. Even $`\sqrt m/n`$ grows since $`S\ge n^2`$ and $`m=\Theta(S\log S)`$. The machine can use all of its later computation to check the guesses. Free suffix-dependent guesses would instead permit one prewritten expected suffix per seed and a single scan for equality, with a separate sound fallback on the rest of the YES set.

## Controls

* Identity, reversals and any fixed number of known layouts with a simple periodic schedule admit a different operation. For the concrete control use the identity first and a fixed cycle from identity, reversal and the five-port order afterwards. Store $`U`$ on one track, then build each other prescribed layout once on a separate track. Compare each later slot by a single scan and return. The total is $`O(m^2+rm)`$ on the samples. This already covers repeating a hard pair in alternation arbitrarily often.
* For the five-port order use the [row and column rotations](../tape-reuse-order/order.md) at `7537ff71260e96a50c3e106df94b4b73373e31ee`. Let $`k=\lfloor\sqrt{m/5}\rfloor`$. Use the free preparation to mark the $`k`$ by $`k`$ bundles once and mark the selected row or one position per row in a selected column. A unit rotation of one selected port takes $`O(m)`$ moves, with one bit of carry and a return sweep. For line number $`i`$ use $`2i`$ and $`2i+1`$ unit rotations on the respective ports. Unary tallies and updating line flags fit a constant number of sweeps per rotation or per line. There are $`O(k^2)=O(m)`$ unit rotations in all. Identity and reversal need only opposite traversals. This implementation gives the stated bound without an indexed retrieval subroutine.
* Keep a copy of the prefix and the parameters under the free preparation. At a mismatch, the number of completed slots and the cursor in the current slot can be recovered from traversal flags and a slot tally. For $`r=q^2\le m`$ a unary slot tally costs at most one extra sweep per slot. Previously matched bits can be regenerated from $`U`$ and the schedule. Save the offending bit and the rest of the input, and invoke any exact decider on the reconstructed table with unrestricted fallback cost. If all comparisons succeed, the packing proves YES. Thus these controls preserve exactness even for unequal small-circuit pairs. There is no asserted cheap rejection test for the whole problem.
* A free answer table indexed by the prefix and the growing suffix can update a pointer at each advance and answer once at the end. It has no local work-head implementation supplied by that description.

## Verification

Run `python3 -B check.py` here. It checks the field permutations and multiplicities through $`q=32`$. The variance and containment checks cover every point subset at $`q=2,4`$ and 768 sets per larger size, including unions of whole lines. It also checks 118,098 walk, shift and group-size cases, of which 5,153 have a simultaneous mark and crossing and 6,455 have interleaved groups. There are pauses and post-input moves. The actual donor replay, asymptotics, field argument and address bound are hand proofs.

Run [Groups.lean](Groups.lean) under the repository toolchain. The theorems `ManyOrders.product_charge` and `ManyOrders.motion` verify the product arithmetic and [inequality (6)](groups.md#charging-the-distinct-coordinates-again) over natural numbers. Both report only `propext` and `Quot.sound`. They assume the per-group size inequalities, encoded length bound, reference product bound, shift bound, chunk accounting and small overhead. They do not formalize their machine or probability premises.

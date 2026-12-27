# Guard-zero agreement and the cost of a positive decision

**Candidate transfer for [reuse](../../../../../../OBLIGATIONS.md).** The universal conversion in the ticket is equivalent to a polynomial bound on positive decision size **in the same original parameter**. Both bounds remain open.

Let $`f=H(x,\neg G(x))`$ be increasing on the entire cube with $H,G$ positive. Put $`A=H(x,0)`$, $`B=H(x,1)`$. Count the whole one-NOT circuit in $s$ and each physical binary AND or OR once. Inputs, constants, wires, depth and fan-out are free. Suppose a positive producer of $B$ with $b$ gates has a support-only rule $K$ with $`A\lor J_K=f`$. Here $`J_K`$ is existence of an enabled accepted proof. Let $R$ be the sum of the accepting rectangle counts for all its physical one-hole matrices, including leaves. Write $`u=s+b+R+1`$.

The following statements are equivalent with fixed polynomials independent of the instance.

1. One can choose a positive producer agreeing with $B$ wherever $`G=0`$ and a support-only language $L$ with $`J_L=f`$ everywhere. Both the gate count and total rectangle count are polynomial in $u$.
2. The minimum positive circuit size $`S_0(f)`$ is polynomial in $u$.

Both allow arbitrary nonuniform redesign on the given inputs. No labels can be added to the proofs to distinguish accepting branches. A positive decision proves 1 from 2 by accepting everything. The converse uses 1 **once on a different instance**, with original parameter at most $`O(u\log^4(u+2))`$. The new coordinates are native to that instance. They are fixed to constants before returning the decision for $f$.

## What forces the converse

The [linear construction](linear.md) adds a bank of $`16t`$ positions over a fixed alphabet, where $t$ is a prime of order $`n+1`$ for $n$ old inputs. It preserves the price of covering positives missed by the zero cofactor up to an additive $`O((n+1)\log^4(n+2))`$, even when that price is optimized in both instances. This follows by transporting the witness forward and [pinning back](prices.md#the-first-price-comes-back-without-loss).

On a pure codeword the new target restricts to $f$. If no such restriction of the redesigned producer computes $f$, each codeword supplies an erroneous positive with a rejected proof. The new guard forces those proofs to use the entire bank. Splicing subproofs at a common physical gate then produces inputs with doubled positions. The colors of the pairs encode the old support. On a prescribed color the splice is a minimal true input, so exactness forces **every** proof of that support to be accepted. Counting the forced entries gives this alternative for every redesign with $g$ gates.

```math
 g\ge S_0(f)\qquad\text{or}\qquad
 \text{one physical node needs at least }2^{191t-2}\text{ rectangles}.
```

In particular the maximum of the two costs dominates $`S_0(f)`$ since $`S_0(f)\le2^n`$. At costs at most $`2^t`$, all but a fraction smaller than $`2^{-t}`$ of the codeword restrictions yield exact decisions on the whole old cube. See [the optimized inequalities (12)–(14)](prices.md). A [first construction](lift.md) with [a separate threshold for each cardinality](extract.md) also proves the polynomial equivalence.

## Decision and remaining question

* The [two assigned controls](prices.md#why-the-controls-pass) have cheap positive decisions. Both pass the new test. In the reversed-guard example the relaxed producer alone can miss positives and the large prime counts allow small rectangle covers. The earlier exact-cofactor obstruction cannot justify a negative answer here.
* On canonical default tables the [extra branch can be made to preserve width and the failed product count](canonical.md). This gives an equivalent third condition in the sprint's single-miss question. No analogous prime hypotheses are used for the general transfer.
* A [conditional calibration](prices.md#a-separate-conditional-calibration) forces exponential covers under a fixed subquadratic cap on the new gates. It leaves the original cover price uncontrolled. The transfer itself uses no sparse lower bound.

The first missing implication is a bound on $`S_0(f)`$ from the **supplied** miss certificate and source alone, or a superpolynomial separation at that price. For unrestricted last-NOT deletion one would also need to control the cost of obtaining the premise if using this route. A distinct test is whether the two weight children of the checked fixed-loss construction admit an exact producer of the lower child with small total covers for misses of the upper child. Measuring that cost would determine whether the conditional cap comparison constrains a conversion priced in $u$.

The [proof dependencies, partial Lean checks and replay](checks.md) distinguish the verified components from the hand arguments. The new equivalences await independent review. Priority is open.

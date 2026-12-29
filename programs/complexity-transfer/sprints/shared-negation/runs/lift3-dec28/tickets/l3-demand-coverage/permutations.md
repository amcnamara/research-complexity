# Sharing wires across different scans

The [selective proof](selective.md) allows free choice of a reader even independently at every cut in one prescribed order. There is also a physical bound when different whole scans choose different permutations. This version uses persistence of a failed **initial** admission. It allows free routing and changing the later reader among a polynomial menu inside a successful scan. It handles count slots shared by many nonconsecutive counts.

## Statement

Use the same matrix, coordinates, parameters $`H,r,a,n`$, and true demands as in [the construction](selective.md#one-matrix-and-two-families-of-signs). Retain the three sets of positions in that order, with a completely arbitrary predetermined permutation inside each set in each scan.

* The first set contains the top units and the early hyperplane columns.
* The next set consists of the $n$ first copies of the $c$ positions.
* The last set contains all other positions, including second copies. Permanently disabled fillers are immaterial.

For a binary word $Z$ of length $n$, enable the first copy where $`Z_j=1`$ and the second copy otherwise. All other mask choices are unchanged. The count, nullity, compulsory terms and both signs are as before for **every** word. Let the initial cut be just before the first copies and a later cut follow each inspection of one of these copies in the chosen scan.

Use polynomially many scans and readers with the same demand and row requirements, with these modifications.

1. Each positive has at least one scan successful at the initial cut and at all its later cuts. It suffices to have success at the initial cut and a fixed positive fraction of the later cuts. An initial reader is fixed per scan. At each required later cut any reader from that scan's polynomial menu may supply the lifts. Its choice can use the entire mask. At every success require the same $H$ bound and the same individual lifts of the block terms and unprimed future choices. Only on later successes are simultaneous observed coordinate words needed.
2. If a compulsory block term is missing from the initial projected image and this image has strictly dropped from its full value on the initial space, the counted later rows of this scan are off. This is automatic if a common initial onto guard controls true-path admission and all later counted outputs need a live path from it. On the exact weight, a live count cannot skip an enabled permission. A circuit restarting, importing an admission from a different scan, or ORing ungated contributions into the counted rows can escape.
3. Each counted row at a later cut belongs to a count slot whose allowed counts contain no consecutive integers. On the test positives it is off outside those counts. This includes every residue packing of modulus at least two with the exact-layer count guard. The allowed count set is fixed for that row and cut. The count itself is unknown to the circuit before evaluation.

All assumptions concern actual observations, even if they never reach the vote. The total physical price, permitting any sharing, is at least

```math
                  \Omega\big(P^4/(r^3\log_2 P)\big).             \qquad (12)
```

This holds for any fixed polynomial degrees and polylogarithmic $H$. It also holds on the [separate disabled-side instance](orders.md#marked-duality-and-the-two-physical-counts), using weight $w$ there and then exchanging gates and constants in the entire circuit.

## One common word limits reuse through time

If the circuit already has $`P^4`$ gates there is nothing to show. Otherwise there are at most $`P^4+2M+2`$ wires including inputs and constants. For one wire and one scan list the distinct later cuts at which it occurs as a counted one-sign bit anywhere in that scan. Select one such occurrence per cut. These are **physical identities**, fixed before the mask. If one identity is used in a gated output and also as an intermediate input to an ungated computation, only the former occurrence matters for this count.

For now draw the bits of $Z$ independently and uniformly. In the scan's order the true count at a later cut is $`K+n-r`$ plus the number of first-copy ones through that cut. At the first listed cut and at every subsequent listed cut expose the bits since the preceding listed cut, keeping the last fresh bit for the end. Its two possible count values are consecutive. Thus the conditional probability of landing in the selected occurrence's allowed set is at most one half, even given all earlier successes. If listed at $k$ distinct cuts, a wire can be one on **any** of these test positives only if all $k$ requirements hold. This event has probability at most $`2^{-k}`$. No independence of the circuit decisions is assumed.

For $J$ scans take

```math
            k_0=\left\lceil\log_2(4J(P^4+2M+2))\right\rceil .
```

Union over wires and scans fixes a common word $Z$ on which every wire occurring at $`k_0`$ or more such cuts of any one scan is zero on the test family, for all normal and future choices. This gives a reuse bound of $`O(\log P)`$ **within** any scan that is chosen later. It did not require matching the locations of inspection across different orders.

## Reuse between scans and within a cut

Fix this word. The template space at each cut of each scan is now fixed by taking the top, $U$ and just the first copies enabled so far. All prefix counts and ranks are fixed across the remaining parameters, although they can vary with cut and order. Equation (10) of [the selective proof](selective.md#fix-compulsory-future-choices-before-varying-the-normals) holds for every successful reader with its own template. The same argument fixes a single future word $`\beta`$ simultaneously for all of them. For the initial reader only the block-term part of (10) is needed.

Carry out the $`\lfloor a/(8r)\rfloor`$ successive restrictions of the first normal at the **initial cut**. At each step take a whole scan successful on at least a $`1/J`$ fraction of the remaining normal tuples. Add its initial $`A_1`$ to the killed space for later steps. On every later step all this scan's counted outputs are now zero by the second rule, even if the projections of two scans agree at many later times. Strict drop follows because the previously covered unshifted first-block operand is in the full template and is now missing. This also shows that reusing the same initial directions cannot indefinitely supply fresh successful scans.

Within the current successful domain, at each later cut choose one reader covering at least the reciprocal of its menu size there. If success is required only at a fraction $`\theta\gt0`$ of cuts per input, summing the successful proportions gives at least $`\theta n`$. At least $`\theta n/2`$ cuts have proportion at least $`\theta/2`$, so use these cuts and pay also $`2/\theta`$ in the thinning. In either case this changes the exponent loss in [equation (11)](selective.md#counting-even-when-labels-and-lifts-depend-on-the-suffix) by only $`O(\log P)`$. Apply that argument separately at each such cut. It yields $`\Omega(an)`$ distinct wires there, each one somewhere on the current successful domain. The fixed $Z$ bounds reuse across cuts of this scan by $`k_0`$. The earlier zero tests prevent reuse across steps. Consequently the number of distinct wires is

```math
             \Omega\big((a/r)n(an)/k_0\big).
```

Subtract the inputs and constants to obtain (12). This proves a lower bound against power savings for a bank with different permutations and arbitrary target-dependent projections, subject to the specified phases and observations. With no phase condition the [common-positive rank test](orders.md) still applies to predetermined orders. Turning that last test into a physical bound without synchronized demands is a separate missing implication.

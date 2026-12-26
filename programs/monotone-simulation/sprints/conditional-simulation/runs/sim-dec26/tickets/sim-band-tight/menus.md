# Different choices of data wires

The [two-layout construction](palette.md) shares $p$ designated edges. Here the designer of the restrictions can specify **any polynomial-size collection** of direct and nested layouts in advance. Each can place its graph bits on different wires. One signed source at polynomial price then saturates all their full mixed blocks simultaneously. This extension concerns zero slack. It can increase the degree in (9).

## Which choices can vary?

Use $s,q,M,p$ as in [the endpoint construction](endpoints.md). Let $J$ be the number of layouts and $`C=2^p`$. A layout fixes the data injection and the tests for fixed and allowed exterior edges, and fixes the two branch witnesses giving the guard bounds. Allow every choice of the graph interval, every choice of the ignored word, and every allowed exterior filling meeting the weight requirements. In each individual placement the pins must be constant as the graph changes. The actual pins can differ between placements. Thus $J$ need not count the often exponentially many compatible words. One can also include different choices of the two branch pins as different layouts.

Choose the least positive integer $t$ with

```math
2^t\gt 2J(n+1)C^2. \qquad (14)
```

Require each native order $`u\ge4t+4`$, automatic eventually for polynomial $`J,M`$ at constant length ratios. Use $t$ disjoint pairs separately in each layout and all $`2^t`$ patterns for the two graph tests. Take the union of all sufficient tests and the intersection of all necessary ones as in [equation (10)](palette.md#two-fixed-layouts-with-varying-pins). These positive guards are valid across the entire source promise. By the same shared-gate count, total guard size is $`O(J(n+2^t(t+1)^2))`$.

For each layout, each mixed weight and each label, select one certified data graph of that weight per pattern by [the clique and multipartite witnesses](palette.md#prescribing-the-data-bits-at-every-mixed-weight). Their data words are distinct within that selection. Embed each such word with zeros in all nondata positions as an auxiliary vector for coloring. These auxiliary vectors need not be promised inputs.

## One code for every placement

There are at most $`2J(n+1)`$ selections. Assign each input coordinate a uniformly random $p$-bit string independently, and choose an independent uniform $p$-bit offset. The color of a vector is the bitwise XOR of the offset and the strings at its one positions. The colors of any two distinct vectors are independent uniform strings. Indeed, condition on all coordinate strings except at one position where they differ. That string gives a uniform difference and the independent offset gives a uniform common translation.

For one selection and one of the $C$ colors, the count $X$ of its occurrences has

```math
\mathbb E X=2^t/C,\qquad
\mathop{\mathrm{Var}}\nolimits X=(2^t/C)(1-1/C),\qquad
\Pr[X=0]\le (C-1)/2^t.
```

The bound follows by charging a squared deviation of at least $`(\mathbb E X)^2`$ on a miss. A union bound using (14) gives one fixed assignment hitting every color in every selection. No independence across selections is needed. Changing a filling XORs the same string into every color in a selection. It preserves coverage of the entire set of $C$ colors, **before** capping at $`M-1`$. Hence the capped code still attains each prescribed rank on the required endpoint representatives. Randomness is only an existence proof for the wiring. The signed circuit is deterministic and exact.

The ordinary code costs $`O(n(p+1))`$ gates by computing the output bits separately, then comparing with and capping at the given limit. Its positive endpoint evaluations are covered by [equation (6)](endpoints.md#input-and-result). With the displayed guard size this proves the claim at a fixed polynomial price for fixed polynomial bounds on $s,J,M$. The total weight ordering of mixed blocks thus has the actual count (11). The same rank conclusion does not require efficient routing of a chosen layout. The single-read price for assembly assumes the fixed wires and prefix lists separately. The XOR code need not be increasing, so this proof does not plug directly into [the trimmed variant](trim.md).

**Quantifiers.** The list can be chosen after seeing the original low-run source. The replacement can depend on the list. The final choice within the list and the allowable fills can be made after seeing the replacement. This is weaker than allowing a fresh unrestricted layout after the replacement at an arbitrary supplied $M$. The [weight example](weight.md#the-zero-slack-constraint) has the latter freedom at its own run count.

[menus.py](menus.py) exhausts 16,384 assignments for three choices of data wires, including two disjoint choices, on six bits with four colors. It verifies the first two moments and the miss bound, then checks 138,240 translations of the 5,760 simultaneous codes. This small control checks the color argument even where the union bound would be vacuous. The existence and application for (14) are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-tight
python3 -B "$dir/menus.py"
node graph/github_math.cjs "$dir/menus.md"
```

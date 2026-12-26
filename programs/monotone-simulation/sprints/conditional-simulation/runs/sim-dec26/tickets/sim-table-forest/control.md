# A sound circuit that covers both low test distributions

The two laws constrain how a successful proof is obtained. Here is a control for their scope. In both [(2)](law.md) and [(10)](pairs.md) one may fill the optional links so that one polynomial circuit accepts **every graph in both supports**, rejects **every false input on the full cube**, and uses **no negative rail on the whole forest**. It can therefore pay zero there with one entry. The construction needs no ordinary upper bound. Under that bound one may include a paid ordinary fallback to make the circuit exact everywhere, retaining the zero-price proofs on the two supports. Nothing gives a zero-price proof on every other low true input.

## Make the role assignment recoverable outside the forest

Fix order, weight and the one forest. Make the layouts deterministic given the roles, including the choice of parts, by using the fixed label order for all ties. Use a word of $`l=2M+1`$ bits giving the law and each forest edge's role, either data, ignored, spare or unused. There are at most $`2\cdot4^M`$ possible words. Only the positions in $A,C,R$ as applicable are variable. The word does not encode their values.

For each such valid word the layout has at least $`N/4`$ optional links **outside** $F$ for large $V$. Indeed there are at least $`(12V/25)^2`$ optional links and $`M\le V-1`$. Fix a collection of $V$ arrangements, each consisting of $l$ disjoint buckets of

```math
 b=\lfloor N/(512l)\rfloor
\qquad (30)
```

positions outside $F$. For every valid word require one arrangement in which every bucket contains at least one optional link for its layout.

To prove existence draw the arrangements independently, using disjoint consecutive portions of a uniform permutation within each arrangement. For a fixed word the chance of failing in all of them is at most $`(l(3/4)^b)^V`$. Since $`b=\Omega(V)`$, the sum over all words tends to zero. Fix successful arrangements. They are just wiring.

For the given layout take one successful arrangement. With all optional links initially low, set one available optional link in each bucket as needed to make that bucket's parity equal the corresponding bit of the word. These decisions are independent of the data and ignored bits. Complete the weight outside the buckets. To check room at the lower end, even with all variable edges high the initial core has at most $`\binom{\lfloor13V/25\rfloor}2`$ links. The margin below $`N/3`$ exceeds $l$ eventually. At the upper end the available total even with all variables low is at least $`2N/3+N/64`$ by the placement bounds. Discarding all bucket links loses at most $`N/512`$. Thus the required fill exists including at both endpoints. The layouts remain valid for every variable setting. This fixes the low laws before an answer or price set is chosen, as required.

## Read the word and verify positive evidence

For each arrangement, use paired ordinary gates on the outside inputs to recover the parities and reject invalid role assignments. From a valid assignment derive the mandatory graph edges of its layout, excluding all optional links and all variables. Test that every mandatory edge is present and at least $a$ positions of its data set are high. OR all answers.

This is sound **even for a misleading word**. On acceptance the input contains the mandatory edges of a valid layout plus sufficiently many of its data edges. That subgraph alone has a $K$-clique by the transversal argument. Extra edges can only help. On a low sample the actual arrangement describes a layout whose test succeeds. No knowledge of the roles is supplied to the circuit for free. It derives them from outside signs. The required-edge test uses the OR of a paired flag for being nonmandatory with the raw positive bit. Data membership gates a positive bit. Neither test needs any complement inside $F$.

For an explicit coarse charge, precompute the template for each of the two laws and each possible number of used centers. Its unlabeled gate and record list is fixed by the group sizes. Place the centers, role leaves and remaining vertices in order using prefix counts and equality flags for their ranks. The link between each used leaf and its own center is removed from the mandatory mask by the known forest incidence and the decoded role. For each template and each physical pair, OR over at most $`V^2`$ template vertex pairs, checking the two rank flags and the fixed compatibility bit. This gives $`O(V^5)`$ gates per arrangement for all masks including selection by center count. Parity trees, prefix tables, both signs for decoded logic, the threshold on data positions and input negations fit this bound. All $V$ copies and their OR cost $`O(V^6)`$. An ordinary signed fallback costs an additional $`O(N^A+N)`$ under its separate premise.

This uses the freedom to vary the filler in a **single** forest layout. The related [SYNTH encoding at c7c803965](https://github.com/amcnamara/research-complexity/blob/c7c80396562a122d7daeecb4c1be98ed8f85a1b6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-carriers/demand.md#encode-a-set-while-preserving-a-true-graph) uses a distance condition and avoidance of a designated set. Here no decoding under changes is needed. Positive containment is rechecked for every decoded word. This control uses information from the individual outside graph. It provides no new winner for an entire labelled degree profile. The [read](history.md) and [depth](depth.md) obstructions still apply, since even their stronger exposure of the layout leaves the fair data hidden.

[Finite coding, filling and soundness tests](control.py)

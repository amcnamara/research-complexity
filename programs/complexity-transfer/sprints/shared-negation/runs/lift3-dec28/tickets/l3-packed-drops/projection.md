# Positive removal before measuring a drop

**Candidate · circuit.** The [unfiltered rank obstruction](../l3-coupled-marginals/limit.md) at `509f2b5db3cd3207ef26cc4a0ac78edd78e3840e` uses switches that survive on both sides of a link. Here is a uniform positive projection that removes even switches belonging to genuine solutions. This is an affine decision, with no need to preserve every individual witness. All statements use the same [host and physical costs](packing.md#order-task-and-costs).

## Exact data retained at a link

Use the [one-unit permission system](../l3-row-mass/residual.md#a-fixed-physical-substitution) at `67c65048fed2cfd182a1e30068242c379554c600`. Coefficients of enabled tuples at a socket have odd total. Symbol marginals match across each logical edge. Feasibility gives a physical row under the positive lower guard $B$. Under absence of the upper violation $E$ a coherent physical row implies feasibility. Thus it is sufficient on this branch to decide the coefficient system. The full closures off the branch are handled by [the two-bit route](synchronize.md#full-physical-circuit-and-label-set).

Each socket carries at most one skeleton link and has two cycle coordinates. At an individual skeleton link let the **rows** be the pairs of cycle labels tagged by the end of the link. Even if the two labels coincide at the two ends, the row indices are different. Make a bipartite graph on rows and link symbols, with one edge for each enabled tuple. Keep all row vertices even when isolated. A supported coefficient now labels an edge. Its row sums are the only contributions needed for oddness and the two cycle marginals. The link matching equations say precisely that each symbol vertex has sum zero over its incident edges.

A given row vector $y$ can therefore be lifted **if and only if**

```math
             \bigoplus_{i\in C\cap\mathrm{rows}} y_i=0
               \quad\text{in each component }C .                 \qquad (9)
```

Necessity follows by summing. For sufficiency pair the selected rows inside each component and add paths joining the pairs, over the binary field. The paths may overlap. No row sum or symbol equation is changed by a canceled pair of edges. This works also for total zero, so later image tests may use it before slicing at odd total.

The exact boundary relation (9) sees only connectivity on **distinct rows**. If that relation changes between two graphs, a vector selecting two rows in one component of one graph and in different components of the other distinguishes their attainable row sums. This is an exact statement for the unsliced boundary relation. It does not assert that every such pair is exposed by a physical exterior.

A universal implementation makes a virtual coordinate for every unordered pair of distinct rows. Enable it at those two rows exactly when they are connected, and nowhere else. The two coefficients must agree. Its attainable sums are exactly (9), by writing the vectors as sums of pairs. Reachability and all tuple permissions of this implementation are positive in the original inputs. The link may use a large constant number of virtual coordinates. These are wires in a circuit for the projected test, never new physical addresses, and the original alphabet $`q=2^{32784}`$ remains unchanged in every hardness argument. The cost is $O(P)$ over the skeleton because the alphabet and degrees are fixed. Apply this on any fixed subset of the links. It is exact for all permission words and simultaneous by the one-link-per-socket property.

In particular a positive calculation of (9) can identify many raw settings of different weight and different unfiltered image rank **before** any index is selected. Two words with the same row equivalence give identical virtual permissions even if the enabled symbols are different. Measuring the weight of the old permissions first would lose this invariance.

## Using fewer virtual coordinates

Instead fix a set $D$ of vertices of this bipartite graph as representatives. At a row enable virtual symbol $`d\in D`$ when the row reaches $d$. A length-zero path counts. A component meeting $D$ has exactly the original relation (9), by choosing one common representative. A component missing $D$ now permits just zero row sums, always sound. Thus the projection is exact on the unsliced boundary **precisely** when every component containing at least two rows meets $D$.

For a whole interval of permission words $[l,h]$, the following is an exact check. For every symbol $a$ and **two distinct rows** $i,j$ such that both incidences to $a$ occur in $h$, insert just those two incidences in $l$. Require the resulting component of $i$ to meet $D$. If the test fails, this very word is a counterexample. Conversely a component containing at least two rows contains some two-edge path between rows. The checked lower graph for that path is contained in the current word, so the component reaches $D$. This proof includes paths with both rows at the same end, necessary for allowed even changes. A singleton row does not require a representative.

For fixed $h$ the test on $l$ is **positive**. At evaluation substitute the current word for $l$, using positive reachability with two forced incidences. With a positive violation bit for exceeding $h$ it certifies on the entire interval up to $h$ without naming any fixed lower witness. The retained representation may change when new links become live. The correctness implication and both extreme guards are available before the common selector.

## The former switch cubes

In [the logical switches](../l3-coupled-marginals/limit.md#two-independent-sets-of-switches-on-the-same-words) the first digit of the link symbol is determined by the two cycle digits on each permitted row. The symbol zero and a fixed first-digit-one symbol each have every permitted row of their type at both ends. An optional further first-digit-zero symbol attaches only at the all-zero row of each end. Its two rows already share a component. Every switch leaves **all** the distinct-row equivalences unchanged. One representative of each digit suffices, and no true label order depending only on the projected data changes when these switches move. The coupled XOR constraints on first digits remain.

The unused physical core switches of the same test can also be removed positively. The unused exterior has the compulsory zero star at every unused vertex, with zero on unused crossing incidences of the fixed template. Clamp its optional stars off. The fixed exterior then completes any feasible permission solution. Conversely a coherent row implies the internal equations by the template upper guard. Hence the decision on this branch can ignore the exterior switches. A fixed clamp is positive. It need not retain every coherent exterior row. This is different from [the row-preserving positive pruning](../l3-incompatible-ranks/prune.md) at `4f4971a00cf582001e1f277b348514656505acc5`, which retains all such rows.

Apply the [singleton XOR test](../l3-coupled-marginals/quotient.md#one-component-that-no-enlarged-subpolynomial-catalogue-releases) on the two retained digits, or simply add the socket parities on the specified full digit menus. It is the same decision on the whole switch cube, now independent of every switch. This confirms the precise failure of the method that counted their unfiltered ranks. A moving **row relation** is the first place the same erasure argument can fail. The next application allows those changes too.

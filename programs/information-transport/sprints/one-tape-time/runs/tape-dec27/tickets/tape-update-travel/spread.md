# Where the sweep makes fresh choices

The [supervisor calculation](../../reports/2026-12-27-101544-spread.md) at `9d61c3754f39e104857f57546cbaab6ef81da050` charges a block outside a central free interval the first time a symbol changes or the two local coin outcomes specify different actions there. All subsequent visits to that block are free. A single accepting trajectory has to incur charges at many scales simultaneously. This note locates the witnesses in [the construction](travel.md) at `83fe75adaadc04108ea98028d338133211476ac5` and gives the corresponding accessible-information tradeoff when the preparation is deterministic. Both the supervisor bound and this comparison are candidates.

## One path in the construction

Here $`n=2^d`$ denotes the number of rows, $`H=2^D\ge n`$ the number of real slots and $W$ their common physical length. In particular $`W\ge d`$. Use $B$ here for width in **work cells**, independent of the address block size in the search proof. Write $`c=6Q+2`$ for the constant determined by the fixed table.

Consider the very first outer sweep on any positive query to any array. The probability of no success is $`(1-1/(2H))^H\ge 1/2`$. In this event every slot supplies a genuine choice on its first offer mark. A tail skips the remaining marks, while a head continues testing. Even the slots returning a tail immediately therefore count. The $H$ locations are equally spaced by $W$. The [failure estimate](travel.md#success-probability) is less than $`1/256`$ by $`q\ge9`$, $`1088q\le2^{2q}`$ and $`m\lt2^{q-8}`$ there. Subtracting failure gives probability at least $`1/2-1/256`$ of acceptance **and** this complete sweep. This argument never resamples a successful trajectory separately at each scale.

Use any free radius at most $`dn/4`$ about the initial head at the left sentinel. The last half of the real slots are outside. Taking every $`\lceil B/W\rceil`$-th such slot, beginning with the first in that half, gives at least

```math
\frac{H}{2\lceil B/W\rceil}
```

distinct choice sites separated by at least $B$ and contained in different outside blocks. For the supervisor radius $`\lfloor n/d^5\rfloor`$ and every dyadic $`1\le B\le n/d^{c+6}`$ this exceeds $`\lfloor (n/(Bd^6))^{1/c}\rfloor`$ for large $d$, since even $`n/(2B)`$ suffices. Repeated fraction reads at a single selected pivot and arithmetic near the head contribute nothing to this count. In particular the broad sweeps already pay for the spatial spread, without having to infer many sites from a large number of tosses.

## Larger free regions for a deterministic preparation

The [radius bound](cost.md#the-accessible-part-of-the-preparation) at `0a8e278826e28d0cb4684218f60e8fa4141b8839` counts the initial symbols that could be read. The following is a common version of that count and the supervisor argument. It can charge **spread beyond** a region already containing a constant fraction of the array's information. It uses the question's deterministic preparation assumption. An arbitrary initial mixture need not have a short single description of its probabilities.

Fix the local machine with alphabet size $`G\ge2`$. Fix constants $`0\lt\beta\lt\alpha\lt1`$. For some constant $`\lambda\gt0`$ depending only on these choices, set

```math
R=\left\lfloor\frac{\beta dn}{2\log_2 G}\right\rfloor,\qquad
u_B=\left\lfloor(\lambda n/B)^{1/c}\right\rfloor .
```

Let $`J_B`$ count charged blocks of width $B$ outside the free interval of radius $R$, partitioned separately on each side starting adjacent to it. Except on a set of uniform arrays of probability $`2^{-\Omega(dn)}`$, **every** admissible deterministic preparation has, for all but fewer than $`\lceil\alpha n\rceil`$ addresses on their positive inputs,

```math
\Pr\left[
\text{accept and }J_B\gt u_B
\text{ for all dyadic }1\le B\le\lambda n/d^c
\right]\ge 1/3 .
\qquad (1)
```

This forces both long travel and many different locations on the same accepting path. With at most $`Kd`$ changed sites, at least $`J_B-Kd`$ outside blocks contain genuine choices. Select one such site in every other one of these blocks in physical order. For instance at $`B=2^{\lfloor d/2\rfloor}`$ this still gives exponentially many sites pairwise at distance at least $B$.

**Proof.** Here are the details needed to change the free radius. For a fixed preparation and one scale make the whole free interval a single vertex. Each outside block is a vertex. From each endpoint, control state and held symbol, include the destination block of the first event on the initial tape, when it exists. Events are actual changes, genuine choices, input consumption or the final answer. Before them every step is determined. Include both neighbor edges. Across a cut at most $c$ different targets are reached. A jump crossing the cut has a first crossing at one of the two near endpoints, with the unchanged input letter and one of $Q$ states. From that entry the rest to the event is determined. There are three possible letters counting the marker. The two neighbor targets complete the bound.

The ball of directed radius $s$ about the free vertex has $`O_Q((s+1)^c)`$ vertices, independent of $R$. In a shortest path tree distinct edges across a cut have distinct children. Delete the tree path between the two spatial extremes. It uses at most $`2s+1`$ vertices and crosses every interior cut. Each remaining component has the cut bound reduced by at least one and diameter at most $`2s`$. There are at most $`(c+1)(2s+1)`$ components by the degree bound. Induct from cut bound zero, when a connected tree has at most one vertex. The induction uses the diameter bound on each component.

On a run with $`J_B\le u_B`$, retain every event and all steps inside the free vertex or previously charged blocks. Each event in a fresh block charges it, consumes a bit or halts. There are at most $`u_B+2d+1`$ such events. All charged blocks retain their first distance bound. Between retained steps, the walk can first move to a neighbor, then use a single deterministic jump in the untouched part until the next fresh event, if no old step intervenes. An immediately consecutive fresh event costs at most a neighbor step. Thus every event of such a run is within radius $`2(u_B+2d+1)`$. This reasoning allows unlimited changes, choices and repeated crossings in the free interval. Its endpoints, rather than the location of every internal operation, suffice for departures.

Take the free interval and the union of all these balls in physical cells. Since $`u_B\ge d`$ at the chosen scales, the total **outside** length is at most

```math
\sum_B O_Q\left(B(u_B+2d+2)^c\right)
\le C_Q\lambda dn .
```

There are at most $`d+1`$ scales for $`\lambda\le1`$. Truncate the machine at any event outside this union. Thus an accepting path cheap at **some** scale survives. The decoder can also retain other real paths. Record the initial state and the $`2R+1`$ symbols of the central interval as one word with its center known, at cost at most $`\beta dn+O_M(1)`$ bits by encoding in base $G$. Outside, record the listed symbols in order on either side with boundary flags and the silent behavior of each gap, including the two gaps adjacent to the central interval if present. From each side, state and held letter, a gap returns to a specified boundary and state, or aborts at an event or infinite silence. Include exterior rays. No distances are needed. Inside listed cells take actual transitions. Finite accepting paths and their probabilities are preserved exactly up to the indicated truncation, even if some configurations recur. The outside cost is a constant per listed cell plus constant end data. No per-cell boundary tables are needed inside the central word.

Altogether the profile of retained acceptance for every query has description length

```math
\beta dn+C_M\lambda dn+O_M(\log(dn)).
```

Fix a sufficiently small positive $`\lambda`$ so this is at most $`(\alpha+\beta)dn/2`$ for large $d$. As in the radius proof, a description used by a valid preparation may declare a pair only if that reply is correct. Declare a pair when the retained acceptance probability is strictly above $`1/3`$. More precisely, discard conflicting declarations and count agreement on $`\lceil\alpha n\rceil`$ prescribed rows. The probability any description so agrees is at most $`2^{-(\alpha-\beta)dn/2}`$ up to a constant factor. On all remaining addresses subtract the retained acceptance mass from completeness $`2/3`$ to get (1). The single profile for the union is essential to this subtraction.

The [separate independent verdict](../tape-check-address/review.md) at `8bc4730fcae53cfae794932deb0511a38ae813ea` concerns deterministic exact **edits** with unlimited travel. It does not verify this spatial argument or the randomized construction.

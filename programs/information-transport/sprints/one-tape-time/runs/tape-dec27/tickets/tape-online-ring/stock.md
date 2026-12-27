# How much must stay live while the head moves?

ONLINE · Occupancy refinement of [the lower tail](links.md#joint-lower-tail) · [Incidence checks](stock.py)

## Statement

Write $`\ell=\log(n+2)`$, $`M=n^{1-\alpha}`$, $`E=1+(1-\alpha)(1-\nu)`$, $`\gamma=1-(1-\alpha)\nu`$. Tildes on asymptotic bounds allow fixed powers of $`\ell`$. Use the [same machines](links.md#machine-and-costs), including either access rule. At the end of step $t$, let $`P_t`$ count all bits currently pending in nonempty words that will be submitted on this path. Disregard unsubmitted tails. A displacement is a step on which the work head moves one cell.

Fix $`d\ge0`$. Outside mass $`2^{-\Omega(n/\sqrt\ell)}`$ of inputs, **every** acceptance with $`T\le n^E\ell^d`$ has all of the following properties.

1. At least $`\widetilde\Omega(n^E)`$ displacements each have $`\widetilde\Omega(B)`$ different live slots, each holding at least $`\widetilde\Omega(M^\nu)`$ bits of a submission of length $`\widetilde\Theta(M)`$.
2. At least $`\widetilde\Omega(n^\gamma)`$ distinct submissions of these lengths each hold that much through $`\widetilde\Omega(n)`$ displacements. Each such word has two sets of $`\widetilde\Omega(M^\nu)`$ append operations whose departing work cells are separated by $`\widetilde\Omega(n)`$.
3. The following estimates hold, where the last sum includes stationary steps.

```math
\begin{aligned}
\sum_{t:\,\mathrm{displacement}} P_t
  & =\Omega(n^2/\sqrt\ell),\\[0pt]
\max_t P_t&=\widetilde\Omega(M+BM^\nu),\\[0pt]
\sum_{t=1}^{T}P_t&=\widetilde\Omega\!\left(n^E(M+BM^\nu)\right).
\end{aligned}
\qquad (16)
```

The [two-pass upper bound](batches.md#unrestricted-turns) matches the last two powers on every path even counting all tails. Thus the number of slots and their joint bit capacity have different requirements. In particular, near the optimal time one needs a peak of power $`\max\{1-\alpha,\alpha+(1-\alpha)\nu\}`$. There is no added cost per bit stored in the model. These are necessary properties of the physical histories.

## Price on every cheap cut

Keep the order statistics, stop and width $w$ of [the input split](links.md#one-input-split). In any specified set of $w$ boundaries at least half are crossed at most $`2D/w`$ times in the relevant portion. In the wide case take $`\lfloor w/2\rfloor`$ such boundaries. In the narrow case take that many on each side and pair them bijectively. This gives $`\Omega(n)`$ admissible cuts with **disjoint sets of spatial boundaries**. They may use the same narrow stop. Each cut has $`J=O(1+D/n)`$ junctions.

For either access rule use at most $`BJ`$ links. For indexed access use the description with all slots in each visit. A submission $i$ with a name has length $`m_i`$ and two owner bit counts $`a_i,b_i`$ specified by the record. Put

```math
\pi_i=\min\{a_i,b_i,\ell m_i^\nu\}.
```

The log cover cost of the reply is at most a constant times $`\pi_i`$. In addition to [the sparse cover](links.md#joint-lower-tail), one may fix the smaller fragment outright and allow every partner yielding this reply. This works even with empty fragments, arbitrary interleaving and repeated attention to a slot.

On a path of the indicated time, there are at most $`O(n^\gamma\ell^d)`$ links on a cut. All record fields outside the strip together cost $`O(n^\gamma\ell^{d+1})=o(n/\sqrt\ell)`$ bits. Uniformly on every such cut of every such accepting path, except on the stated exceptional inputs, we have

```math
\sum_i\pi_i=\Omega(n/\sqrt\ell).
\qquad (17)
```

Indeed, use [the same pasting and union bound](links.md#pasting-entire-visits) for records where this sum is below a small constant times $`n/\sqrt\ell`$. The two case ranks are unchanged and the strip cost is still at most $`3n/256`$ in the narrow case. The larger crossing allowance only changes the absolute constant in the record size. The boundary coordinates are in the record. All admissible choices are thereby covered in a single union, including whenever a path has even one inadequate choice.

## Which submissions survive?

Set

```math
u=(d+3)/\nu,\qquad v=(d+3)/(1-\nu),\qquad
\tau=M^\nu/\ell^{d+2}.
```

Discard names with $`\pi_i\lt\tau`$. Their total price is $`O(n/\ell^2)`$ since $`n^\gamma M^\nu=n`$. This also eliminates every length below $`M/\ell^u`$. Discard lengths above $`M\ell^v`$. Their total price is bounded by

```math
\frac{\ell\sum_i m_i}{(M\ell^v)^{1-\nu}}
\le\frac{\ell T}{(M\ell^v)^{1-\nu}}
\le n/\ell^2 .
```

For each remaining name use the **junction immediately before the visit containing its submission**. Both owners have appended at least $`\tau`$ bits. That visit has only one owner, so all the other owner's bits are already pending at this junction. This remains true if earlier visits skipped the slot. A fixed junction and slot can carry only one such charge, since only the first submission there in the next visit can depend on the incoming word.

Discard every charge on the narrow stop, even at a coincident crossing. Their total price per cut is at most

```math
B\ell(M\ell^v)^\nu=o(n/\sqrt\ell)
```

since $`BM^\nu=\Theta(n^{2-E})`$ and $`E\gt1`$. Every remaining charge is attached to a displacement. In the narrow case the submission must be in the prefix, because the entire suffix is one visit. Each cut still carries total price $`\Omega(n/\sqrt\ell)`$.

## Counting moves and words

A unit displacement crosses exactly one boundary. Over the disjoint family no two retained charges can occupy the same step and slot. At that step the slot holds at least $`\pi_i`$ pending bits, by the other owner's contribution. Summing (17) after the discards proves the first line of (16).

Every charge is at most $`\ell(M\ell^v)^\nu`$. Hence there are at least

```math
\widetilde\Omega(n^2/M^\nu)
=\widetilde\Omega(n^E B)
=\widetilde\Omega(n^{1+\gamma})
```

retained incidences. View them first by displacement, then by actual submission, using the submit time as its identity on this path.

* There are at most $`n^E\ell^d`$ displacements, each with at most $B$ charges. Thus $`\widetilde\Omega(n^E)`$ of them carry $`\widetilde\Omega(B)`$ qualifying words each.
* There are at most $`T\ell^u/M=\widetilde O(n^\gamma)`$ qualifying submissions, because their actual lengths add to at most $T$. Each has at most one charge per cut, hence $`O(n)`$ overall. Thus $`\widetilde\Omega(n^\gamma)`$ submissions carry $`\widetilde\Omega(n)`$ charges each.

For both deductions, with $I$ incidences and at most $N$ groups, the groups smaller than $`I/(2N)`$ contain at most half the incidences. The rest require at least $I$ divided by twice the group capacity.

For a fixed submission in the second conclusion sort the departing cells of its appends, retaining multiplicity. At each charging cut there are at least $`\tau`$ appends from each owner. A wide boundary separates the two sets. In the narrow case at least $`\tau/2`$ exterior appends lie on the same side of the interior, since the submission precedes the suffix. Choose the corresponding boundary. In either case the chosen boundary lies between the $`\lceil\tau/2\rceil`$-th smallest and the $`\lceil\tau/2\rceil`$-th largest cell. All these boundaries are distinct. Their count forces the claimed distance between the two sets of extreme positions.

## Peak and sum

The crowded displacements give the peak term $`BM^\nu`$ up to logs. Just before submission a qualifying slot holds its full $`\widetilde\Omega(M)`$ bits. Every submitted word of length $m$ also contributes at least $`m(m+1)/2`$ to the all-step sum by looking just after its successive appends. Submission and append are mutually exclusive. Thus the qualifying submissions give $`\widetilde\Omega(n^\gamma M^2)=\widetilde\Omega(n^E M)`$. The displacement sum supplies the other term since $`n^E BM^\nu=\Theta(n^2)`$.

For the matching layout each slot in the first pass holds a header and one payload of $`O(M^\nu)`$ bits altogether. During the second pass only the current slot can have a longer word. Its length is at most $`O(M)`$, and the submission erases it before any other slot receives second-pass bits. This proves the peak upper bound, and multiplication by total time gives the all-step upper bound. When the single-word term dominates, no matching upper bound on the **displacement-only** sum of order $`\widetilde O(n^2)`$ is asserted.

## Finite check

Run `python3 -B stock.py` here. [The audit](stock.py) reuses [the adaptive scripts](visits.py) on 3,072 seeded unit walks. It examines 84,219 single boundaries and 54,437 pairs with a common stop per walk, allowing the stop to coincide with a crossing in 2,506 cases. It discards 59,206 stop charges and checks 163,323 wide and 37,601 narrow charges against an independently reconstructed table of pending lengths. In 43,236 cases the charged step itself appends to the word. It checks 45,145 append distance inequalities. These finite tests concern the incidences and the time ordering. They do not test the asymptotic rank or the distributional claim.

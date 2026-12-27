# Independent transition coins

Keep [the same ordered layers](shared.md#the-error-being-minimized) with the transition table now fixed at every position. Each observation may also use **one fresh independent fair bit**. Information from an earlier coin can influence a later layer only through a charged state. Even this model admits perfect completeness for all the required identity donors and

```math
\max_{y\notin Y}\Pr[\text{accept }y]
\le \exp(-\Omega(Sf/n^2))\le N^{-\Omega(\log n)},\qquad f=\lfloor\log_2 S\rfloor .
\qquad (1)
```

The final rate follows from $`S\ge2^{21}n^3`$. The [shared schedule converse](shared.md#a-fixed-word-for-every-law) remains valid. A sharp exponent for fresh coins is open here. All estimates below hold for sufficiently large dyadic $`n=2^p`$. The proof describes a distribution by interval events and bounds its conditional state classes.

## Which information crosses a cut

Fix a list of $`16n`$ binary linear forms on $n$ bits for which every nonzero vector has value one on at least a quarter of the list. Indeed for independent uniform forms and any fixed nonzero argument the number $X$ of ones satisfies $`\mathbb E[2^{-X}]=(3/4)^{16n}`$. The probability of any violation is at most $`2^n 2^{4n}(3/4)^{16n}\lt1`$. Fix such a list once for the length. This costs $`16n^2`$ deterministic coefficient bits in the free layer descriptions. The list is independent of all transition coins.

Use the closed comparison intervals $`[j-1,j+2D]`$ of [the shared law](shared.md#shared-comparison-labels-and-state-counts). Omit the unique interval starting at row zero, which costs at most one change. Partition the $d$ groups into consecutive bands of

```math
w=p+\lceil\log_2 p\rceil+12,\qquad
R=\lceil d/w\rceil
```

levels each, truncating the last of the $R$ bands as needed. For each remaining interval independently mark it with probability $`\theta=2^{-\lceil p/2\rceil}`$ and give it a uniform list index independent of the mark. Retain marked intervals in chronological order of starts, subject to disjointness from earlier retained intervals in the same band. At ties with a last row the earlier interval still occupies that row. The event of acceptance is that all retained forms vanish on the respective sums of four rows. All such sums are zero on the promised family.

Each start belongs to a distinct positive row, since $j$ determines its group and ordinal. Its proposal uses

```math
u=\lceil p/2\rceil+p+4
```

fair bits from the last $u$ layers of the immediately preceding row, the first part for the all-zero mark event and the rest for the list index. These sets of coin positions are disjoint. Conditioned on any prefix, a buffer of at most $u$ bits accounts for the entire incomplete or pending proposal. No proposal preceding the input is needed. In the variant allowing an arbitrary stochastic transition per observation a proposal could instead come from that single first layer directly.

Besides the failed class and this buffer, each band needs only one of

```math
b_{\rm slot}=1+w\cdot2\cdot16n\cdot2=1+64nw
```

labels. The extra one denotes an empty band. The other labels specify the level offset, parity of the starting ordinal $k$, index of the retained form and partial parity. Within a group the current layer and ordinal parity distinguish the live interval, since any two overlapping starts have consecutive ordinals. Thus the layer determines the endpoint roles of its bit given only this label. In particular two histories with these same labels and buffer, and equal next input and coin, have equal new signatures. Whether the next interval is retained depends only on the pending mark and the occupation of its band. Completion and failure use precisely the partial parities and the label data. This proves local consistency even when an earlier proposal was discarded. The answer is read only once from the final class.

For large $p$, both $`u,w\le2p`$, $`d\ge4p^2`$ and $`4096np\le2^w\lt8192np`$. Hence $`b_{\rm slot}\le2^{w-2}`$, $`R\ge2p`$ and $`R(w-2)+u\le d+w-2R+u\le d`$. The width is at most $`1+2^u b_{\rm slot}^R\le N`$, with every surviving random bit charged. Keeping an explicit independent $n$-bit coefficient vector for each of $`d-1`$ levels across a common cut would already exceed this width.

## Concentrated violations cannot all hide behind an earlier interval

Fix the entire word first. Call an eligible start bad if its two increments differ. Fix a band beginning at level $`\ell`$ and partition the rows into aligned blocks of length $`A=2^{\ell+w+1}`$, with the final block possibly shorter. The size of any closed span in that band is at most $`2^{\ell+w}+2\le A`$. At most $`2^{w+1}`$ proposals start in a block, by counting multiples of $`2^\ell`$ among the corresponding indices $j$. At a start there are at most $`w+2`$ possible earlier overlapping intervals in the band by [the width count](shared.md#shared-comparison-labels-and-state-counts), applied to just those levels.

Suppose a block contains $r$ bad starts. Select an arbitrary fixed subset of them of size $`m=\min(r,\lfloor(\ln n)/\theta\rfloor)`$. This selection enters only the probability proof. Put $`x=\theta m`$. A selected start is a hit if marked with a form nonzero on its comparison. Each has hit probability at least $`\theta/4`$, independently over starts. If it is a hit and has **no earlier marked overlap in its band**, then it forces rejection. This condition includes as possible blockers even marks that would have been discarded.

The probability that no such isolated hit occurs is bounded by

```math
(1-\theta/4)^m +m(w+2)\theta^2
\le e^{-x/4}+x(w+2)\theta
\le e^{-x/8}.
\qquad (2)
```

For the first term count no hits. Otherwise some hit has an earlier marked overlap. Sum over ordered pairs, using that the two proposal marks are independent. For the last step, $`0\le x\le\ln n`$ and $`8(w+2)\theta\le n^{-1/4}\le e^{-x/4}`$ eventually, so $`x(w+2)\theta\le e^{-x/4}(e^{x/8}-1)`$.

Use $`c=32768`$. We have $`r\le2^{w+1}\le cn\ln n`$, so in both cases $`x\ge r/(2cn)`$. Without truncation use $`\theta\ge1/(2\sqrt n)`$. With truncation use $`x\ge(\ln n)/2`$. The bound in (2) is at most $`\exp(-r/(16cn))`$ even on the densest possible block.

An isolated hit in a block depends only on proposals starting in that block and the immediately previous block, since a blocking span contains at most $A$ rows. No question about earlier **retention** is used. For each band separately keep the even or odd blocks containing at least half its bad starts, using a fixed tie convention. The retained block events involve disjoint proposal sets within a band. Different bands have distinct start rows, thus also disjoint proposal sets. Using preceding rows for the fresh coin positions preserves this disjointness. This justifies multiplying (2) for the selected blocks.

With $`b(y)`$ as in [the increment count](changes.md#the-statistic), the total number of bad starts is at least $`b(y)-1`$. Therefore

```math
\Pr[\text{accept }y]\le
\exp\!\left(-\frac{\max(0,b(y)-1)}{32cn}\right).
\qquad (3)
```

Now (1) follows from $`b(y)\gt Sf/(144n)`$ outside the whole catalogue. Every use of independence above concerns proposals at a fixed word. Retained sets themselves need not have independent marks.

## Formal scope

[Bands.lean](Bands.lean) verifies the block count, separation of possible proposal supports and storage inequalities. [Crowd.lean](Crowd.lean) verifies the finite union bound with a pair count premise, the exponential estimates and the conversion from the truncated mass. The interval phase is covered by [Capacity.lean](Capacity.lean). With [the same toolchain](changes.md#formal-coverage) compile GrayRows and Capacity before Bands. Crowd has no local dependencies. All eight additional axiom queries used only the standard axioms. The existence of the list, state interpretation, disjoint independence, asymptotic choices and combination of bounds are hand proofs.

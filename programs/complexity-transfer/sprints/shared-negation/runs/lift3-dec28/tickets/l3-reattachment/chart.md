# A join that changes which prefix is represented

**STRESS · gadget · adverse example.** This is a test of a sufficient condition for sharing one expensive translation across many versions. The desired invariant fails even on *ordinary reachable rows*. The two [last-step tests](joins.md) use a wrong rank with missing activations and a true rank with complete activation, respectively.

## What is being asserted

Use the [positive scan](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/scan.md) and its [good-map guards](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/labels.md#require-reliable-data-only-at-good-labels). At a common prefix let $W$ be the actual span and $C$ a common tape of binary forms. In version $j$ with auxiliary list $E$, right side $R$ and rank index $b$, a record is

```math
 (Y,z),\quad Y\in W,\qquad (P_j(CY+Ez+R))_{[b]}=0,\qquad
 H((CY)_{J_b},z)=l,\quad J_b=(b-\Lambda,b+\Lambda].
```

Here $`P_j`$ is an invertible banded row change, $l$ a label, $`\Lambda=8s`$, $`s=\lfloor n^{1/3}\rfloor`$, $`n=2M`$. Use an arbitrary long enough rounded tape. Retain count and rank guards, full presence and two flags per observed bit. On a good map the kernel test makes a complete row unique **in this system**. At the true count and rank require exact tables. At all other live indices require inclusion of every flag in the mathematical table. Ordinary steps can use direct sums and routing throughout. These witnesses test the resulting implication independently of their implementation price.

Test the following rule.

1. Choose a center with $`P_0=I`$. Recover its values from fixed, distinct linear observations of the senders. Match the physical count, rank, list, base name, auxiliary value and numerical label at complete local rows. Allow missing activations to send no flags. Even require equality of the whole numerical boundary in the respective **projected coordinates** $`(P_jCY)_{J_b}`$ among participating rows. For a center name killed by its first $b$ equations use its identical center zero table. This last convention can just copy the result for zero.
2. Treat the transmitted observations of $CY$ as positions of **one** word. Require exact recovery for a genuine codeword, also with a prescribed tolerated number of missing or arbitrary positions. Use those results in the center as ordinary data. In one test the rule supplies the boundary itself, in the other only the next coordinate.
3. Apply the ordinary gates to that center. There is no independent test that the contributing pairs satisfy its equations with its label, or that the decoded fields equal a previously certified copy of those same fields.

The extra equality in step 1 can be checked against a local reference, guarding each channel separately. No support from a silent position is required. The counterexample also works with all positions active. It concerns a rule for obtaining **raw** fields. A procedure transporting the *functions as well as the arguments* to the same equation system has stronger premises. In particular the [pinned channels](https://github.com/amcnamara/research-complexity/blob/01074531ff909ccfad8bd0d44a22692da372d39e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-scalar-queries/bundles.md) already distinguish this issue.

## Simultaneous disagreement

Work over the binary field. Write $U$ and $V$ for disjoint copies of $`\mathbb F_2^k`$ and $`\beta`$ for the first unit of $V$. Give sender $j$ any joint linear observation $`F_j`$ on $`U\oplus V`$. This includes *all* the symbols that sender supplies together, including both groups when the chart meets two groups. For $N$ senders suppose

```math
 \sum_{j=1}^N(2^{\mathrm{rank}(F_j)}-1)2^{-k}\lt 1,\qquad
 \mathrm{rank}(F_j)\lt k .
```

There is one linear map $`A:U\to V`$ and there are nonzero $`u_j\in U`$ such that

```math
 F_j(u_j,Au_j)=F_j(0,\beta) \qquad\text{for every }j.                 \qquad (2)
```

Indeed choose $A$ uniformly. If the graph has smaller image under $`F_j`$ than the whole chart, a nonzero form $`(p,q)`$ in the row space vanishes on the graph. This requires $`q\ne0`$ and $`qA=p`$, of probability $`2^{-k}`$ for each such form. Union bound. On the selected graph every desired image has at least $`2^{k-\mathrm{rank}(F_j)}`$ preimages. With another $`\lceil\log_2(N+1)\rceil+1`$ dimensions of slack beyond the ranks, distinct choices are possible even greedily.

This applies to polynomially many prescribed observers of rank at most $`k-O(\log n)`$ with a sufficiently large logarithmic margin. For example put $`S=s^2`$ and take one arbitrary coded bit per aligned group of length $s$ or $S$. Only constantly many groups meet the chart, independently of the number of other coordinates decoded at once. Redundancy, systematic positions, group alignments and strict votes are allowed. Include any additional fixed linear checks in the rank. The statement fixes these observations **before** the graph and shears are chosen. It would be wrong to apply the union bound to checks chosen from the resulting graph. The test refutes a deduction just from goodness and the local flags, with no assertion about typical random choices.

## A legal array and two ways to close the same prefix

Use exactly [the middle-mask promise](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) with $`M=16P`$, $`m=M+2g`$, $`h=g`$, $`16\le g\le\ell=\log_2P`$ growing. Put

```math
 K=15P,\quad r=M-g,\quad \rho=r-1,\quad k=\lfloor s/4\rfloor,\quad c=r+1 .
```

Take $K$ top units. The next $`\rho-K`$ columns have independent bottoms in the remaining $`P+2g`$ rows. Call these and the units the first $\rho$ pivots, with last pivot $a$. Reserve two further independent bottoms for columns $f$ and $`f'`$. Include an alternative $`a'`$ with bottom the sum of the bottoms of $`a,f,f'`$. Take $`g+1`$ columns with zero bottoms. The mark has bottom the sum for $`a,f'`$ and all pivots with indices $`K+1,\ldots,r-s`$. Assign independent uniform tops to all nonunits including the mark. Consequently

```math
 t=\tau+a+f',
```

where $\tau$ sums those indicated middle pivots and a uniform subset of top units. Require no run of $`\lfloor s/3\rfloor`$ omitted top indices in $\tau$. Complete the $`2M`$ ordinary positions with independent full columns, at least $`14P`$ of them.

Such a fixed lift exists. As in the [top-unit estimate](https://github.com/amcnamara/research-complexity/blob/a8ffa1bbb580418fbeb43a7f3fe51564279e797b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-prefix-coverage/extreme.md#a-saturated-member), fewer than $`2^{M/4}`$ supports have weight through $`M/32`$. A short dependence involving nonunits costs $`2^{-K}`$ per support, and the units alone are independent. Each pattern of a short row combination on the units and full fillers costs at most $`2^{m-K-14P}`$ by the remaining choices of functional and uniform fillers. Include the zero pattern for nonzero functionals. After subtracting selected units, the remaining top rectangle has independent entries for each fixed subset. Losing $`z_*=\lceil3\sqrt M\rceil`$ dimensions from the smaller side costs at most $`4\cdot2^{-z_*^2}`$ by counting kernel subspaces on that side. Thus total failure costs at most

```math
 K2^{-\lfloor s/3\rfloor}+2^{M/4-K}+2^{m-K-14P+M/4}
        +4\cdot 2^{2M+1-z_*^2}=o(1).
```

This gives full row rank, both minimum supports strictly above $`M/32`$ and on every augmented subset $J$ rank at least $`\min(K,|J|)-z_*\ge\min(m,|J|)-P-3g-z_*`$.

Order the pivots, the alternative, the zero bottoms, $f$, $`f'`$ and the disabled fillers. Enable the pivots and $g$ zero bottoms. The common prefix before $f$ has count $`M-1`$ and rank $\rho$. Enable exactly one of $`f,f'`$. The first choice is negative and the second positive, both of weight $M$, rank $r$ and nullity $g$. Enabling the remaining zero bottom gives weight $`M+1`$ with nullity $`g+1`$ and the same signs. Exchanging $a$ for $`a'`$ reverses the signs at both weights. All claims follow by contracting the units. These examples use one fixed array, one mark and actual permission masks.

## Good tape, changes and maps

Use the following columns of $C$ in the basis of pivots and $`f,f'`$. Identify $U$ with positions $`r-k-1,\ldots,r-2`$ and $V$ with $`r+g+3,\ldots,r+g+2+k`$. Use unit images at all pivots before $a$ except that a combination $u$ of the $U$ pivots has image $`u+Au`$. Set

```math
 C a=e_{r-1}+e_c,\qquad C f=e_r,\qquad C f'=e_r+\beta .
```

Thus the alternative span at the prefix has the same description with $`Ca`$ replaced by $`Ca+\beta`$, since top discrepancies can be removed. The displayed vectors are independent already through $`r+s-2`$. Extend $C$ to full column rank through that index, possible since $`m=r+3g`$. Later rows may be zero. The second test adds one later form.

The common-sequence conditions hold at every prefix on these masks. Before the last pivot the leading square on the selected pivots is the identity. The next pivot is separated, and the mark has an entry beyond that next pivot through the current rank plus $s$. Indeed the top run bound and the consecutive middle entries ensure this until the last middle entries. At current rank $`r-s-1`$ the entry at $`r-1`$ suffices, and from $`r-s`$ through $`r-3`$ the entry at $r$ suffices. At current rank at least $`r-2`$ even the full ambient space is separated, covering the next disabled column as well. The leading square on each selected independent prefix stays invertible up through the final choice. In particular the early surjection holds. The same conclusions hold with larger slack $S$.

For the nonzero $`u_j`$ of (2) let $`D_j=u_j+Au_j`$ in tape coordinates and use

```math
 P_j Z=Z+Z_c D_j .
```

This is its own inverse. It fits one of the two staggered block layers of length $`4s`$ since the support including $c$ lies in $`[r-s,r+s-1]`$ for large $n$ and the ends of the layers are offset by $`2s`$. Use identity elsewhere. The projected leading squares remain invertible since the changed pivot column adds only earlier pivot entries in the first $\rho$ rows. This gives full projected rank through every required index, and every list is onto at the true rank.

Use the same label map in every copy, retaining $z$ and the first $g$ **raw** coordinates after the current rank index, padded with zeros to the allowed length. For a zero-fiber difference with zero label, the auxiliary difference vanishes. If the last pivot has entered the span, its coefficient vanishes by row $`r-1`$, read either in the equations or in the next $g$ rows because the true rank is at most the index plus $`g-1`$. If it has not entered, the control coordinate already vanishes. Thus the shear is inactive on this difference and the leading square proves the difference zero. All copies are good at all required indices on both signs. No permanent center failure is needed. The identity system is itself good.

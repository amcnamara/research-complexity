# Payment after the choice of a legal first half

**MOTION · further timing consequence.** In [the low placement](price.md), a side condition on the final block lets us begin the quadratic old-edge charge **immediately after the first differing letter of two legal endings**. Both endings still admit acceptance at that point. There are also deterministic rejecting continuations that pay the same list as each branch. These negatives may change later data. No such conclusion holds for an arbitrary literal final-bit error.

This test uses the [supervisor's two choices](https://github.com/amcnamara/research-complexity/blob/542fd85a478eee534ad59994faca965c67c4dcc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-161842-entropy.md#a-choice-before-an-identity-test), published after the initial [MOTION exchange](https://github.com/amcnamara/research-complexity/blob/d6e7bacb91e56f137913d06173095017a4c9a86f/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-repeat/anchor.md). The supervisor measures one fixed distribution of wrong payloads at a smaller scale. Here the multiple choice of **accepting** endings and the time of the cut can even be selected after seeing the machine.

## Which endings

Keep the machine, thresholds, placement, family of uniform rows $`(A,u)`$, single deterministic configuration at cut I, full-domain requirement and paid preparation from [price.md](price.md#the-two-cuts-and-the-prices). Use [SOURCE at c84c83f65](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/crossed.md). Consider every final block $q$ for which the table is YES and at **some** active slab, meaning $`X_A=1`$, the reduced table is $`g_u`$. Then it is $`g_u`$ on **all** active slabs. Indeed $q$ ignores $D$, all unselected inputs and all unused high core inputs by the one-wire rule. In particular the two halves are equal, and any two distinct such $q$ differ already in the first half.

This includes the following $`2^k`$ explicit choices,

```math
q_T=X_T\land g_u,\qquad T\subseteq A .
```

Use the original circuit for $`T=A`$. For a proper subset, write $`P_H=\bigwedge_i H_i`$. Compute

```math
g_u \land X_T\land (X_{A\setminus T}\lor P_H).
```

The cost beyond the core is $`|T|`$ gates for the first conjunction involving the core, $`k-|T|-1`$ for the nonempty remaining group, $`h-1`$ for $`P_H`$, one OR and one final AND. The total is $`c+k+h=S`$. An empty $T$ requires no extra constant. Distinct choices differ by setting a coordinate in the symmetric difference to zero with all the others one at a one of the core. This uses the same repeated prefix. The projection-only questions $`X_T`$ in SOURCE have a different final block.

## Simultaneous claim

Take any cut after $t$ actual advances, before inspecting the next letter, with $`N-L\le t`$ and at least $m$ **whole** active slabs of the second half still unread. This includes every cut up to and including II. Write $`V_t`$ for the work span through that cut. Except for $`2^{-\Omega_M(m)}`$ original mass of rows, for all these endings and cuts simultaneously,

* Every accepting path, even with sound guesses, pays $`\Omega_M(m^2)`$ further crossings inside $`V_t`$, clipped at $m$ per edge.
* Under determinism the acceptance and at least $`2^{\Omega(m)}`$ NO words from its **same configuration at this cut** pay common edge and ordinal pairs of that total size. Each NO contains a different intact core in one of the remaining active slabs. A different set of NO witnesses can be used for different cuts or different acceptances.
* If either the span through this cut or the subsequent span on the match is bounded by $`N^C`$ for fixed $C$, the [changed-site version](price.md#only-the-address-range-is-needed) gives $`\Omega_{M,C}(m^2/n)`$ departures from sites nonblank then. The deterministic multiplicity statement holds separately for this test.

Here and below no assertion about different continuations at cut I requires their configurations to remain equal **after** they actually diverge.

### Why the exceptional mass survives

Apply [the single-slab proof](anchor.md#one-progress-count-suffices) using only the last $m$ whole active slabs. Include $t$ in the record for $`O(n)`$ bits. The unchanged prefix preceding cut I still certifies the extra gate for any donated wrong core. A narrow single payload can be substituted because changing that payload alone breaks equality of the halves. A small cut span gives immediate acceptance of a wrong intact core under whole-suffix replay. The same contradictions work with different reference and donor endings and different accepting paths. They only require different payloads, the same $A$ and the same cut.

For the stopped ray and retained-site arguments use the first half of these $m$ chosen slabs for the disjoint time counts, or change the whole last slab if that many have not yet finished. All bounds on coding and clipping from anchor.md apply with $m$ in place of $R$. For each fixed $A$ the set of short records, including the cut and named occurrence, still has size at most $`2^{m/2}`$. Each bad accepting record determines its $u$. For deterministic multiplicity count **distinct payloads per record**, allowing all paths, cuts and endings eligible for that record. Records supporting fewer than $`2^{m/4}`$ distinct payloads together cover at most $`2^{3m/4}`$ payloads. Any other record admits a donor per distinct other payload and the aligned slab distinguishes their words. There is no union bound over the number of eligible endings and no assumption that the law of a bad path is uniform.

### Which old edges and when

For any pair of distinct such endings take $t$ immediately after advancing off their first differing bit. The full second half is still unread. Both paths pay the quadratic price **after** the advance, even if arbitrarily much was already spent while holding the bit. Each of those paths has its own later span and its own deterministic NO witnesses. The distinction just passed is between two possible YES choices. A later data error in one of those NO witnesses need not precede the paid motion.

There is also an exact subtraction for the old span at cut I. Let $`\Delta`$ be the increase in the number of visited work cells from I through $t$ on the chosen branch. This is at most its intervening work moves. Since the spans are nested intervals, at most $`\Delta`$ new edges are internal at $t$. Thus on the acceptance and its common rejecting list at least

```math
\max\{0,\ c_M m^2-m\Delta\}
```

crossings after $t$ are internal to the **original** span, for a fixed $`c_M>0`$. At least $`c_M m/2`$ new work positions must be reached to escape half this old-span charge. Each run pays for its own movement through $t$ in addition. The costs at several cuts can use the very same future transitions. Nothing is added across them.

This supplies no quadratic bound on a prescribed mismatching identity column $`f_{B,u}`$ with $`B\ne A`$. [The full-domain control](controls.md#cut-i-with-a-wrong-identity-column) rejects such columns with $`O(n^2)`$ moves on the original span and expensive work elsewhere. The [supervisor's entropy comparison](https://github.com/amcnamara/research-complexity/blob/542fd85a478eee534ad59994faca965c67c4dcc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-161842-entropy.md#bounds-at-a-given-entropy) instead concerns the prescribed wrong *second* half with the same selector and a different canonical payload. Even a law that forces a linear number of distinct edges in that test does not force this quadratic sum of crossings.

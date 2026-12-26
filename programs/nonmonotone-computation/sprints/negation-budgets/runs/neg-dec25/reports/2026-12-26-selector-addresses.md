# How many mask bits preserve the matching inversion bound?

**Supervisor calculation for [reuse](../../../../../OBLIGATIONS.md), 26 December 2026.** Main revision `8a38be06a53dfe79cdd0849087f42779dbc6d9fc`. Following the [opening review](2026-12-26-043345-review.md), [SHARE](../tickets/neg-share/forest.md) preserved the joint bound with $n^2+n$ mask bits. For a specified zero extension the necessary number depends sharply on rounding the NOT budget. This hand argument is a candidate. Independent review and priority remain open.

## Claim

Use deterministic exact nonuniform Boolean DAGs with binary AND and OR, free constants and fan-out, every unary NOT charged. For bipartite graphs $G$ with $n\ge3$ vertices per shore, take the incidence word $`W_0(G)`$ of the [forest-parity circuit](../../../../../../../branches/optimal-shared-inversions-for-matching-by-forest-parity.md) on feasible graphs and the zero word otherwise. Put

```math
D=(n-1)^2,\quad q=\lceil\log_2(D+1)\rceil,\quad
r=2^{q-1},\quad t=2r-1-D,\quad
p=\min\{a:\binom{a}{\lfloor a/2\rfloor}\ge n^2\}.
```

Let $`k_*`$ be the least number of address bits for a total positive query $`Q(W_0(G),z)`$ whose designated constant addresses recover every incidence coordinate on every graph, and whose single output requires $q$ NOTs even at unrestricted size. The query sees only the word and address. Then

```math
\max(p,t+2)\le k_*\le 2+\max(p,t).
```

The upper construction has polynomial size. In particular $`k_*=D+1`$ when $`n=2^j+1`$ for $j\ge2$. Here $t=D-1$ and $`p\le2\lceil\log_2(n^2)\rceil\le2n\le D-1`$ by encoding each binary digit as 01 or 10.

## The total word

The archived circuit uses its only $q$ NOTs to decode the graphic nullity $`g(G)=|E|-2n+c(G)`$, counting isolates in the component count. This rank is nondecreasing from zero to $D$. On comparable feasible graphs of equal rank, freezing those NOT outputs leaves a positive circuit. Comparable permutation words of weight $n$ agree.

To enforce the zero extension, add a validity check to the archived two-rail construction. Even on odd components, the two forest parity rails for any edge cannot both hold. Indeed, absent forest edges can only send subsets of the singleton zero. Enlarge those messages at every round to that singleton. By positivity this only enlarges possible values. In the enlarged process each present directed edge carries a singleton after its sending subtree has been processed, by leaf induction on the parity rule. After $2n$ rounds this covers every directed edge. The original intersection of the two directions thus permits at most one value. Absent forest edges never permit one.

Cycle rails are exact on all graphs. Thus the retained-edge rails $`(P,B)=(C\lor Y_1,\neg C\land Y_0)`$ are disjoint, and $P$ is contained in $G$. The negated cycle rail here is already available. Alongside the archived ordinary circuit, check that its answer is a permutation contained in its input, using row and column tests and edge implications. Dualize this check as well, swapping rails for negations. Its positive acceptance wire on $`(P,B)`$ is bounded by acceptance on the complete pair $`(P,\neg P)`$. Hence acceptance implies feasibility. On feasible graphs the archived proof gives complete rails and a valid answer. Conjoin this acceptance wire to each output. The extra check costs $O(n^3)$ gates and no new NOTs.

## Lower bound

Distinct edges are distinguishable in both directions by graphs consisting of a single perfect matching, since $n\ge3$. Hence the designated addresses are incomparable. Each address of weight $j$ belongs to a fraction $`1/\binom{k}{j}`$ of maximal Boolean chains. These events are disjoint, giving $k\ge p$.

By [Markov's inversion theorem](https://www.mathnet.ru/eng/dan22436), requiring $q$ NOTs at unrestricted size needs at least $r$ falls on an increasing chain. The first fall starts on a feasible graph because the zero word lies below every word. All later graphs are feasible. Extend this segment at fixed endpoint graphs to start with address zero and finish with address all ones. The projections force initial value zero and final value one on permutation words. Thus $r$ falls require at least $2r+1$ changes. At most $D$ steps change the permutation, by the rank observation, and at most $k$ change the address. This proves $k\ge t+2$.

## Upper bound

Reverse the [facet deletion chain](../../../../../../../branches/the-inversion-cost-of-returning-a-perfect-matching.md#a-chain-for-every-possible-choice-of-witness). Its $D+1$ successive permutations are pairwise distinct since each deleted edge is permanently unavailable. Start at one, take $r$ falls by advancing the graph, and separate them by $r-1$ rises. For the first $t$ rises turn on one new mask bit at fixed graph. For the rest advance the graph. This uses exactly $D$ graph advances since $`0\le t\le r-1`$.

For each planned one, conjoin its $n$ selected incidence wires and its already enabled mask bits. OR these terms. No planned zero satisfies any term. Different permutations are incomparable, and the only repeated permutation at a zero and a one occurs just before and after a mask rise. This produces the requisite $r$ falls.

Use two control bits. Gate this pattern with the first and a projection circuit with the second, then OR them. Share $`\max(p,t)`$ other bits. For projections use distinct equal-weight codes on the first $p$ bits, conjoining each coordinate with the ones of its code and taking the OR. The two exclusive settings suffice for the chain and the designated addresses. Every other setting also has a defined value. The resulting positive query uses polynomially many gates.

**Scope.** A shorter address can destroy this unrestricted inversion lower bound. Whether a smaller NOT budget then suffices at polynomial size requires a separate circuit argument. CHAIN is testing adjacent nullity levels. The [finite check](selector_addresses.py) covers the alternating schedule and its positive terms on abstract distinct permutation labels only.

## Staffing and review boundary

The original eight assignments all reached their roster checkpoints. [CHECK](../tickets/neg-check-calls/review.md) confirmed the fixed-template signed-call inequality at `4ea374e7852e83c010466d04f5c8ce75a1f64b42`. This does not exclude target-dependent rewrites. The same designated reviewer recorded a separate freeze before release of the [prefix claim](../tickets/neg-host/prefix.md) at `8a38be06a53dfe79cdd0849087f42779dbc6d9fc` for `neg-check-prefix`. Use that default parent pin. The later all-relevant middle-band construction is outside that verdict.

Retain the tests of common wiring across widths, polynomial resynthesis, simultaneous randomized recovery, correction under overlap, exchange under full soundness and the comparison of host quantifiers. None of the cross-program suggestions inspected supplies the required Boolean DAG cost conversion. The original admissions cutoff of 10:20:58 UTC and soft review of 12:20:58 UTC stand.

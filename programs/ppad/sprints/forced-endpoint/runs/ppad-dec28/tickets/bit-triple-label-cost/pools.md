# Three hidden names force at least three times the leading bit cost

**Candidate for [alternative](../../../../../../OBLIGATIONS.md).** Let $N=2^n$ with $n\ge2$. A hidden set $S$ consists of three distinct $n$-bit words. A call names any Boolean function $f$ of a **single** word and receives one bit in $`f(S)`$. Different calls may use different witnesses. Repeating a function gives the same reply. The choice of function may depend on all previous replies and on failed candidate verifications. Require deterministic success for every $S$ and every legal total reply rule for $S$. Allow arbitrary computation and no other information. Each membership test and each final candidate counts once toward $L$.

If $`1\le L\le N-3`$, the worst-case number of calls obeys

```math
q\ \ge\ 3\left\lceil\log_2(N/L)\right\rceil-2
=3(n-\lfloor\log_2 L\rfloor)-2.
```

Thus with $`L=n^2`$ and $`n\ge5`$ the answer to the proposed dichotomy is a **fixed linear excess**. The lower bound $`3n-6\log_2 n-2`$ excludes $`n+o(n)`$ even with full adaptivity. For example, $`q\ge2n`$ for $n\ge32$, by evaluation at 32 and monotonicity of $`n-6\log_2 n`$ thereafter. With $`L\ge N-2`$ one can hit every triple with zero calls, covering $n=2,3,4$ under the same budget.

## Proof including failed tests

The following form works for a hidden set of any size $k\ge1$ in a universe of $N$ words. Suppose

```math
L+k\le N,\qquad L\,2^t\lt N,\qquad q\le kt.
```

Keep $k$ lists of distinct possible names, called pools. Initially **each** is the whole universe. Give each pool a budget of $t$ fresh questions. Keep a record of the exact questions already answered and a list of all tested names. Reject every proposed name, counting any final candidates in that list as well.

* For a repeat give the recorded reply and leave all pools alone.
* For a new question choose any pool with budget left. Return a more frequent value of $f$ on that pool, settling ties deterministically. Retain in that pool just the names giving that value. Spend one unit of its budget. Other pools do not change.

There is always a budget available when needed, and every pool retains at least $`N/2^t\gt L`$ names. For each question some designated pool consists entirely of witnesses to its recorded answer. Subsequent restrictions preserve that fact.

Select one name outside the tested list in each final pool. These choices **may coincide**. Their union has size at most $k$. Fill it out to exactly $k$ distinct names outside the tested list, possible since $`N-L\ge k`$. This one set $S$ realizes every failed check and all the witnessed replies. Define one total rule by the record on queried functions and by evaluation at any fixed member of $S$ elsewhere. Replaying from the start on this $S$ and this rule gives the same deterministic path. Thus the decoder fails. The argument also applies at every prefix, so even bounds guaranteed only on legal histories are respected.

With $`t=\lceil\log_2(N/L)\rceil-1`$, success requires $`q\ge kt+1`$. This proves the displayed triple bound. The adverse transcript can use one fixed witness for each of $k$ successive blocks of *fresh* calls. Repeated questions even across blocks keep their recorded values.

## Controls for witness consistency

**Persistent adverse witness.** If one hidden member $x$ supplies every reply, the exact threshold for $`L\le N-3`$ is $`2^q L\ge N`$. Along the all-negative verification continuation for $x$, the candidates must include $x$. Otherwise two other untested names complete a triple containing $x$ that realizes the failure. At most $2^q$ lists therefore have to cover all $N$ names, proving necessity. Conversely partition the names into at most $2^q$ groups of at most $L$ and ask for the group bits at the fixed witness. A supplied valid name would instead cost one candidate and zero calls. Neither a proposal awaiting verification nor an arbitrary off-promise reply supplies a certified name.

**Disjoint triples.** Counting only disjoint triples gives $`2^q L\ge\lfloor N/3\rfloor`$, as in [the earlier comparison](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/unrestricted.md#quantitative-statement). On a known family of disjoint triples this threshold actually suffices. Encode a group of at most $L$ triples by the same bits on all their members and try one representative per triple. The full family does not offer that grouping.

**Many triples, no common name.** On each five-set $D$ take all ten triples. Any two intersect, the intersection of all ten is empty, and a question has precisely one answer legal simultaneously for all ten, the majority value on $D$. Follow these majority answers and collect up to $L$ names along the negative continuation. If fewer than three names of $D$ are listed, choose three outside the list as the actual hidden input. Thus every such path must capture at least three of its five names, even when verification can succeed early on other triples of the same five-set. A path can be truncated at the budgets and extended arbitrarily if infeasible. Any five-set allegedly missed still provides a legal input for its entire path. Counting gives the independent inequality

```math
2^q\sum_{j=3}^{5}\binom Lj\binom{N-L}{5-j}\ \ge\ \binom N5.
```

For a simpler estimate, on a uniform ordered sample of five different words the probability that three specified positions fall in a list of length at most $L$ is at most $`(L/N)^3`$. A union bound over ten choices gives $`q\ge3\log_2(N/L)-\log_2 10`$. The pools give a sharper constant. Both arguments allow interleaving verifications. The five-set method illustrates why insisting on the **same** witness across calls weakens the adversary.

**Full supports.** The stream of witnessed bits need not give the set of patterns attained on any two coordinates. A full support on a pair reveals up to four occurrence indicators, including absences. In contrast a returned bit on a mixed Boolean function discloses no absence. The [adaptive pair-support formula](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/observations.md#the-number-of-adaptive-probes) for $`L\le N-3`$ is $`\max(1,n-1-\lfloor\log_2 L\rfloor)`$ without free unary supports. The pivot there uses the entire set of patterns conditional on a bit. Asking separate witnessed bits cannot assume those answers. Even jointly revealing a pair at **one** witness has a different meaning from revealing all pairs attained.

## What this does and does not price

For Boolean functions, a freely chosen answer on disagreement is exactly a witnessed bit since both values occur. This equivalence holds separately per function. It imposes no common witness for several output bits. The [earlier loss of uniqueness](https://github.com/amcnamara/research-complexity/blob/0487b29d9af009e369577ecd3f0e7ad13e453935/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-global-symbols/names.md) concerned a different family, on which all inputs intersect pairwise. Here the family includes disjoint triples. The common rule on a five-set does not serve all triples of the universe.

The [locality-one realization](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/observations.md#model-and-realization) prepends a red bit. With source $s$ and red labels $u,v,z$ it has edges $`s\to u`$ and $`z\to v`$. It realizes all the triples. With the actual graph description available the successor of the source already gives $u$. The lower bound only concerns the specified hidden-label interface. It does not price physical gates, unrestricted time, the cost of encoding arbitrary functions or growing answer counts in printed circuits.

## Verification

[Pools.lean](Pools.lean) checks the stronger general statement `obstruction` for a bounded adaptive tree with arbitrary functions, candidate tests and an early stop. A final list is represented by successive attempts, which terminate on a hit. `restrict` spends a unit on a fresh call. `representatives` and `enlarge` choose untested representatives and pad to the exact hidden cardinality. `adverse` returns one set and one total legal rule producing failure in the original tree, preserving the previous record even on repeats. The statement applies to any universe listed without duplication. Lean 4.19.0 reports `propext` and `Quot.sound` for `restrict`, with `Classical.choice` also used by `representatives`, `adverse` and `obstruction`. No other axiom is reported. The logarithmic substitution, controls and model comparisons are hand deductions.

From the root run

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-triple-label-cost
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Pools.lean")
python3 -B -Werror "$d/controls.py"
```

[controls.py](controls.py) checks mutual edges for all 5,580 triples through width five, verifies the common-answer and hitting rules for all 14,336 five-set and Boolean function pairs on eight names, counts the five-sets hit at each list size there and checks the integer substitution through width 1,024. It does not enumerate adaptive decoders.

## Closest comparison

Chung, Graham and Leighton, [*Guessing Secrets*, 2001, pp. 1–3](https://fanchung.ucsd.edu/ron/papers/01_06_guessing_long.pdf#page=1), study the same type of question and aim for an intersecting family of possibilities. Alon, Guruswami, Kaufman and Sudan, [Theorem 12, p. 13](https://people.seas.harvard.edu/~madhusudan/papers/2002/noga-journ.pdf#page=13), also explicitly give a small hitting core. Their [Proposition 14, pp. 14–15](https://people.seas.harvard.edu/~madhusudan/papers/2002/noga-journ.pdf#page=14) keeps copies of a maximal intersecting family alive to prove a lower bound for the stronger stopping condition. The five-set argument above adapts that counting idea to the weaker list requirement. A list can hit every triple in several different copies. Their inference that only one copy may remain cannot be assumed under the present stopping rule. The pool proof does not require identifying any copy. Priority of the list lower bound is open.

# Which lower bound applies to the decision bit?

**For CHARGE.** The stronger of the two asymptotic comparisons does apply. [Thistlethwaite v3, Theorem 1.1 and Definitions 2.1–2.2](https://zenodo.org/records/25138478/files/unrestricted_gap_mcsp_beyond_2N_v3.pdf#page=2) allows a charged De Morgan **inner** circuit throughout an interval of cutoffs. Taking its full binary **outer** lower bound costs no factor here. In particular, for all sufficiently large $n$ the source implies at least $`72N/35`$ gates at $`s=n^2`$. This comparison supplies no numerical onset. Keep [Artsemyeu v2, Theorem 1](https://hexagonmath.org/pdf/2612.02342v2#page=2) for finite values. Both are external preprints.

**For MERGE.** The ordinary decision circuit needs one output. The published search construction carries more. A compact witness can take $`O(n^2\log n)`$ bits at this cutoff. The [CSLib Frontier implementation](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L165-L184) actually uses $`2n^4+2n^3+5n^2+n+1`$ bits per state. A bound for producing these states needs a separate necessity argument for an arbitrary decider.

## Fixed target and predictions

At [launch revision](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/hardness-magnification/STATE.md) the [endpoint](../../../../../../OBLIGATIONS.md) concerns $`N=2^n`$ raw table bits and an implicit threshold $`s=n^k`$ for one fixed positive integer $k$. Let $`F_{n,s}(T)`$ test whether the function with table $T$ has size at most $s$, and write $`C_{n,s}`$ for the size of the smallest circuit computing this one bit correctly on **every** table. Both levels use a shared DAG with free inputs, wire reuse and output selection. Each binary AND or OR, unary NOT or nullary constant costs one. Reindexing the rows by the common assignment bijection is free wiring.

Before disclosure, MERGE predicted compact children plus failure, deletion of the root witness, one price per physical gate and a missing converse from search hardness. Their test compares two coordinate orders and distinct nonempty residuals. CHARGE expected Artsemyeu to match subject to inner accounting and expected the full binary result to change the inner slice. Their test counts distinct gates lost under overlapping restrictions, checks parity and asks whether enough accepted and rejected inputs survive. These predictions were recorded on the scoped board. The respective corrections concern the literal encoding and the second inner convention.

## What the implication requires

[McKay, Murray and Williams, STOC 2019, Theorem 1.4(3)](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf#page=3) (MMW, [published June 23](https://doi.org/10.1145/3313276.3316396)). Fix $`A\in\mathrm{PH}`$ and $`s(n)\ge n`$. The input is a truth table. Output a circuit of size at most $`s(n)`$ over AND, OR, NOT and slices of $A$ realizing the whole table, or report nonexistence. Excluding circuits with **simultaneous** size $`N\cdot\mathrm{poly}(s)`$ and depth $`\mathrm{poly}(s)`$ implies $`\mathrm{NP}\not\subseteq\mathrm{P/poly}`$. Both polynomial budgets are existential on the easy side. At $`s=n^2`$ they are $`N n^{O(1)}`$ and $`n^{O(1)}`$, as for any fixed positive $k$. Section 5 uses $`\ell=s^3`$, hence $`n^6`$ here and $`n^{3k}`$ generally. The streaming statement has different hypotheses. The paper's oracle syntax and asymptotic encoding do not settle every exact charge for constants. Use the independent decision proof for the literal gate convention.

* [Sections 2.1 and 3, Lemma 3.1](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf#page=5) select a first minimum-size compatible description on ordered intervals. They AND success bits across the tree and mask the root description on failure. In a binary outer basis, combining $r$ flags costs $`r-1`$ ANDs with balanced depth $`\lceil\log_2 r\rceil`$. Masking $D$ outputs adds at most $D$ gates. Local failure need not be recoverable from a parent's description alone if the failure sentinel is read as a child circuit.
* With the **same inner relation**, projecting a search output with success flag to decision is free. Recognizing a reserved zero failure string instead costs at most $`D-1`$ ORs for $`D\ge1`$. Thus decision hardness suffices to exclude such search circuits at polynomial width. A search lower bound gives no converse by projection. Positive-input synthesis alone has no failure guarantee. An actual well-formedness and truth-table check of a proposed conventional description would have to be charged separately, even if a polynomial per row is affordable at this endpoint.
* Only the outer basis is freely exchangeable up to constants at the all-powers scale. On a single Boolean output, arbitrary binary gates can be expanded into constant-size De Morgan gadgets. This changes linear coefficients. Changing the **inner** basis can change membership. For instance two-input XOR has full-binary cost one and charged De Morgan cost four. At threshold one this already changes the answer. This example tests the general basis conversion only.

[Samuel Schlesinger, CSLib Frontier, December 27 snapshot](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L608-L738) fixes no inner oracle and proves a size-only implication. The actual acceptance equivalence is [`slice_yesSet_eq_true_iff`](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Basic.lean#L225-L229). The name `GapMCSP.yesSet` here imposes no gap. The [square slice](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Restrictions.lean#L166-L173) is this very function. The declarations `not_NP_subset_PPoly_of_yesSet_pow_hard` and `P_ne_NP_of_yesSet_pow_hard` take a natural $k$ and the following hypothesis.

```math
\forall c\in\mathbb N_{>0}\ \exists n\in\mathbb N,\qquad
C_{n,n^k}>2^n c(n+1)^c.
```

Conclusions are respectively NP noncontainment in P/poly and $`\mathrm P\ne\mathrm{NP}`$. The formal type even admits $`k=0`$. A fixed finite set of exceptional arities cannot work for unbounded $c$. The same is true for a fixed logarithmic exponent on $N$. The stronger input to the proof is uniform in schedules. Under NP containment, `exists_complexity_yesSet_le_of_NP_subset_PPoly` yields **one** positive $a$ such that for all schedules and all $n$,

```math
C_{n,s(n)}\le N a(n+s(n)+1)^a.
```

For $`k\ge1`$, use $`n+n^k+1\le 2(n+1)^k`$ and $`c=\max(a2^a,ka)`$ to recover the polynomial version (the source uses $`(k+1)a`$ instead of $`ka`$). There is a legitimate **different** varying-threshold route via `not_NP_subset_PPoly_of_yesSet_hard`. It requires beating $`Na(n+s+1)^a`$ for every $a$, allowing $`s,n`$ to depend on $a$. Simply changing $k$ while beating $`Nc(n+1)^c`$ misses this price. As an arithmetic control the array $`U(n,s)=Ns`$ obeys the uniform upper bound with $`a=1`$ yet beats every requested latter budget for $`s=n^{c+1}`$ and large enough $n$. No claim about true circuit sizes follows from this array.

## Costs that survive the comparison

The [certificate](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/Circuit/Boolean/Encoding/Certificate.lean#L167-L188) uses unary fields. Including the validity bit its width is

```math
W=1+s+(n+s)+s(3+2(n+s))=1+n+5s+2ns+2s^2.
```

At fixed positive $k$ this is $`\Theta(n^{2k})`$. [`CircuitMinMergeLanguage`](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L245-L256) checks both child flags and uses a lexicographically least **certificate within budget** on a binary prefix subcube. Invalidity propagates. The proof's bit queries therefore describe one joint witness. The [tree bound and root projection](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L542-L611) give size at most $`NW+(N-1)W(M+2)`$ when each single-bit language slice costs at most $M$. This is an upper bound with separate copies. The child state is computed once and can feed every parent bit. There is no lower bound obtained by reversing that sum.

A different [grouped oracle construction](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification/MergeTree/Circuit.lean#L20-L54) asks only bit zero at the root. For $`s\ge\max(2,n)`$ it uses at most $`1+128N/s`$ one-bit oracle gates, $`3+129N/s`$ total gates, fan-in at most $`12s^4`$ and at most $`1+\lfloor n/\lfloor\log_2 s\rfloor\rfloor`$ oracle gates on a path. At $`s=n^2`$ these give arity at most $`12n^8`$ and $`O(N/n^2)`$ gates. The query inputs include headers and repeated wires. The bound does not count wires as gates or price the oracle's internal evaluation. The [local class wrapper](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification/MergeTree/Locality.lean) requires the threshold inequalities at all arities. Use the pointwise theorem beyond the initial exceptions.

## Two sparse comparisons

1. **Artsemyeu**, [Hexagon 2612.02342v2](https://hexagonmath.org/pdf/2612.02342v2), manuscript dated December 4, 2026, Theorem 1 and Corollary 2. With $`B=(s+1)(2\lceil\log_2(n+s+1)\rceil+3)`$ and $`s\ge12n+8`$, the finite bound is

```math
422N\le210(C_{n,s}+1)+437B.
```

For $`k=2`$ this applies from $`n=13`$, with $`C_{32,1024}\ge8{,}630{,}785{,}718`$. For every fixed integer $`k\ge2`$ it gives $`(2+1/105-o(1))N`$. Both levels match. The $B$ here is a compact counting bound on the log of the accepted set, independent of the unary merge payload. The proof needs acceptance of all rank-one quadratic probes, beyond mere sparsity. Its two-corner accounting uses the ordinary AND and OR truth tables.

2. **Thistlethwaite**, [Zenodo v3](https://doi.org/10.5281/zenodo.25138478), dated December 6 and deposited December 12, 2026. Fix an integer $`j\ge2`$ and rational slope $`0<\lambda<\lambda_*`$. For all sufficiently large $n$ and **all** integer $s$ in the interval,

```math
\lambda_*=2+\frac{\log_2 7-2}{14},\qquad
\lceil n^{5/3}\rceil\le s\le 2^{n-\lfloor n/j\rfloor},
\qquad C_{n,s}\ge \lambda N .
```

Here $j$ is the paper's range parameter, independent of the threshold exponent. Choose $`j=2`$. For each fixed $`k\ge2`$, $`n^5\le(n^k)^3`$ and $`n^k\le2^{\lceil n/2\rceil}`$ eventually. The rational example is Corollary 1.3, using $`2^{14}<7^5`$. Do not substitute the limiting slope at finite $n$. At $`k=1`$ neither sparse theorem covers the threshold. Section 7's weaker requirement $`s^5\ge C_\lambda n^8`$ does not repair that case.

**Conversion proof.** Use Definition 2.2(a) for the inner circuit. Reorder wires and slots topologically in either direction. The same five operation symbols, charged gates, zero-cost input projections and freely repeated references preserve exact inner size. For the outer circuit, replace each gate by its two-input truth table, repeating a wire for NOT and using any input twice for constants. Select the output and accept exactly true. This costs at most one binary gate per physical source gate. An even sharper account passes signs and constants along wires, absorbing them into the truth table of the next binary gate, with the permitted final one-bit predicate handling the last sign or constant. Induction over gates maintains each value as a constant or a signed reference. Thus the bound already charges **AND and OR gates alone**, leaving charged NOTs disjoint. No new gate is needed for a second consumer. Replacing the inner measure by Definition 2.2(b) would require a different equivalence.

**Why the interval matters.** A result solely at the lower endpoint would genuinely change the language, even with room to change the inner basis. Take $`m=\lfloor (11/6)\log_2 n\rfloor`$. All functions of just the first $m$ variables have charged De Morgan circuits of size $`O(m2^m)=o(n^2)`$ by disjunctive normal form. There are $`2^{2^m}`$ distinct such tables. In the full binary basis at $`s_0=\lceil n^{5/3}\rceil`$ there are at most $`2^{O(s_0\log(n+s_0))}`$ tables by the same gate-list count with four opcode bits. Since $`s_0\log(n+s_0)=o(2^m)`$, some accepted square tables are rejected at the smaller cutoff even in that basis. Theorem 1.1 avoids this transfer entirely.

## What has actually been checked

* MMW is an external published result. The decision source is pinned above to `838830de9de5f4905f98a734b134628a9445ce6a`, Lean 4.38.0-rc2, [manifest](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/lake-manifest.json), Mathlib `3b556f815b813d7d43e156c4ffc2c07abb413ce0` and CSLib `b4c4db6e49352b4aafc625fd2a1e793002aca4dd` ([gate list](https://github.com/leanprover/cslib/blob/b4c4db6e49352b4aafc625fd2a1e793002aca4dd/Cslib/Computability/Circuit/Boolean/Basic.lean#L27-L54), [size](https://github.com/leanprover/cslib/blob/b4c4db6e49352b4aafc625fd2a1e793002aca4dd/Cslib/Computability/Circuit/Basic.lean#L45-L52)). The indexed historical `5e232e88` source places the final theorem at line 868. The live pin places it at 733.
* Artsemyeu's [pinned forest lemma and square instantiation](https://github.com/mrlzla/cslib-frontier/blob/c0bae7267c6d1164c334306bfbc9c1c9cf6c2f13/CslibFrontier/Computability/MCSP/SuperTwoN.lean#L1482-L1537) use $`210(C+2B+1)+17B`$, exactly the displayed right side. The [verification archive](https://mrlzla.github.io/papers/mcsp-super-2n/mcsp-super-2n-verification.zip) adds `Threshold.lean`, `exact_threshold_super_twoN`.
* In [Thistlethwaite's bundle](https://zenodo.org/records/25138478/files/unrestricted-gap-mcsp-beyond-2n-v3.zip), use `pnp-research/PnpResearch/Circuits.lean` and `IsolationGapBound.lean` lines 444–447 and 924–952, `exact_mcsp_5_3_slope_eventually`. The outer `CutSchedule` has one selector and an arbitrary predicate on its singleton output. The Lean hypothesis $`j>0`$ includes the vacuous asymptotic range at one. The simplified `ExactMCSP.lower_bound` uses `binary_exact_mcsp_5_3_slope_eventually`, with **both** levels full binary. The [second DOI](https://doi.org/10.83249/7hgq-hs18) names the same work. Its abstract alone misses the two inner conventions.
* I inspected the sources and checked the v3 manifest. The v3 proof audit (Lean 4.36.0) and Artsemyeu §6 report `propext`, `Classical.choice` and `Quot.sound`. I did not rebuild those projects or run a fresh CSLib axiom audit. No independent review or priority verdict is implied.

**Decision.** Keep the published implication. The entry barrier for a new asymptotic coefficient at the exact square slice is at least the v3 comparison. For CHARGE, test whether the same required YES family and catalog bound survive a growing sequence of restrictions, charging each lost gate once. For MERGE, test recoverability on the *joint* outputs paid for, including any argument that forces them under redesign. Neither a linear slope nor charging every tree layer independently meets the all-powers premise.

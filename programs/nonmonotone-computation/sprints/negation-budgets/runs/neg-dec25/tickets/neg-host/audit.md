# What the selected host buys

**Decision for `host`.** The pinned proof supplies the sparse seed for the [central interval ceiling](https://github.com/amcnamara/research-complexity/blob/0973310e48aeda02d2b3d6c5df159930118f523f/metrics/2026-12-25-circuits/central-bands.md). One family works before the circuit, budget and coins are chosen. The seed needs exponential size even with pointwise bounded error and zero NOTs. The near-logarithmic NOT conclusion **in the pinned theorem** is for CLIQUE. To infer it for a matching language itself one needs an additional packing argument.

## Sources and versions

* **MM**, Claude, [note 000153](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000153-matching-monotone-exponential/matching-monotone-exponential.pdf), December 2026, revision cited on December 22. Theorems 1.1 and 4.1, Proposition 4.9, pp. 1, 12, 19–20. EXTERNAL-PREPRINT. The paper includes logspace generation and one variable per available edge. PDF SHA-256 `6d7df49f87629bdc6a283bd854a0f8a8971eb80d54525a515b85e0d569451668`. Its accompanying formalization was not rebuilt in this audit.
* **CF**, Cslib Frontier [377e003c](https://github.com/cslib-community/cslib-frontier/tree/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit), December 25, 2026. External public Lean source. [Scope record](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontierResults/Entries/MonotoneMatchingExponential.lean#L30-L49) records an agent source check and excludes the logspace assertion. [Artsemyeu's transfer](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean) and `HalfCliqueNegations.lean` agree byte-for-byte by SHA-256 with the [local pins](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/graph/knowledge/artifacts.jsonl#L15). The first file also matched the default branch blob at inspection. The argument below uses CF directly. No peer review or priority finding is inferred.

Paths below are relative to CF's `CslibFrontier/Computability/Circuit`, in `Monotone/MatchingExponential` for the host and `Boolean` for the transfer. This is the source audit. Build coverage is separate.

## One graph per side length

[LowerBound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107) and `Definitions.lean`, lines 42–89, give the following order of quantifiers for `degreeThree_lower_bound`.

1. There is one sequence of bipartite hosts $`H_r`$ on two copies of $[r]$, maximum degree three on **both** sides at every $r$.
2. There are $`\kappa\gt0`$ and $`r_0`$ such that for **every** $`r\ge r_0`$ and every acyclic monotone gate graph $C$, correctness for all $`X\subseteq H_r`$ implies $`|C|\ge 2^{\kappa r}`$. The variables may name any of the $`r^2`$ pairs. The promise concerns the subgraphs, with isolated vertices retained. Input nodes count. AND and OR have arbitrary sets of earlier children, including the empty set for constants. There is one output.
3. `exists_hard_graph` actually forces this cost for separation of perfect matchings from subgraphs having a union of components with one more right than left vertex. A perfect matching cannot cross such a closed cut, so a correct decision circuit separates. The reverse inference about all no-instances is unnecessary. The dense `matching_lower_bound` alone would lose the linear exponent in bits.

The path in `Graph/` is `Expander.lean` (`expands_walk`), `BlowUp.lean` (`blowUp_hard`), `Explicit.lean` (`exists_blueprint`), `DegreeThree.lean` (`HardToSeparate.split`), then numbering and isolated matched pairs (`Numbering.lean` and `Blueprint.hardToSeparate_graph`). A fixed block size and finite blueprint precede every torus size. CF uses length-17 words of unit shears. MM Lemma 4.2 uses different parameters. There is no need to identify the resulting numbered hosts with each other.

## From the promise to total inputs

At length $`\ell`$ put $`r=\lfloor\ell/3\rfloor`$. Give each left vertex three fixed slots, enumerating its actual neighbors injectively and leaving any unused slots empty. A slot contributes an edge just when it names one and its bit is set. Ignore the remaining $`\ell-3r`$ bits. Let $`g_\ell`$ test perfect matching of the resulting graph. This is a total monotone function. The host table uses $`O(r\log(r+2))`$ advice bits. A dense adjacency matrix with fixed zeros and slot wires, followed by polynomial-time bipartite matching compiled into a circuit, gives **one fixed polynomial size bound** for unrestricted gates. This uses no uniform generation. The selected sequence in `HalfCliqueMatching.host` is a classical choice. The theorem type supplies no complexity bound for that choice.

For any zero-NOT test of size $s$, `NegationTransfer/Monotone.exists_monotone_of_isTest` preserves the program size bound. In `Circuits/OfCircuit.lean`, lines 108 and 169, add $`\ell`$ input nodes to the gate graph. Label each active node by its actual pair. Empty slots can read a diagonal pair and padding can read any pair once $`r\gt0`$. On $`X\subseteq H_r`$, the decoded set is exactly $X$ by coverage of every host edge. Even if the circuit internally uses the spare bits, total correctness permits these values. Thus

```math
s+\ell\ \ge\ 2^{\kappa r}.
```

For $`r\ge4`$, $`\ell\le3r+2\le r^2`$. Absorbing that polynomial gives $`s\gt2^{\lfloor \ell/c\rfloor}`$ for one integer $`c\gt0`$ and **all sufficiently large lengths**, in particular every large $3r$. For a literal one-bit-per-edge encoding, zero-fill the unused slots in the other direction or wire each named edge to its unique input. A lower bound transfers since a small edge circuit would give a slot circuit by wire selection. The host must eventually have a perfect matching (otherwise constant zero suffices), so $`r\le |H_r|\le3r`$. These actual edge counts need not hit all integer lengths. A list of endpoint names supplied as part of the input is a different representation.

A local certificate uses $r$ parts and alphabet $[3]$. The **relations** are fixed with the host. A **word** may depend on the input. Part $u$ choosing slot $a$ demands its bit, and the ordered pair test against $(v,b)$ demands that $(u,a)$ exist and that distinct rows name distinct partners. Self-tests enforce existence even for one row. The resulting injection of $[r]$ into itself is a permutation. Conversely any perfect matching provides the word. Empty slots must be checked even when their bits are one. With one vertex and no host edge, omitting existence would accept a spurious certificate. This is `LocalMonotoneCert` with part exponent one and alphabet bound three, including ignored bits.

## What randomization changes

In CF a test has one output, arbitrary fan-out and depth, binary AND and OR, charged constants, free input and output wires, and no NOT. A circuit may additionally use unary NOT, charged at any position. A finite probability vector is independent of the input and indexes whole circuits. Every outcome obeys size $s$ and NOT budget $q$, even at weight zero. For each input, the total weight correct there is at least $2/3$. No common correct outcome is assumed. Free Boolean constants would cost at most two extra shared gates. Unbounded-fan-in Boolean AND and OR could be expanded at cost $O(s(s+N+1))$ on $N$ bits after deleting duplicate incoming wires, preserving $q$. This does not cover arbitrary monotone real operations.

[PackedNegations](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L181-L208) requires an exact projection of an OR of $b$ independent copies of a seed $g$ with $g(0)=0$. Each target coordinate reads one bit or a constant. Repeated reads are allowed. Put

```math
t=1024(N+1),\quad R=t2^q,\qquad V=R(s+q+1)+40(R+1)^3+6.
```

If $g$ has no exact test of size at most $V$, then $`b\le6(2^q-1)`$. The quantifier that matters is **one sample for the whole cube**, chosen before restrictions.

* `SignedSampling.exists_vote_gap` supplies $t$ draws with replacement whose yes vote count exceeds every no vote count by at least $t/6$. `SignedTranscript.exists_signed_decomposition` writes each output as the difference of counts of $`2^q`$ positive and $`2^q-1`$ negative tests, each costing at most $s+q+1$. Denote the positive and negative sums over the sample by $P,T$.
* With earlier blocks rejecting and later ones zero, some yes and no fillings of the fresh block have $`P_{\rm yes}\le P_{\rm no}`$. Otherwise a monotone threshold of the positive votes is exact on this block, costing at most $V$ by `SignedMargin.isTest_vote` and two shared restriction constants. The gap forces $`T_{\rm no}\ge T_{\rm yes}+t/6`$. The yes filling dominates the previous zero filling, so monotonicity of $T$ charges at least $t/6$ to each rejecting update. Now $`T\le t(2^q-1)`$ gives the bound. Comparing the two fillings by coordinatewise order would be unjustified.
* In particular, project the seed to **itself** with $b=1$, $`N=\ell`$, $q=0$. For large $`\ell`$, $`g_\ell(0)=0`$. Then $`V\gt2^{\lfloor\ell/c\rfloor}`$, forcing $`s=2^{\Omega(\ell)}`$ also for pointwise randomized zero-NOT circuits. This deduction uses no lower bound against a particular input distribution. Success only on average could hold for a constant under a point mass.

## Where the near-log bound lands

[HalfCliqueNegations](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueNegations.lean#L215-L285), `CliqueMatchings.parameters` and `CliquePacking.packs_clique` apply to $`N=\binom m2`$ unordered edge bits. Write $`L=\lfloor\log_2 N\rfloor`$. For each size exponent $A$, `PackedSize.asymptotic_of_packed` first picks a fixed positive $d$ so $`\ell=d(L+1)`$ absorbs $V$ for $`s=N^A`$ and $`q\le L`$. Larger $q$ already suffices. At these lengths the construction has $`b=a^2 J`$ blocks with $`N\le K(L+1)b`$ for a constant $K$. Here $a$ counts groups per side and $J$ counts induced matchings. For $S$ positions, $`E\le2\ell`$ colors, $p$ parts and alphabet size $h$, it pays

```math
2\ell+p+2E+1\le k,\qquad 3aS+J(ph+2E+1)+k\le m.
```

Each flag edge names at most one block coordinate by endpoint injectivity. Crossed endpoints inside one matching cannot read another flag. Color bounds force a control vertex, controls agree on one matching, and full occupancy plus same-side group consistency recovers one word for **one** block. Filler slots implement the larger clique size. These are the `flag`, `has_control`, `full_slots`, `recover` and `realize_clique` checks. The construction is a proof projection and has no cost requirement for finding the host.

For every integer-valued $k(m)$ eventually exceeding every constant multiple of $`\log_2 m`$ with $`2k(m)\le m+1`$ eventually, and every natural $A$, there is $D$ such that for all sufficiently large $m$ and every finite distribution as above for CLIQUE of size at most $`N^A`$,

```math
\lfloor\log_2 N\rfloor\le q+\lfloor\log_2\lfloor\log_2 N\rfloor\rfloor+D.
```

The constant and onset precede the distribution. `clique_negations` uses linear parts. `halfClique_negations` also applies via the looser cubic allowance for either rounding of half. Neither allows a free output complement or merely expected budgets in its statement. This is a restricted circuit result. The separate dense matching problem has $`r^2`$ edge bits, so a direct host restriction there gives exponential cost in the square root of the bit length at zero NOTs.

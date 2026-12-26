# Fewer inputs for an unrestricted real coefficient gap

**UNARY decision · candidate for independent review · [simulation](../../../../../../OBLIGATIONS.md).** The count chain alone admits a width-eight, bounded-occurrence CNF with $`\Theta(n^2\log n)`$ variables **and** clauses. Its minimum real Nullstellensatz mass at unrestricted degree and support is $`2^{\Theta(n)}`$. It has an explicit degree-eight integer proof of polynomial binary length on exactly those inputs.

The change is to route the activity bits through switches that preserve their sum. Deleting edges in a direct matching link fails even if a sparse graph expands well. Binary addresses keep the complete logical graph and already save variables, but leave large clauses and many of them. The routed construction also reduces the indexed CNF length below cubic. Its lower bound needs control of observations on the actual wire bits.

## Ledger and scale

Use the [pointwise ledger](../../../../../../STRATEGY.md). A term is an input clause violation times any conjunction of additional input literals of either polarity. Drop conflicting cubes and repeated literals. A single list with fixed coefficients sums to one on **every** Boolean input. Its mass is the absolute coefficient sum. Merging identical cubes and keeping any legal source can only decrease mass and support. Let $`L_{\mathbb R}`$ and $`L_{\mathbb Z}`$ denote the minima over real and integer proofs. The integer minimum equals the least number of signed unit terms. All auxiliary wire bits below belong to the input CNF. There are no proof extension variables and no promise on the input.

For $`n\ge2^{24}`$ use $`D=\lfloor n/(64\cdot4097)\rfloor`$ and $`q=\lfloor D/8\rfloor`$. The estimates are

```math
 2^{q/2}\le L_{\mathbb R}\le L_{\mathbb Z}\le O(n\log n\,2^n).
 \qquad (1)
```

| Resource on the same CNF | Routed chain |
| --- | --- |
| Input variables $N$ and clauses | Each $`\Theta(n^2\log n)`$ |
| Width, maximum occurrence | At most eight and at most 320 |
| Indexed input bits $B$ | $`\Theta(n^2\log^2 n)`$ |
| Binary integer proof | Bare violations, degree eight, $`\Theta(n^2\log n)`$ terms |
| Largest absolute coefficient | $`2^{n+1}`$ |
| Binary proof bits including sources and names | $`\Theta(n^3\log n)`$ |

With fixed-length indices both minimum log masses are

```math
 \Theta(n)=\Theta\left(\sqrt{N/\log N}\right)
           =\Theta\left(\sqrt B/\log B\right).
 \qquad (2)
```

This is an improvement in input cost over the [complete cut chain](../ge-unary-real/result.md) at `fbc855ab75ebca642c8c15cd997e08b90a68e724`, where $`N=\Theta(n^3)`$ and the log mass is $`n+O(\log n)`$. We give up that leading constant in the layer parameter. The companion [structural ceiling](digits.md) shows that (2) is within a square-root logarithmic factor of the maximum log mass for any family with bounded literal occurrences in the binary list and a bounded number of signed powers of two per coefficient. The construction has a logarithmic overhead in total terms and coefficient bits compared with the necessary quadratic and cubic counts in that note for bounded-width single-power lists.

## Explicit formula and proof

Put $`M=2^{\lceil\log_2(8n)\rceil}`$, $`m=\log_2 M`$. The [link specification](transfer.md) uses $2n$ fresh activities per layer with sum $`C_i`$, $`C_0=n+1`$. For $`1\le i\le n`$ take lists with totals $`C_{i-1}+n`$ and $`2C_i`$, where the latter uses two positions with the **same bit** for each activity. Finish with $`C_n`$ and $n$. In each list constants give that many ones, and zeros pad to $M$. Use $512$ consecutive [Beneš networks](slice.md) from each left list, with a fresh raw bit on each row output. For every switch forbid each assignment on its distinct nonconstant bits for which the sum of the inputs differs from the sum of the outputs. At the end forbid each mismatch of a final wire with the corresponding right bit or constant. Every row output can be assigned freely by a competing proof's input. There are no switch-setting variables.

Weight each such violation by the local signed difference, input minus output, or final wire minus right target. This expresses the local difference pointwise, even when it is two or minus two. Adding over one link cancels every internal wire, leaving its total difference. Use

```math
 1=\sum_{i=1}^n 2^{i-1}(C_{i-1}+n-2C_i)+2^n(C_n-n).
 \qquad (3)
```

Replace **every** raw bit by parity on two private bits. Forbid every full preimage of each raw forbidden pattern. Its indicator is the sum of its preimage indicators on every input. Keep the same coefficient on each preimage in (3). This gives the CNF and its binary proof and establishes unsatisfiability.

The exact variable count after lifting is

```math
 N=2\big(2n^2+(n+1)512 M(2m-1)\big).
```

A switch with four variable wires has ten forbidden patterns, each with sixteen preimages. Switches simplified for constants use at most this many clauses. Each equality uses at most eight. Each wire meets two switches or a switch and an equality. An activity meets at most one switch and two equalities. Thus the maximum occurrence bound is 320. Distinct switch gates use distinct pairs of fresh outputs. In particular the interior full switches give the stated lower counts even after collection, and the last link has full switches with difference two. Geometric summation proves the upper mass in (1). In at least half the links the coefficients take $`\Omega(n)`$ bits each. All names take $`O(\log n)`$ bits. The list can be generated in polynomial time by enumerating the local tables in fixed wiring order. In formal twins, replacing barred factors by complements successively and recording the equation multiples costs at most a constant number per term and preserves degree eight by multilinear uniqueness. In any competing proof Boolean and complement equation multiples vanish on evaluation. The lower bound already charges its input terms.

## From the signed wire test to arbitrary refinements

Here are the dependencies of the lower argument, including the step that permits unrestricted support.

1. [The slice estimate](slice.md) at `225ec90248080657951072f4737a76a0d2d15358` controls the product of observations inside independent routings, even when each internal bit comes from a position depending on a whole permutation. With $k$ observations, the contribution at degree $j$ for $`j\ge\max(8,8k)`$ to conditioning on a prescribed endpoint in a matched slice is at most $`2^{-250j}`$. Keeping only the endpoint totals would miss the internal observations.
2. [The signed transfer](transfer.md) at `53d980c6d62e991edf32a5d1515cb1360507409f` retains the activity law with $`c_i=n+2^{-i}`$. It uses one truncated kernel per link, a quadratic interpolation grid for the squared norms, the terminal displacement from $n$ and Cauchy on odd and even links. Equations (8)–(9) there give a normalized law on the raw assignments. Every raw sign moment of width $`s\le q`$ has absolute value at most $`2^{s/2}`$. Every raw violation refinement on $`s\le q`$ bits has absolute value at most $`2^{-249D+s/2}`$. This holds despite the common activities in neighboring links.
3. Use [the Walsh completion, (2)–(3)](../ge-unary-real/count.md) at `fbc855ab75ebca642c8c15cd997e08b90a68e724`. Preserve the sign moments through $q$ and put all higher ones equal to zero. This is a normalized signed law by the character basis. Every raw cube on $s$ bits is a sum of $`2^s`$ signed characters with coefficient magnitude $`2^{-s}`$, hence costs at most $`2^{q/2}`$ at **any** width. On $`s\le q`$ the original prices are unchanged.
4. Given each raw assignment under this last law, take independent uniform parity words with those decoded values. A cube fixing $s$ entire pairs and one bit in each of $p$ further pairs has price $`2^{-s-p}`$ times the price of the decoded complete pairs. A lifted violation forces a raw violation among these complete pairs. For $`s\le q`$ its absolute price is at most $`2^{-249D-s/2-p}`$. For $`s\gt q`$ it is at most $`2^{q/2-s-p}`$. Both are at most $`2^{-q/2-p}`$.

Apply this one law to an arbitrary real equality and use the triangle inequality. This proves (1), even with exponentially many small real coefficients and tests on unrelated wires. All functionals may be taken rational. In (3) of [the slice estimate](slice.md) the coefficient-space projection onto the kernel of an integer matrix has a rational matrix, by a rational basis and its Gram inverse. No efficient construction of the dual is needed.

## Where compression stops

* [Direct links and addresses](star.md) at `188afb6e1f3aeea477775043051655f04adf5cb9` locate the first failed identity at the saturation of one fresh port, (5) of [the unrestricted comparison](../ge-unary-real/count.md). Condition on the $d$ distinct neighboring right activities all being zero. The layer law gives this cell weight at least $`8^{-d}`$ through $`n/2`$. A cut telescope and binary search for a forced earlier ascent give peak at least $`2^{-O_b(d+\log n)}`$ for any extension at fixed parity length $b$. Exponential decay thus costs a cubic number of private inputs on this type of direct subgraph. The isolated two-copy component has an actual constant-mass proof, a stronger adverse control than failure of the proposed law alone.
* The argument adapts [the local obstruction](../ge-lift-sparse/neighborhood.md) at `4d54e0844204dbe80c1a12c5705a0de787a8351b`. [The three-permutation graph](../ge-lift-alphabet/sparse.md) at `b9c28955f0ccf98774c1e5fccd3772daf8434cd0` and [Biswas and Nenadov v2, Theorem 1.1](https://arxiv.org/pdf/2506.07700v2#page=3) address fixed demands. Even many unique neighbors do not exclude the positive all-off cell for a permanent port with a short neighborhood here. The [communication compression](../ge-lift-sparse/handoff.md) at `65a6042a454007e52b70f0a897d02b78c4a2b5ce` shares physical inputs behind a dense logical graph. Its local observations and communication accounting differ from the explicit clause and proof costs here.
* The [address calculation](../../reports/2026-12-26-062058-ports.md) at `b3788bc41e1a5b2d212d3f32ed863d4c45555867` keeps the full logical graph. The marked records in [star.md](star.md) upgrade its disjunction to real mass at least $`2^n`$, with the same $`\Theta(n^2\log n)`$ variables as the routed formula. The address scheme has logarithmic width and still enumerates at least a cubic number of pairs across the chain.
* [The digit bound](digits.md) at `5f710a85abd2f5ccf25db1d9b21f5934e8559c4b` requires quadratic literal cost across signed powers of two even under reuse. On this chain the reduced function through link $i$ is $`1+2^i(n-C_i)`$, with $4n$ essential lifted bits. Separately, a network routing each individual label to a uniform destination needs at least $`(M/2)\log_2 M`$ binary switches by the path entropy calculation in [slice.md](slice.md). Together these explain the two factors in the input count for the present implementation. General optimality of the logarithmic overhead remains open.

## Deletion-minimal corollary and limits

Apply [the two-switch construction and projection](../ge-unary-minimal/guard.md) at `07d9b0556f5c79d29b874987d13bdcb34668677d` to the lifted CNF. Each clause is nonempty, on distinct bits, and has width at most eight. Its restriction setting all new bits to one sends every refined violation to zero or one old refined violation. This preserves the lower bound with **factor one** at arbitrary support, degree and real coefficients. The private assignments there establish deletion minimality. Its upper calculation with zero slack costs at most three copies per old term plus linearly many constant-width units. Input variables and clauses stay of order $`n^2\log n`$, width is at most ten and the binary integer proof has degree at most fourteen with the same asymptotic bit and mass bounds. High occurrence of common guards is allowed in this corollary.

The [regular-family estimate](../ge-unary-regular-mass/window.md) at `0ae1ab01ce111df557488fa171a840027eccaefa` needs local absolute cell sums and specific splitting conditions. We use the direct sign bound instead. We do not infer the previous exact regularity, short Resolution or unary Sherali–Adams proofs. These are structural results on a proof system. No computational hardness of finding a failed clause follows.

## Comparison and priority

[Göös et al. v3, §2.5 question 3](https://arxiv.org/pdf/2205.02168v3#page=10) ask about the unary simulation of integer Nullstellensatz. [Braulov, Filmus and Smal v1, Theorems 3.4 and 4.1](https://arxiv.org/pdf/2612.37676v1#page=12) already credit the qualitative Signed versus Weighted Hitting separation to Cavalar, Göös, Riazanov, Sofronova and Sokolov. See [the attribution audit](../ge-synth-attribution/decision.md) at `033477b19e7c06245d2250c02f0a6a6414aa0d91`. No priority claim for that qualitative result. [Potechin and Zhang, ICALP 2024, Definitions 5–9 and Proposition 12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=4) supply the total coefficient framework and the dual method. For [their §4 question 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13) the construction is an engineered CNF separating polynomial minimum monomial count from exponential minimum absolute mass in $n$. The lower bound continues to hold for tiny fractional coefficients on an unrestricted list.

The routing and harmonic ingredients are classical. Compare [Nassimi and Sahni](https://doi.org/10.1109/TC.1982.1675960), [Filmus](https://doi.org/10.37236/4567) and [Filmus and Mossel](https://doi.org/10.1007/s00440-019-00900-w) with the specific locators and self-contained derivations in [slice.md](slice.md). The candidate contributions here are the observation estimate, its interpolation and composition on repeated activity names, the resulting quantitative CNF comparison and the general real replacement in [digits.md](digits.md). Priority for these remains unresolved.

Search included the shared program records, historical records, semantic paper and program matches, the offline academic graph and public primary texts. Terms included sparse matching, permutation networks, harmonicity on slices, signed and weighted hitting, coefficient mass and signed binary digits. The historical vectors were stale, so historical matches used lexical search. The 10 November 2026 S2AG CS snapshot covers citing years from 2020. Its citing counts for the routing and two slice papers were 12, 29 and 12. For the Göös et al. preprint and journal pair the matched record had 42 citations and 67 references. The Potechin–Zhang preprint had one citation and 27 references, with separate OpenAlex links for the ICALP DOI. Preprint and journal records can overlap. The matching preprint had 30 references, its journal DOI did not resolve locally, and no S2AG coverage was available for the December Hitting preprint. Crossref links stop in July 2026 and local arXiv metadata extends through 25 December. Two broad title searches exhausted the local database scratch allowance. Direct identifier lookups and primary-source checks succeeded for the routing and harmonic comparisons. These gaps preclude a novelty conclusion.

## Reproduction and next decision

The [formula generator](cost.py) emits the clause and proof coefficient together. It checks every assignment of all nine local table types including parity preimages, then verifies cancellation of each nonconstant wire and the constant term. With two networks per link at $n=1,2,3$ it also enumerates and checks distinctness of all 11,816, 50,988 and 176,464 clauses respectively. With 512 networks at $n=1$ it counts 81,924 variables and 3,275,816 clauses with peak occurrence 320. These small cases check the construction only. Each linked note distinguishes its exact finite checks from the uniform hand proof.

[Cost.lean](Cost.lean) verifies (3), the signed quadratic-form inequality used between odd and even links, the finite character average, the two price regimes after parity, and the implication for real mass. Across the five files all 18 named theorems passed with Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and only `propext`, `Classical.choice` and `Quot.sound` reported. The full result is a hand proof with partial formal coverage.

From this directory in the shared checkout run

```sh
set -e
dir="$PWD"
for helper in star slice transfer digits cost
do
  python3 -B "$helper.py"
done
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for step in Star Slice Transfer Digits Cost
do
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$`dir/`$step.lean"
done
```

**Next decision.** Seek statement-first independent review of (1) on the switched CNF. The most sensitive steps are (7) in [slice.md](slice.md) with a permutation-dependent observation, and (4)–(6) in [transfer.md](transfer.md) with the odd first total and doubled right ports. A separate question is whether another link representation can remove the remaining logarithm without requiring individually uniform destinations.

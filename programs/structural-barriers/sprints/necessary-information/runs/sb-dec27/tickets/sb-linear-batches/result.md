# A maximal report gap with no pair repeated

**REUSE · candidate theorem.** Yes, including the last constraint. For every integer cap $`s(h)\to\infty`$ and every sufficiently large $h$, the [proof](proof.md) gives a family with all $h$ singletons and exactly $h$ distinct nonsingletons. There is one $`D=D(h)\to\infty`$ with $`D\le s(h)`$. Every nonsingleton contains $D$ rows and every row belongs to $D$ nonsingletons. Each pair of rows occurs together **at most once**. Nevertheless the optimal report costs are

```math
Q_B=h-o(h),\qquad Q_P=h/2+o(h).
```

Here $`Q_B`$ is for all requests and $`Q_P`$ is for the co-occurring pairs and all singletons. Their codes are optimized independently. Since sending the whole table always suffices and singletons require at least half the table, the gap is asymptotically maximal.

The supplier privately sends $h$ bits about any $`x\in[h]^h`$ before demand. The observer has the message, request and one common binary table of length $h$. The reader sees the request and the corresponding entries of $x$, then receives one report before choosing any requested row and returning its table bit. Public maps are deterministic and exact with fixed message lengths. Descriptions and computation are free. Each optimum uses one decoder across all private messages.

## What changes from the sparse construction

[The earlier family](https://github.com/amcnamara/research-complexity/blob/3ee9cf69d2f3ffdce9d34ee802b524d5fd1e154f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sparse-batches/proof.md) used independent samples and deleted high-incidence rows. That could leave repetitions or rows in no nonsingleton. The supervisor proposed lifting the cube incidence graph. Slots on the left correspond to nonsingleton requests, and rows on the right correspond to their members.

Choose the largest integer $m$ with $`n=2^{m^3}\le s(h)`$ and $`n^8\le h`$. Each base slot requests a ball of radius $`m^2`$ in the binary cube of dimension $`m^3`$. Its volume is $D$. Reserve $`t=2n^3+(h\bmod n)`$ vertices on each side. On the remaining $`H=h-t`$ vertices per side, replace each base vertex with $`N=H/n`$ copies. Independently replace each base edge by a uniform perfect matching between its two groups of copies.

1. **Fix one lift for all supplier maps.** The [without-replacement bound](proof.md#simultaneous-control-without-replacement) holds for every fixed set of slots and every support $A$ of core rows. The probability that they all miss $A$ is at most the product of their separate miss probabilities. Expand the powers in the following sum over subsets of slots, with $M(A)$ the number of slots missing $A$. The single-request cube estimate and arithmetic-geometric mean give

```math
P=\sum_{A\subseteq[H]}(1+e^{m-1}|A|/H)^{M(A)},\qquad
\mathbb E P\le4^H .
```

2. **Eliminate every repeated pair.** A repetition is a four-cycle. Each base four-cycle has one expected lift of length four. By averaging both costs choose one lift with $`P\le2\cdot4^H`$ and at most $`2n^4`$ four-cycles. The [switch](proof.md#eliminate-repeated-pairs) replaces two edges in one base matching, excluding endpoints at old distance one or three in both directions. It preserves regularity and the base projection. Every switch destroys a cycle and creates none. At most $`4n^4`$ slots are touched, a uniform cost for all supports.
3. **Use every row.** On the $t$ reserved rows take the [cyclic translates](proof.md#fill-every-remainder) of the marks $`i+D i^2`$ for $`0\le i\lt D`$. Their distinct ordered differences modulo $t$ ensure linearity. The reserved rows form one small block in the pair code. No pair crosses between components.

For any supplier map, one cell contains at least $`h!/2^h`$ permutations on **all** rows. For each index $i$, let $`A_i`$ be the rows where it can occur in that cell. The inverse permutation count gives $`\sum_i\ln(h/|A_i|)\le h(1+\ln2)`$. One report must distinguish all assignments to the indices hit by each request. Apply the bound on $P$ at the core part of each support. Its constant term pays for the missing rows since $`e^{m-1}t/h\le1`$. The [batch bound](proof.md#charge-the-full-supplier-budget) and the [single pair decoder](proof.md#one-common-decoder-for-the-pairs), with $`k=\lceil\log_2m\rceil`$, give

```math
\begin{aligned}
h-Q_B&\le \frac{h(1+\ln8)+\ln2}{m-1}+4n^4+t,\\[0pt]
Q_P/h&\le\frac12+\frac{2k+1}{m}+O\left(\sqrt{\frac{\ln h}{h}}\right).
\end{aligned}
```

Every core pair is still at projected Hamming distance at most $`2m^2`$. A uniform choice of $k$ coordinates separates it with probability at most $2k/m$. Every block has size at most $h/m$. This is how the code accounts for the remainder and all switches while retaining the original private budget.

## Related results and scope

* Greenhill, Janson and Ruciński, [v3, 28 November 2009, Lemma 5.1](https://arxiv.org/pdf/0907.0958v3#page=18), [published in 2010](https://doi.org/10.1017/S0963548309990654), give the joint Poisson limit of fixed short-cycle counts in random lifts of a fixed connected loopless base. For length four the mean is the number of rooted oriented nonbacktracking closed walks of length four divided by eight. For fixed $m$ our base satisfies their assumptions. Consequently the probability of having no four-cycle tends to a positive constant. Together with (5) of this proof and $`\Pr(P\gt8^H)\le2^{-H}`$ this would allow a sufficiently slow diagonal choice of $m$. The finite switching argument gives the displayed choice of $m$ directly, including when the base grows. No uniform Poisson approximation is assumed.
* Paredes, [STACS 2021, Definitions 6–7 and Theorem 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.55/LIPIcs.STACS.2021.55.pdf#page=3), gives spectral control during short-cycle removal under local cycle sparsity and quantitative radius hypotheses. Its output order can change. Our switches handle intersecting four-cycles while staying inside a specified matching on fixed vertex sets. We need control of individual pair projections and of the number of slots changed. The [17 February 2020 preprint](https://arxiv.org/pdf/2002.07211v1#page=4) uses a different formulation in Theorem 1.8.
* Davydov, Faina, Giulietti, Marcugini and Pambianco, [v1, 4 March 2012, Theorem 1.5](https://arxiv.org/pdf/1203.0709v1#page=4), describe the classical conversion from an ordinary Golomb ruler to a cyclic symmetric configuration at any modulus exceeding twice its length. This is exactly the remainder step. Our marks and their difference proof are explicit. The comparison uses the linked version because the [journal text](https://doi.org/10.1007/s10623-015-0070-x) was unavailable for checking theorem numbering.
* The [bounded-degree bi-hole comparison in the parent](https://github.com/amcnamara/research-complexity/blob/3ee9cf69d2f3ffdce9d34ee802b524d5fd1e154f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sparse-batches/result.md#what-the-graph-literature-supplies) explains the batch implication of [Axenovich et al., revised Theorem 1.2](https://wwwalt.math.kit.edu/iag6/~axenovich/seite/publications/media/max-deg_resubmit_final.pdf#page=2). Small empty rectangles alone do not certify cheap co-occurring pairs. The established concentration input here is [McDiarmid's bounded differences inequality](https://doi.org/10.1017/CBO9781107359949.008) (1989), as stated by [Warnke, v1, 23 December 2012, Theorem 1](https://arxiv.org/pdf/1212.5796v1#page=2). With independent inputs and change at most one in each of $q$ coordinates, either tail at deviation $`u\ge0`$ is at most $`e^{-2u^2/q}`$.

The 27 December 2026 search checked published programs, historical records, semantic paper matches, full texts, scholarly metadata and primary papers. Terms included random lifts, short-cycle switching, bipartite holes, sampling without replacement, cyclic configurations and modular Golomb rulers. The shared queue indexed the three principal comparison preprints. Both reference and citation directions were queried under preprint and publication identifiers. The snapshot covered arXiv through 25 December and S2AG CS v2 of 10 November with CS endpoints and citing years from 2020. Several reference lists were empty, the STACS DOI had no local match and the historical vectors were stale. Priority remains open.

## Verification

[The Lean file](Lift.lean) passed Lean 4.19.0 with warnings treated as errors. All eleven `#print axioms` checks used only subsets of `propext`, `Classical.choice` and `Quot.sound`. Replay from this directory with sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
file="$PWD/Lift.lean"
root="$(git rev-parse --show-toplevel)"
packages="$root/../math/.lake/packages"
(cd "$root/lean" && LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
```

The lemma `without_replacement` proves the numerical product comparison when enough rows remain. The theorem `simultaneous` derives a single outcome with both bounds in (6) from the joint avoidance inequalities, marginal budget and expected cycle bound. The theorem `choose_switch` finds an edge in the given matching that avoids both forbidden endpoint sets and strictly decreases the number of ordered rectangles. The lift law, independence across matchings, cube estimate, cycle expectation, preservation of the matchings under iteration, cyclic completion, communication reductions and limits remain hand arguments.

Run `python3 -B check.py` for the [exact checks](check.py).

* All $4096$ twofold lifts of the two-dimensional radius-one cube give $65536$ joint support and slot-set comparisons, of which $13888$ are strict. The replay checks the moment bounds at $`\gamma=32/3`$ from this finite law and the expectation for each base rectangle. All these lifts satisfy the combined selection inequality. Exactly $3968$ still have four-cycles. For $1024$ lifts the first offending edge has a safe partner even at this small fiber size. All supports obey the two-slot change bound in these switches.
* For dimensions one through four at radius one the replay uses $`N=2(D+D^3)+1`$. It starts the first two examples with identity matchings and the other two with seeded permutations. The four examples remove $497$ cycles in $428$ switches. All $30$ remainder cases pass the degree, distinctness, pair count and no-repeat tests. These small cases exercise the steps individually.
* For $m=128$, $`s=n=2^{128^3}`$ and $`h\ge n^8`$, rational estimates give $`Q_B/h\gt0.9755`$ and $`Q_P/h\lt0.6172`$, hence a gap above $0.3583h$. This is an arithmetic check without constructing the enormous graph.

**Decision.** Keep the full linear and regular separation for independent review. Check the joint avoidance quantifiers, the two crossed endpoints and charging the remainder under one global supplier map. A further structural test would ask for incidence girth tending to infinity. The present remainder necessarily has six-cycles once $`D\ge3`$. Three different marks $a,b,c$ give slots translated by those marks and the three incident rows $`a+b,b+c,c+a`$ modulo $t$. The result is existential and gives no unrestricted computational lower bound.

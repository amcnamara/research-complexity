# A common lower budget for HALF-CLIQUE and the K3 root

**Decision for HOST and `compare`.** Use the existing matching-based HALF-CLIQUE theorem at the actual number of edges. Restricting the fixed K3 family to its root improves the opening K3 witness asymptotically. This is a corollary of prior work. The improvement comes entirely from the root. It gives no new extraction for overlapping blocks.

The [finite size calculation](degree.md) gives $`n^{\Omega(\log\log n)}`$ at the displayed lower budget. The [source audit](sources.md) compares competing bounds and records the receiving decision.

All logs below are binary. Let $n$ be the **ambient** number of input bits of the target being scored. Use the following integers at sufficiently large lengths.

```math
r(x)=\lfloor\log x\rfloor,\quad t(x)=\lfloor\log r(x)\rfloor,\quad
B(x)=r(x)-t(x),\quad h(x)=1+\lfloor\log(t(x)+1)\rfloor .
```

| Target | Edge bits $N$ seen by the lower theorem | Excluded inclusive NOT budget, every fixed size power eventually | Conditional sufficient budget |
|---|---|---|---|
| Native HC, only $`n=\binom v2`$ | $N=n$ | $`B(n)-h(n)`$ | $`\lceil\log n\rceil-1`$ |
| K3, all large $n$ | $`N=Q=\binom{w}{2}`$ with $`w=\lfloor\sqrt{n/8}\rfloor`$ | $`B(n)-h(n)`$ | $`\lceil\log n\rceil-1`$ |

The witness $h$ is a choice. **Every** integer loss tending to infinity and eventually at most $B(n)$ works, however slowly it grows. No largest budget of this form exists up to bounded additive changes. Neither the source nor this implication gives a fixed loss from $B(n)$ excluding every power.

For each upper entry assume polynomial ordinary circuits for that same monotone family. Apply [Kardeş v1, Theorem 5.2, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10) with saving one, extending HC by zero off triangular lengths. Its polynomial can depend on the source degree and fixed saving. The two witnesses leave the same gap at matched lengths,

```math
U(n)-L(n)=t(n)+\lfloor\log(t(n)+1)\rfloor+\mathbf{1}[n\ne 2^{r(n)}]
=\log\log n+\log\log\log n+O(1).
```

The [opening comparison](../../../../../../../negation-bounds.md) had $`2\log\log n+3\log\log\log n+O(1)`$ for K3 and no normalized HC row. A fixed larger saving on the upper side changes the gap by a constant only. Substituting a growing saving would require a uniform polynomial degree. No overlap or class conclusion follows.

## Exact import and its loss

Use Artsemyeu's [`halfClique_negations`, lines 221–232](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L221-L232) in CSLib Frontier at `377e003c2f0a2316cacab66131eab604dc40ad76` (CF). For every choice of half rounding at each vertex count and every natural $A$, there exist $`D_A`$ and a starting vertex count such that for each larger graph order and all circuits in the following model,

```math
r(N)\le q+t(N)+D_A . \qquad (1)
```

* The [Boolean predicate](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Clique.lean#L167-L177) is total on one bit per unordered pair. Existence of a clique of the given size is equivalent to existence of one at least that large. Use $`\lceil v/2\rceil`$ as in [Kardeş, p. 4](https://arxiv.org/pdf/2612.00464v1#page=4). The empty three-vertex graph distinguishes the floor and ceiling definitions.
* A finite input-independent distribution on one-output circuits must be right with probability at least $2/3$ **at each input**. Each outcome, even one of weight zero, has size at most $`N^A`$ and at most $q$ NOTs. Unit mass on an exact circuit suffices. There is no claim for average success over inputs or expected resource bounds.
* Topologically order the DAG. Each binary AND or OR and each unary NOT, including on an input, occupies one gate. Wires, reuse and the output reference are free. Depth and fan-out are unrestricted. CF charges constants. Translating free constants costs at most two additional shared gates. No change of NOT count is needed.

Consequently $`B(N)-D_A`$ is a **necessary** count. The excluded budget for this degree is $`B(N)-D_A-1`$, for lengths where it is nonnegative. Equality in (1) is consistent with the statement. Even the abstract resource profile with minimum size $`N^{\max(1,2^{B(N)-q})}`$ at $`q\le B(N)`$ and size $N$ above that would satisfy (1) with degree-dependent constants and have polynomial size at every fixed offset. This logical control asserts no circuit realization. Compare the [prior conditional circuit example](https://github.com/amcnamara/research-complexity/blob/3556959265758eadf9f1b580efc1b26075629f50/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-margins/review.md), on another family.

## Restricting the fixed output

[Kardeş v1, section 3, equation (6), pp. 6–7](https://arxiv.org/pdf/2612.00464v1#page=7) places two disjoint recursive children and HC under a ternary majority. At $`\varepsilon=1`$ let $m$ be the prescribed least prime at least $`(\log n)^2(\log\log n)^3`$. Take $`j=\lfloor\log(Q/m)\rfloor`$. Each child uses $`m(2^j-1)`$ bits, so the total before padding is $`2m(2^j-1)+Q\le3Q`$. The seed rejects all zeros and accepts all ones. For the latter take the identity polynomial once the degree cutoff exceeds one. Recursion preserves these endpoint values. This works simultaneously for every fixed admissible seed convention.

Set the first child's bits high, the second child's bits low and the ignored bits low, leaving exactly the $Q$ separate edge variables. The one remaining output equals HC everywhere on its cube. Every design for K3 restricts this way, even if no internal gate corresponds to any named branch. The same wiring works for every random outcome. There is no added NOT allowance. For native HC use the identity wiring.

For $`w\ge5`$, $`16Q\lt n\lt8(w+1)^2\le32Q`$. Both cases thus have $`N\le n\le32N`$ and vertex count tending to infinity. In particular $`B(n)\le B(N)+5`$ by the floor log bound and monotonicity of $t$. The shift for K3 can be three, four or five. For example, at $`n=8192`$ we have $`Q=496`$, so replacing $B(Q)$ by $`B(n)-4`$ would grant one unwarranted NOT.

Fix any natural $a$ first. A free-constant circuit of size at most $`n^a`$ translates to CF size at most $`n^a+2`$. Applying a substitution with its own two shared constants costs at most $`n^a+4\le N^{a+1}`$ once $`N\ge32^a+4`$. Use (1) at $`A=a+1`$. As soon as $`h(n)\ge D_{a+1}+6`$, even $`q=B(n)-h(n)`$ contradicts (1). The starting length can depend on $a$. The target, projection and budget do not. This proves eventual growth faster than every polynomial. Any fixed leading coefficient is absorbed by increasing $a$.

## Which part of the baseline is being strengthened?

In [Kardeş v1, Theorem 3.2](https://arxiv.org/pdf/2612.00464v1#page=7), the mixed-root lower comparison is Lemma 3.1. Lemma 2.1 alone treats a common seed also at the root. The final equality for $j$ must be read with additive slack. Indeed, for the fixed parameter here,

```math
j+1\le\log(Q/m)+1
\lt\log n-2\log\log n-3\log\log\log n-3.
```

Hence exclusion through $j$ alone does not prove the literal real threshold displayed there for this exact parameter. A smaller positive internal $`\varepsilon`$ could absorb constants for an existence theorem but would change the fixed construction. The root consequence above implies the displayed threshold even on the chosen construction, since $`B(n)-h(n)-j\to\infty`$. This is a limitation of the displayed calculation, not a counterexample to the theorem.

The root argument uses neither monotone seed hardness nor uniform generation. It supplies no bounds of its own for an easy replacement root. The root projection and seed contribution must be recorded separately.

## Verification and replay

[Transfer.lean](Transfer.lean) imports CF directly. `ceilingProjection` specializes the real simplex to one outcome, composes with a Boolean substitution, and checks the size, evaluation, NOT count and ceiling threshold. `powerRoom` and `floorLoss` check the arithmetic losses. `allPowers` proves the ambient conclusion for any diverging vertex count and loss, given the two length inequalities eventually and the output equation on the supplied wiring. The NOT condition is written as a sum to avoid truncated subtraction. The native row uses `ceilingProjection` with identity wiring at triangular lengths. The K3 wiring, its endpoints, the concrete lengths and their growth, and the encoding of free-constant DAGs are hand arguments. The local Lean specialization concerns exact deterministic circuits. The randomized form of the projected consequence above follows by applying the same composition to each outcome in (1).

The upstream [build recipe](https://github.com/amcnamara/research-complexity/blob/ffae9cd401d69024dd71ee27d32d163ac8db9d04/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py) sets up the isolated CF toolchain (Lean 4.38.0-rc2). For this check I reran it with `--warm` against the verified source fingerprint and package pins. Lake reported 8,527 jobs and the previous three probes passed. No change to project Lean 4.19.0. For a fresh build use the following from the repository root with elan on the path.

```sh
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth"
scratch=$(mktemp -d)
python3 -B "$ticket/rounding.py"
python3 -B "$ticket/scales.py"
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py "$scratch"
export ELAN_HOME="$scratch/elan" LAKE_CACHE_DIR="$scratch/lakecache"
export MATHLIB_CACHE_DIR="$scratch/mathcache" LEAN_NUM_THREADS=3
(cd "$scratch/frontier" && lake env lean --trust=0 -DwarningAsError=true "$ticket/Transfer.lean")
(cd "$scratch/frontier" && lake env lean --trust=0 -DwarningAsError=true "$ticket/Degree.lean")
```

The axiom reports for `halfClique_negations`, `ceilingProjection`, `floorLoss` and `allPowers` list only `propext`, `Classical.choice` and `Quot.sound`. For `powerRoom` only `propext` appears. This is a local import and kernel check of the additions with a warm upstream build. There was no independent replay of the full dependency graph.

[rounding.py](rounding.py) checked 8,214 length boundaries, three sequences realizing the different floor shifts through the indicated finite ranges and eight least-prime calculations at $`\log n=2^t`$ for $`5\le t\le12`$. The calculations test integer arithmetic only and certify no starting length for (1).

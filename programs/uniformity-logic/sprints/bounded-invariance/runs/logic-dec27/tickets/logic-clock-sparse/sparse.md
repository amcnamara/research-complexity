# Sparse accepting lengths at a logarithmic distance

CLOCK · [clock obligation](../../../../../../OBLIGATIONS.md) · 27 December 2026 UTC

**The unit external case remains open.** The two strict comparisons have opposite answers. Three possible ways to settle the boundary fail for concrete reasons. Near-total coverage of the available windows need not give one long path. Counter rows with rare changes force a pump. A product of two separately initialized scans can have a full cycle even when the proposed machine does not perform that product.

Let $`L(m)=\lceil\log_2(m+2)\rceil`$. Use [the binary model](bounds.md) with the full gap including both markers and terminal moves. An external test bounds the peak on the particular accepting word only.

| Distance convention | Infinite length set with no infinite progression of positive step? |
|---|---|
| External, fixed rational $`0\lt\alpha\lt1`$ times $`L(m)`$ | **No.** [Same-word replay and explicit cutoff](bounds.md). |
| External, $`L(m)`$ | **Unresolved.** [Explicit candidate and exact threshold](four.md). |
| All-input promise, $`L(m)`$ | **No.** [Prior first-hit theorem and replay](scope.md). |
| All-input promise, fixed rational $`\alpha\gt1`$ times $`L(m)`$ | **Yes.** [Exact source times, accepted words and every truncation](bounds.md). |

## What would settle the remaining case

A repeat at two first arrivals on **any raw accepting run** gives an eventually eligible progression, even if that particular word fails its own cap. Replay keeps all previously crossed bits between the heads. For $Q$ states and actual peak $d$, absence of such a progression gives

```math
m\le d+4Q2^d .
```

At unit the lower threshold on an eligible word is $`m+1\ge2^{d-1}`$. These bounds are compatible. The [two-buffer simulation](cache.md) removes exactly $k$ bits of peak down to zero on the same word for any fixed $k$. A fixed additive loss in the distance estimate is therefore affordable.

A sufficient positive test uses one specific permutation. On nonzero strings of length $n$ over four letters, remove the first letter, subtract one modulo four from it if the last nonzero **in the remaining string** is two, then append it. With no remaining nonzero just append it unchanged. Let $`J_n`$ be the number of steps from $`0^{n-1}2`$ to $`20^{n-1}`$. The machine actually breaks the next edge. It admits exactly one raw word per width and no proper extension of that word. Its eligible set without a cache is exactly

```math
\{2(n+J_n):n\ge2,\ n+J_n\ge4^{n-1}\}.
```

A **positive upper limit** of $`J_n/4^n`$ would settle the question positively by a fixed cache choice. The number of eligible lengths through $M$ is $`O(\log(M+2))`$ with any such cache. No lower bound of this kind is proved. [Exact computations](four.md) pass the unmodified threshold for widths five through eighteen and fail at nineteen. Inverting all 2,836,372,519 steps at width nineteen recovers the seed. The [signed-digit computation](lap.md) proves that a different composition of initialized forward and inverse scans is transitive. The actual lap has a word-dependent increment, and a rotation-invariant monotone score cannot distinguish the active configurations. A zero upper limit for this one example would still leave other machines open.

## Obstructions at unit

1. [Ordered overlaps](rank.md). Splicing the old bits of a later visit to the new bits of an earlier one, with exactly the same middle string, would return to a productive record. At every large fixed block size $k$ this forces triangular submatrices of size $`\Omega_A(2^k)`$ in stream comparisons with rear length $`k+O_A(1)`$. A single strict contraction of the normalized rank matrices gives an exponential saving.
2. [Circulation](flow.md). A positive vertex of a flow balanced on realizable moves cannot be productive. For complete synchronous comparisons with a deterministic new letter given the old one, stationary weights depending only on a bounded output suffix suffice for this obstruction. Persistent dependence can be concentrated on exponentially rare suffixes. The count of resulting paths still leaves their lengths open.
3. [Sparse changes](shadow.md). No fixed finite menu of reversible operations on a mode and a block can cover arbitrarily large eligible runs with a sublinear total number of breaks and uncovered advances. This excludes the usual binary increment rows even if their boundary cost is reduced to a negligible fraction. The machine's own control need not be reversible.
4. [Counterexample to counting the union](cover.md). One fixed control puts $`(1-o(1))2^d`$ different intervals on separate accepting paths at infinitely many peaks $d$. None of those words passes. A [finite report of readiness to restart](reset.md) at this construction's interface can be reproduced from a legitimate larger queue that still has another mark. Consequently that attempted concatenation needs a separate argument enforcing correctness later.

## Transfer and decision

If the external example exists, [a blank machine can realize the very same eligible counts at the very same times](return.md). Thus even the identity gives an exact injective size map for **some** nonperiodic source. This implication requires no source space bound. It does not recover a compiler for arbitrary machines. A negative answer at unit would already exclude a compiler for arbitrary sparse clocks, since an increasing map can only thin an exponentially separated time set in the cumulative counting bound.

The earlier log review concerns polynomial bounded inspection per description and two different unbounded existence problems. Dense suffix padding settles existence with a checked cap. It destroys the sparsity in question. Bertoni and Goldwurm give exact unary census coding, with no logarithmic separation bound in Proposition 8. See [source checks and search coverage](scope.md). These results do not change the general clock obligation or the class endpoint.

**Handback.** Park the window-count and sparse-copy approaches at the proved obstructions. The outstanding positive test is the asymptotic return estimate for a single cut cycle. For the negative direction one would need a new estimate on single paths even when the comparisons have full rank and persistent output dependence. An independent check should target the order of endpoints in the triangle argument and the actual control return in the reversible comparison lemma. No independent confirmation or priority claim is made.

## Replay

The supporting notes separate hand proofs from computations and list the precise scope of each Lean lemma. From the repository root run

```sh
dir=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-sparse
for item in timer four cover mass lap cache
do
  python3 -B "$dir/$item.py" || exit 1
done
for item in Prefix Gate Bridge Shadow Lap Cache
do
  (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$dir/$item.lean") || exit 1
done
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

The longer C replay is separate in [the cycle note](four.md).

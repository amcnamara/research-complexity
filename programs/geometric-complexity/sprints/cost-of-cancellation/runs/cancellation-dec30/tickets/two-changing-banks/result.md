# What survives two changing banks?

**TENSOR · signed obligation · author candidate.** Changing both banks forces a much larger **simultaneous dimension** on one signed graph. It survives even a joint choice of surrounding maps with low entropy and arbitrary separate processing of each bank. A minimum-size product graph attains the global dimension charges with only a quadratic number of maxima after a permutation of entries. The allocation to destinations matters. We obtain near-cubic bounds with explicit restrictions on the responses and a further bound for changing compensation. The unrestricted gain over $`D\log D`$ remains open.

## Exact observable

Let $`D=n(n+1)/2`$. Charge each physical binary maximum once in any deterministic acyclic signed affine graph computing scalar correlation support on all real prices. Pointwise sublinear error along each ray suffices by homogenization. Affine operations, skips, coefficients, depth, reuse and redesign are unrestricted. Every statement concerns the same graph. Fix any genuine ambient full-dimensional continuations to the required vertices at each price, even different ones for the same winner.

In [BRIDGE (9)](https://github.com/amcnamara/research-complexity/blob/5c656217e2a859aea5b65923c7c8701a2c3900ef/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals/cuts.md#a-repeated-array-with-extra-right-data) let $`u=(A,C)`$ and $`v=(B,H)`$ range over all pairs of binary banks of shapes $t$ by $m$ and $q$ by $m$. Use $H$ for the fourth bank. Write $`M_u X=AXC^\top`$, $`d=tq`$, $`e=m^2`$, $`r=tm`$, $`s=qm`$ and $`N_0=rs=de`$. Balanced sizes have $`t,q,m`$ of order $n$. On the positive weight box the value of the no-flag word minus the flagged word of $v$ under price $u$ is

```math
             P\|c_j-h_j\|^2 + (AXC^\top-BXH^\top)_{ij}.
```

Each word pays the same left mismatch. The right mismatch occurs only with the flag. Vary $X$ with $P$ fixed for the slope identity. [Crossed comparisons (1)–(7)](crossed.md) derive it in two slots of each physical maximum, retaining ties. With the right bank fixed the affine dimension is at most $r$. With both changing the mixed differences span **all** $`N_0`$ entries.

## What a single graph must pay

**Unrestricted variation.** For a nonempty set $`\mathcal S`$ of bank pairs let $h$ be the least span dimension of the observed table after subtracting arbitrary functions of each bank separately. Order the bit lengths so $`r\le s`$ and write $`b=r+s-\log_2|\mathcal S|`$. The [walk theorem (8)–(11)](cells.md) gives

```math
 h\ge(r-b-3)_+(s-b-3)_+-r-1.
```

It also holds in expectation with $b$ replaced by the entropy in bits of **any** joint partition label. In each class, choose the reference inside it and sum the dimensions of the whole backward responses against one forward reference, or the forward responses against one backward reference. Each sum dominates $h$ even with separate subtractions per slot, after deleting all fixed-sign gates. A third test eliminates any $`D-e`$ independent raw pivots. These are alternative tests, with no addition of gate counts. The bound uses longer walks where rectangle tests vanish. With just one side free [the exact count (28)–(29)](fibers.md) yields the stronger $`s(r-b-1)_+`$.

Consequently a record of entropy at most $`(1-\epsilon)r`$ for fixed $`\epsilon\gt0`$ still leaves expected total dimension $`\Omega_\epsilon(n^4)`$ at balanced sizes. An average dimension $`O(n\log^c n)`$ per remaining gate would force $`\Omega_\epsilon(n^3/\log^c n)`$ gates. A single gate can have dimension of order $`n^2`$.

**Three more tests.** Use the original axes of the table. Each bound allows arbitrary choice of the actual continuations.

| Test | Necessary payment or sufficient condition for a count gain |
|---|---|
| [Simultaneous row changes (12)–(17)](destinations.md) | At every reference and matching of size $`\min(t,q)`$, assign $`m^2`$ distinct strict labels to bit pairs per destination. For polynomially many response lines per gate modulo additive terms, a fixed advantage over chance in reading the assigned flips implies $`G=\Omega(n^3/\log n)`$. Otherwise a counting-scale graph must lose that advantage for every assignment. Vertex-local responses have no such loss. |
| [Changing compensation (20)–(23)](feedback.md) | If some antichain has fixed outside signs on a class of deficit $`b=o(n)`$, and its gap rows there see only boundedly many independent compensation directions, then $`G=\Omega(n^4)`$. Arbitrary dependence of the feedback coefficients on both banks is allowed. |
| [Response sizes (24)–(27)](size.md) | At any fixed forward reference the sum of root mean square contribution sizes is at least $`m^2\sqrt{tq}/4`$. With polynomially many lines per gate the sum is $`\Omega(n^4/\log n)`$. Average size $`O(n)`$ then suffices for $`G=\Omega(n^3/\log n)`$ even with complete interference. |

**Adverse test and first gap.** In [the two-stage product (18)–(19)](control.md) there are $`e+s+d`$ maxima, optimal by dimension. On the full index set every closed alternating sum agrees up to the same signed entry permutation. Both reference sums and the raw sum are sharp. Yet at each destination the single-row flip test has rank $e/t$ instead of $e$. A smaller rank-one subfamily even has the true allocation and full global span. This rules out charging global directions individually. It leaves open how to bound the dimensions, simultaneous interference or response sizes for a competitive redesign with the **full** original allocation. There is no conclusion for a general positive lift, a finite box of scalar prices or the class separation question.

**Next decision.** Test whether a counting-scale graph with polynomially many backward response lines can hide almost every matched bit by changing continuations in the kernel of the raw gradient map. A fixed positive decoding advantage at even one reference and matching would yield the near-cubic bound for that class. A counterexample should keep the original allocation on the full bank product, the signed triangular equations and actual incident winners. The permutation control fails that test. [Sources and scope](sources.md) give the comparisons, unresolved priority and outstanding index coverage.

## Verification

[Walk.lean](Walk.lean) proves the endpoint and multiplicity inequality behind (9) given a left inverse for the independent differences, uniqueness for the independent right words, a fixed-start encoding and the span condition for closed walks. With Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero reported only `propext`, `Classical.choice` and `Quot.sound`. Graph realization, pruning, independence selection, reduction of the integer observations and all remaining arguments are hand proofs.

[Exact finite checks](checks.py) passed on 256 small settings, all 65,536 ordered crossings, the four price increments, and 4,096 single-bit pairs. They cover all-positive and signed option products including ties, walk fibers of maximum sizes 1, 6 and 168, two rectangle-free cells with nonzero cycles, three independent minor tables, five projection moments and 33,089 partition diagrams. The checks are examples. No large-instance inference is drawn from them.

Run these checks from the checkout root with the sibling Mathlib build in place.

```sh
T=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks
python3 -B "$T/checks.py" || exit 1
(
    cd lean || exit 1
    export LEAN_PATH="$`(printf '%s:' "`$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
    "$`HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../`$T/Walk.lean"
) || exit 1
node graph/github_math.cjs "$T"/*.md
```

# A positive decision on the full middle interval

**PRIOR · compare · candidate for independent review.** On a fixed binary matrix with $n$ ordinary columns, $`O(n)`$ rows and one fixed mark, one positive binary AND/OR circuit decides mark membership on **every** mask of weight in a prescribed interval of $`g=O(\log n)`$ consecutive weights. Its deterministic nonuniform size is

```math
                      n^4 2^{g+O(\sqrt{\log_2 n})}.
```

Only ordinary mask bits are inputs. The claim allows arbitrary enabled nullity. In particular it solves [the specified test (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) at $`M=16P`$, $`h=g`$, $`16\le g\le\ell=\log_2 P`$ with its three global hypotheses and both signs in the requested nullity range. At full logarithmic width the price is at most $`P^{5+o(1)}`$.

The key is to follow the span of all **images** of the enabled prefix, without keeping the coefficients producing those images. At a candidate count $w$ and row index $r$, an unchanged-rank inclusion needs a positive proof that the arriving column was already spanned. After combining possible histories, require one auxiliary list that covers every unit on the first $r$ rows. At a true prefix count $p$ and true rank $`\rho`$ these two tests imply

```math
      0\le p-w\lt g,\qquad \rho-(p-w)\le r\le \rho+d
```

for every active index, where $`d=O(\sqrt{\log n})`$. This bounds the dimension inside each named fiber. The actual image vectors have linear length and there can be linearly many independent future queries. A single correction per branch is added to every named right side. One bit per coordinate would lose the distinction between a missing value and a certified zero, so the circuit propagates both value flags internally.

## Consequence on the fixed host

Keep the [ordered split family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), singleton charge, both full closures, physical costs and zero error. The [transfer calculation](transfer.md) gives one output with

```math
 \left\lceil\log_2(1+\lfloor P/g\rfloor)\right\rceil
     =\ell-\log_2 g+O(1)
```

NOTs. The ordinary placement with standalone suppliers costs at most $`P^6 2^{g+O(\sqrt\ell)}/g^2+O(P^3)`$. On the port matrix, appending zero columns to land in one interval costs only one invocation with total size $`P^4 2^{g+O(\sqrt\ell)}+O(P^2)`$. In particular both lie below $P^8$ for every sufficiently large order. With $`L=\log_2\ell`$, the width $`\Theta(\sqrt\ell)`$ reaches $`\ell-L/2+O(1)`$, the width $`\Theta(\ell)`$ reaches $`\ell-L+O(1)`$, and slower divergent widths still give an unbounded saving.

Under induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree, this would give $`K_a(P)=\ell-L+O_a(1)`$ at every fixed $`a\gt4`$, by taking a sufficiently small fixed positive multiplier of $`\ell`$. The proposed unrestricted lower midpoint at eight would fail. This is an all-order claim, including on subsequences, with no depth or producer restriction. The direct construction needs no lower premises. No matching upper endpoint at degree four or below follows from these prices. [At every NOT budget](transfer.md#consequence-at-every-budget) the same argument gives $`\log_2(2C_k+1)=\Theta(\ell+P/2^k)`$ under the three lower premises, with an explicit direct upper price. There is no implication settling P versus NP.

## Proof and decisions to check

1. [Count scheduling](slots.md) and [image propagation](images.md) give a self-contained upper bound with $`2^{2g}`$ in place of $`2^g`$. In particular the claimed fixed-degree endpoint does not depend on the faster labels. Check the two rank guards, including the range **before** the last guard, and that the projection loss estimate holds at every candidate state.
2. [Affine sums and routing](fast.md) give the displayed faster result. At every increment check the common difference space of a single filtered branch before OR over its auxiliary choices. A fast table is only guaranteed correct on good destination maps. Check the vote across those maps in the rank guard. Mixing the covering lists before the AND over names can give false rank evidence.
3. [Opposite extensions](adverse.md) test the full matrix class on one common long prefix. [The transfer](transfer.md) includes both exact dualization and the alternative direct call. The original lower bound enters only in matching the NOT count.
4. [Equal-price comparison](sources.md) identifies the control, overlap with concurrent proofs, primary sources and search limitations. The baseline already gives the same NOT endpoint at eight with a smaller constant in the width. MERGE also reaches the full width at eight. The change here is the removal of the nullity premise and the direct price, which even allows $`g=\lfloor\ell-\ell^{2/3}\rfloor`$ at the literal fifth power. Priority is open.

A useful next decision is a linked review of the arbitrary-nullity induction and the direct placement, treating the faster routing as a separate claim. A failure of that routing would leave the slower proof to evaluate independently. There is no independent verdict on this handback.

## Replay and limits

Use the checkout toolchain Lean 4.19.0 with the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the repository root run

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images
for file in control slots dynamic transform votes masks
do
    python3 -B "$d/$file.py"
done
node graph/github_math.cjs "$d"/*.md
(
    export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
    cd lean
    for file in Live Ranks Affine Coverage
    do
        "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$d/$file.lean"
    done
)
```

* [Live.lean](Live.lean) checks count routing and a wrap. [Ranks.lean](Ranks.lean) checks the two rank bounds from their hypotheses and packing before the guard. [Coverage.lean](Coverage.lean) shows that supplying each unit at the same list bounds the rank index, proves the increment equation with the old auxiliary set to zero and normalizes a separating form. [Affine.lean](Affine.lean) checks the separation, onto and translation implications. All 16 statements print their axioms. `hybrid` uses `propext` alone. `uniq`, `wrap`, `row`, `separate` and `small` use `propext` and `Quot.sound`. The other ten also use `Classical.choice`.
* [slots.py](slots.py) checked 2,131,648 reads, including 4,880 wrong wraps with a smaller modulus **without** guarded arcs. [control.py](control.py) checked 12,915 preimage fibers with 2,263 strict underfills and 16,110 exponent comparisons. It stopped 12 tiny inputs missing its one-bit auxiliary premise. The remaining 158 hits and 98 misses agreed. [dynamic.py](dynamic.py) checked 998,060 image tables and every final mark on 1,728 completed inputs with projection choices. It stopped 272 at a failed onto premise.
* [transform.py](transform.py) checks all three-bit affine closures and routing through invertible changes of basis. [votes.py](votes.py) checks one increment with all seven possible one-dimensional bad directions for two-bit keys on three-bit records, substituting either all zeros or all ones for unreliable outputs. Of 16,240 reliable destination tables, 818 were strictly smaller than the truth and all 7,480 required exact tables were exact. Independent lists covering different units would incorrectly pass the relaxed guard on the final example.
* [masks.py](masks.py) checked 5,901 negative and 10,483 positive dual answers, 4,096 covering stars, 267,766 selector paths and 2,442 dimension checks. The full induction, probabilistic existence and simultaneous choice of wiring, gate counts, scalable example and both host reductions are hand proofs. The scripts test finite parts of the argument. They do not construct the asymptotic circuits.

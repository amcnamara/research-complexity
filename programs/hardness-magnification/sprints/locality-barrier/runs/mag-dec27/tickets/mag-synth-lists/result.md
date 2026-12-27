# How many positive tables must share the same affine name?

**SYNTH · locality and raw pin cost · candidate.** At the paid square MCSP threshold, suppose the entire message between two stages is affine on the full cube. The gates inside either stage can be nonlinear. For each fixed $`0\lt\delta\lt1`$, the minimum possible logarithm of the largest positive list under a cap of $`(4-\delta)N`$ pins is

```math
 (8+o(1))n\log_2^2 n .
```

The answer is the same whether the cap applies to raw pins or to all pins. The lower bound already holds at the zero table's message. The upper bound holds on every message. No list need be produced. This is a restriction on an interface in an exact decision circuit.

## Parameters and implications

Use $`N=2^n`$, $`s=n^2`$, $`H=s\log_2 s`$, $`B=\Theta(n^4\log n)`$, $`L=N/B`$. The accepted set $Y$ consists of all tables with an address circuit of at most $s$ paid binary AND, binary OR, unary NOT and constant gates. The outer circuit is a fixed nonuniform DAG of $`O(L)`$ one-bit queries, maximum arity $B$, depth $`O(n/\log n)`$, one unrestricted language per family and two constants. Count every pin with multiplicity. Write $W$ for raw pins and $`W_{\rm total}`$ for all pins.

The initial stage carries a vector $f$ of answers and at most $`\tau=o(N)`$ named raw taps to an arbitrary suffix, which also has fresh raw access. Write $b$ for the maximum over $z$ of $`\log_2|\{y\in Y:f(y)=z\}|`$ on nonempty lists and $`b_0`$ for the value at $`f(0)`$. The lower arguments allow unrestricted depth and even exempt the named taps on transmission.

| Regime | Consequence |
|---|---|
| $`b=0`$ | [Four leading pins](https://github.com/amcnamara/research-complexity/blob/ec67df9554aec0a443ba4244e83cde6ae84cb0be/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-sparse/transfer.md) suffice. [Packing](lower.md#evaluating-the-tradeoff) forces $`W\ge4N-O(L+\tau)`$ already at $`b=O(n\log n)`$. |
| $`W\le(4-\delta)N`$ | [Ordered readers](coefficient.md) force $`b_0\ge(8-o(1))n\log^2 n`$ for each fixed $`\delta\gt0`$. |
| $`W\le3N`$ attainable | [The upper estimate](upper.md) and [exact raw count](savings.md) give $`b\le(8+o(1))n\log^2 n`$, $`W_{\rm total}\le(3+o(1))N`$, $`Q\le(3+o(1))L`$ calls and $`J\le(2+o(1))n/\log B`$ levels. |
| $`W\le(3-\delta)N`$ | [Single readers](lower.md#evaluating-the-tradeoff) force $`b_0\ge(1/2-o(1))H`$ for fixed $`\delta\gt0`$. Hence any $`b=o(H)`$ requires three leading raw pins. |
| Nonlinear carried information allowed | [Move the interface](savings.md#dropping-the-carried-affinity-hypothesis) before the final decision call. Its $`O(H)`$ bits already identify each positive, so $`b=0`$ at three leading total pins. |

The general upper bounds only require a nonempty catalog with log size $`h=O(H)`$, padded up to $`n^2`$ if necessary. The uniform list upper bound is $`(1+o(1))h\log B/n`$. For the square slice one can take $`h=H+O(s)`$. The lower bound also uses a [whole ball of paid positives](lower.md#a-paid-ball-of-near-maximal-radius), unavailable for a general catalog.

For a smaller saving $`\sigma=o(N)`$ below $`4N`$ the [split construction](savings.md#consequences-at-the-square-threshold) matches the order at every $`\sigma/L\to\infty`$ with $`\tau=o(\sigma)`$ under a raw cap. For $`\sigma/L\gg n\log n`$ the leading coefficient matches as well. If $`\tau`$ may instead be chosen freely subject to $`\tau=o(N)`$, naming marked raw wires suffices for zero list bits at every such sublinear saving, even charging the pins.

## Transfer and status

The initial prediction was the supervisor's two parity readings plus a fresh flag per chunk, with a necessity test using many disjoint sets whose positions outnumber their readers. The [source construction](https://github.com/amcnamara/research-complexity/blob/062e28b934dbd979a349f8a0d1d680cd782620d6/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-100944-lists.md) and [source control](https://github.com/amcnamara/research-complexity/blob/062e28b934dbd979a349f8a0d1d680cd782620d6/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-100944-lists.py) supplied the exact decoder. We keep its checks for validity on negatives.

* [The independent review](https://github.com/amcnamara/research-complexity/blob/e7645145950e6bb8a6b37d190aa625b305b7aa43/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-lists/review.md) confirmed both original lower bounds at [the frozen revision](https://github.com/amcnamara/research-complexity/blob/d50aaf055e5e00b76cee37dda6ba41dac735e5aa/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-lists/lower.md). Their coefficients are $`8/3`$ in units of $`n\log^2 n`$ and $`1/2`$ in units of $H$, respectively.
* The sharper argument controls the responses of the two readers at translated inputs. One common base per even set suffices for cancellation. Closing many paths with reserved tree edges supplies the sharp lower coefficient. The upper uses a diameter pair and weighted differences. [The supervisor's comparison](https://github.com/amcnamara/research-complexity/blob/c3dd477d30572384de1bc03abd1779ff514420ed/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-102444-hour-07.md#what-changed-when-the-interface-changed) checked both mechanisms and records the change in list estimate. The sharper coefficient lies outside that independent review.
* [The source audit](sources.md) distinguishes the incidence guarantees of Fan, Li and Yang and Chen, Li and Yang from Zhang's binary XOR accounting. It also derives the leading three from full copies of published high-girth graphs using an odd degree and a placement argument. This supplies the list order. The sharper list coefficient uses the random graph in [upper.md](upper.md). Priority of the combined estimates is open.

**First gap.** The argument does not force arbitrary decision circuits for the unchanged $Y$ to carry a short affine message. The [supervisor's unrestricted comparison](https://github.com/amcnamara/research-complexity/blob/c3dd477d30572384de1bc03abd1779ff514420ed/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-102444-hour-07.md) gives two leading raw pins on $Y$ and three on a modified family. No ordinary circuit lower bound or full projection requirement follows here. Independent testing of the common base argument and of the weighted graph selection would address the sharp candidate. A separate route past the interface hypothesis would have to handle the nonlinear identification control above.

## Verification

[Readers.lean](Readers.lean) formalizes the pointwise uniqueness of first-reader misses at a sink and of cancelled misses at a source. It assumes a topological dependence condition and separation of singles in the transcript on the restricted cube. It also checks existence of a common base given the finite sum of bad-event counts, and the implication from separate even chains to equality of the full transcript. The hand argument supplies the graph reduction, separation from affine columns, probability bounds, chains and count of paths.

[Diameter.lean](Diameter.lean) gives a second proof of the needed special case of [the upper coset estimate](upper.md#a-diameter-bound-pays-half-the-exponent). For any nonempty list $U$ with diameter pair $`y,z`$ at distance $d$, let $K$ contain its pairwise binary differences. For any positive integer $A$,

```math
 \sum_{v\in K} A^{N-|v|}\le C A^N
 \quad\Longrightarrow\quad |U|\le 2^d C A^{\lfloor d/2\rfloor}.
```

Assign each coordinate a symbol from $A$ possibilities, with zero designated as a mark. For each fixed pattern on the $d$ differing positions, count list members whose changes from $y$ outside those positions all lie in marked coordinates. Translate by one such member if any. This injects the counted members into the differences in $K$ supported on marks. Sum over the assignments. Each member contributes at least $`A^{N-\lfloor d/2\rfloor}`$ by the diameter identity and each difference contributes $`A^{N-|v|}`$. The formal proof takes $A$ and $C$ as parameters. Apply it with $`A=4B`$ and $`C=8`$. The existence of the graph satisfying these hypotheses and all asymptotic bounds remain hand proofs.

Both files passed on Lean 4.19.0 at trust zero with warnings as errors. The printed theorems use only `propext`, `Quot.sound` and, for `goodBase` and the three diameter theorems, `Classical.choice`.

* [Reader and list controls](controls.py) ran 512 specified nonlinear network variants on every input. Of these, 288 failed the required separation premise. The remaining 224 included 96 with affine carried outputs. The tests recorded 45,056 first-reader misses and 22,528 cancelled misses. They exercised 76 retained even supports, including 44 under affine carried outputs. All 256 ordered four-edge graphs on two vertices per side gave 4,096 restricted column sets and 11,112 positive sublists.
* [Placement controls](placement.py) checked 159 weights on 15 graphs. Full even degree missed the all-ones input three times. On a joint catalog of 299 positives in 94 records all 16,384 decisions agreed. Skipping the complement check gave 4,485 false positives. The nonlinear final names were injective on positives.
* Replaying the supervisor control gave 25 passing and 40 failing placements. All 1,638,400 decisions on passing placements agreed. Record validity alone admitted 3,025 negatives. Omitting it from the decoder admitted 5,852. These are finite tests of the indicated components.

### Replay from the checkout root

Use the pinned toolchain and the sibling math dependencies already built for this checkout.

```sh
set -e
T=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-lists
python3 -B "$T/controls.py"
python3 -B "$T/placement.py"
git show 062e28b934dbd979a349f8a0d1d680cd782620d6:"programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-100944-lists.py" | python3 -B -
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(
  cd lean
  "$HOME/.elan/bin/lean" --version
  for module in Readers Diameter; do
    "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true \
      -R "../$T" "../$T/$module.lean"
  done
)
node graph/github_math.cjs "$T"/*.md
node --test graph/test_markdown_math.cjs
```

# Three reception probabilities suffice for the averaged comparison

**MINIMALITY · decoder · computer-assisted candidate proof.** For every $N\ge K\ge4$ and $L\ge6$ in the question, with exactly three distinct reception probabilities in $(0,1)$, the probability $T$ that all receivers span satisfies

```math
T\ge R,\qquad T=R\ \Longleftrightarrow\ N=K .
```

Here $R$ keeps precisely the rows heard by everybody in common. Every other received occurrence gets a fresh independent uniform row. Both sides average over the **same mask law** and their respective row values. The [strict lower bound](strict.md) is explicit. The result supplies a proof for this restriction of an existing claim. [Source comparison and discovery limits](prior.md) are separate from validity.

## Model and cost

One common list consists of $N$ independent uniform vectors of $\mathbb F_2^K$. Receiver $i$ hears each transmission with probability $p_i$. The reception indicators are mutually independent and independent of this list. Success is exact simultaneous rank $K$ on the heard rows. There is no feedback or choice of positions after observing values. The common list uses $NK$ fair bits. Given counts $m_i$ and common count $J$, the redraw uses $K(J+\sum_i(m_i-J))$ fair bits for the values. The mask randomness and the $N$ transmission positions are unchanged. Auxiliary marks selecting a center or ordering a telescope are proof devices.

For the [decoder obligation](../../../../../../OBLIGATIONS.md), this is a reliability comparison for one random linear representation with specified observations. It gives no optimum bit cost of a single deterministic decoder across first messages. That would require a bound over every allowed first-message partition at the same budget. No class conclusion follows.

## What averaging buys

At [the parent revision](../sb-erasure-mean/result.md) `baedee31fb2cdcf83f2ee19cdc805eea8895dece`, the [minimum-count center](../sb-erasure-mean/center.md) shares every row received by that center and gives a probability $S\ge R$ on each mask tuple. Independent tie marks preserve the identical laws within each group. The [two-group proof](../sb-erasure-mean/channels.md) then gets $T\ge S$ after averaging via pair covariance and powers.

For three groups, [a weighted third moment](moment.md) suffices for that route. A two-dimensional example there has all pair covariances zero and negative product increment at a prescribed exposure. The [six-pair obstruction](../sb-erasure-mean/five.md#induction-and-sharpness) also gives negative gaps on fixed masks. Neither calculation gives an averaged counterexample. Conversely a sign on every such increment is unnecessary for the proof here. We use the multiplicities directly at small dimension, then compare **two different averaged bounds** when the dimension is larger. We do not claim that the center comparison $T\ge S$ or the weighted third-moment test holds in general.

The main observation is that four actual receivers suffice to bound the full product from below. At a pivot among four, every shared row outside the pivot is missed by at most one other receiver. This allows a marginal to be factored off by the [direct-sum argument](../sb-erasure-mean/five.md#removing-a-receiver), keeping the other receivers' actual sharing. Apply this at multiplicities $(2,1,1)$ and $(1,1,1)$ and take a tangent of the log moment. [The resulting lower bound](pairs.md) pays for a multiple of each normalized pair covariance, even with unbounded group sizes.

In the redraw, only a single scalar common rank links the tests once the masks are fixed. Expanding the product by differences gives an upper bound by pair covariances at the **all-receiver** intersection and maxima for other factors. A pair's actual intersection is generally larger. [The character expansion](discount.md#effects-of-the-other-receivers-on-a-pair) controls the gain from this shortening, and [the pair count comparison](size.md) allows the intersection to be averaged under simpler independent count laws. The remaining estimates show that the six kinds of pair contributions together fit the lower bound.

## Complete case split

Condition on which masks are full. If all are full there is equality. Otherwise remove those receivers. This preserves actual success and the common set, and can only increase the redraw probability. The remaining masks are independent with original laws conditioned on being nonfull. All subsequent multiplicities refer to these remaining groups. A marginal success probability of zero makes the comparison immediate. With at most two remaining receivers the experiments agree after deletion.

| Remaining case, taking the first applicable row | Proof |
|---|---|
| At most two nonempty groups | [Parent two-law comparison](../sb-erasure-mean/channels.md), valid for arbitrary laws within the two groups |
| One group has size one or two | [Union and intersection reductions](bridge.md) and [two selected receivers](double.md), also for arbitrary independent laws within the groups |
| $D=N-K\le3$ | [Parent result at fixed counts](../sb-erasure-mean/responses.md) |
| $N\le12$ | [Parent finite certificate](../sb-erasure-mean/finite.md) at fixed counts |
| $K=4$ or $K=5$ | [Common change of measure](tilt.md), [weight-two directions](four.md) and [dimension-five enumeration](five.md) for independent count mixtures |
| $13\le N\le159$ | [Short-length transition proof](ranges.md) with [integer bounds](ranges.cpp) for every probability interval and multiplicity |
| $N\ge100000$ | [Absolute threshold](absolute.md) using [the dense estimates](dense.md) and [pair thinning](discount.md) |
| $160\le N\lt100000$, $D\ge26$ | [Scalar contraction](large.md) and [box certificate](large.py) |
| $160\le N\le511$, $4\le D\le25$ | [Omission recursion](upper.md) and [its integer certificate](upper.py) |
| $512\le N\lt100000$, $4\le D\le25$ | Here $K\ge9N/10$ so [the dense bound](dense.md) applies |

Each row gives a nonnegative conditional gap before restoring the full receivers. The last five rows assume $K\ge6,D\ge4$ and three remaining groups of size at least three. At $N\gt K$, [two nonfull receivers](strict.md) with neighboring sets of size $K$ provide a strictly positive contribution. At $N=K$ every feasible mask must be full.

## Checks and next decision

The proof is a candidate for independent review. The most consequential checks are the use of the pivot with **no private splits** in the four-receiver argument, the pair count order, the weighted-tail and multiplicity bounds in the short-length program, and uniformity in the continuous probabilities in the scalar certificate. A failed upper estimate would reopen its range. Only a negative total average under the specified law would refute the claim. Extending to a fourth group would require a replacement or strengthening of the representative argument.

* I replayed [the pinned parent check](../sb-erasure-mean/finite.py) on 142015 profiles. [light.py](light.py) and the alternate generator in [light_check.py](light_check.py) agreed on 4720 presentations. [ranges.cpp](ranges.cpp) passed all 678 bands. Two runs, before and after adding arithmetic checks, agreed line by line. The largest upper bound rounded up to millionths was $989584/1000000$. [large.py](large.py) and [upper.py](upper.py) passed their integer bounds.
* [orders.py](orders.py) cross-checks the pair covariance by conditional rank and by counting characters with a specified support. Both answers agree on all 4864 ordered pairs of feasible counts at $13\le N\le20$, $6\le K\le N-4$, including full counts. It checks both monotonicities used for the two different count replacements and the exponential constants for the scalar certificate.
* [moments.py](moments.py), [double.py](double.py), [tilt.py](tilt.py), [discount.py](discount.py), [dense.py](dense.py), [absolute.py](absolute.py) and [strict.py](strict.py) check examples, reductions or constants as specified in the respective notes. [explore.py](explore.py), [gridprobe.py](gridprobe.py) and [trial.py](trial.py) preserve floating-point explorations only. They require NumPy and play no part in the proof.
* [Three.lean](Three.lean), [Double.lean](Double.lean), [CommonTilt.lean](CommonTilt.lean), [PairDiscount.lean](PairDiscount.lean) and [Tail.lean](Tail.lean) verify selected inequalities, the kernel decomposition and the induction covering unbounded multiplicities. They passed with trust zero and warnings treated as errors. Only `propext`, `Classical.choice` and `Quot.sound` appear in the printed axioms. The probability arguments, coverage reductions and programs have no end-to-end formal verification.

From this directory run the following with assertions enabled. See [the short-length replay](ranges.md#arithmetic-and-replay) for the C++ requirements.

```sh
set -e
python3 -B ../sb-erasure-mean/finite.py 12
for file in moments double tilt light light_check discount dense absolute large upper orders strict
do
    python3 -B "$file.py"
done
cxxout="$(mktemp -d)/ranges"
clang++ -std=c++20 -O3 -Wall -Wextra -I/opt/homebrew/include ranges.cpp -o "$cxxout"
"$cxxout"
```

For Lean use the checkout's pinned toolchain and built adjacent math dependencies. Start in the same ticket directory.

```sh
ticket="$PWD"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for file in "$ticket"/*.lean
do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file" || exit 1
done
```
